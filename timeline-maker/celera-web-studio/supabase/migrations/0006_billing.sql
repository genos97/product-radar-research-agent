-- ApexBridge Pro billing tables, RLS, and server-only entitlement RPCs (Phase 1)

create table public.subscriptions (
    id uuid primary key default gen_random_uuid(),
    user_id uuid not null references auth.users(id) on delete cascade,
    provider text not null check (provider in ('razorpay', 'mor', 'msstore', 'promo')),
    provider_sub_id text not null,
    plan_id text not null check (plan_id in ('pro_monthly', 'pro_yearly', 'pro_promo')),
    status text not null check (status in ('pending', 'active', 'past_due', 'cancelled', 'expired')),
    current_period_end timestamptz,
    cancel_at_period_end boolean not null default false,
    created_at timestamptz not null default now(),
    updated_at timestamptz not null default now(),
    unique (provider, provider_sub_id)
);

create index subscriptions_user_id_idx on public.subscriptions(user_id);

create table public.payment_events (
    provider text not null,
    event_id text not null,
    type text not null,
    payload jsonb not null,
    received_at timestamptz not null default now(),
    processed_at timestamptz,
    error text,
    primary key (provider, event_id)
);

create table public.redeem_codes (
    code_hash bytea primary key,
    days int not null check (days between 1 and 3660),
    max_uses int not null default 1,
    uses int not null default 0,
    expires_at timestamptz,
    note text
);

create table public.redemptions (
    code_hash bytea not null references public.redeem_codes(code_hash),
    user_id uuid not null references auth.users(id) on delete cascade,
    redeemed_at timestamptz not null default now(),
    primary key (code_hash, user_id)
);

alter table public.subscriptions enable row level security;
alter table public.payment_events enable row level security;
alter table public.redeem_codes enable row level security;
alter table public.redemptions enable row level security;

create policy subs_read_own on public.subscriptions
    for select to authenticated
    using (user_id = (select auth.uid()));

grant select on table public.subscriptions to authenticated;

grant all on table
    public.subscriptions,
    public.payment_events,
    public.redeem_codes,
    public.redemptions
to service_role;

-- Single source of truth. 'cancelled' keeps Pro until the paid period ends; 3-day grace for failed renewals.
create or replace function public.current_entitlement(p_uid uuid)
returns table (plan text, pro_until timestamptz)
language sql
stable
security definer
set search_path = ''
as $$
    select
        case
            when max(s.current_period_end) + interval '3 days' > now() then 'pro'
            else 'free'
        end,
        max(s.current_period_end)
    from public.subscriptions s
    where s.user_id = p_uid
      and s.status in ('active', 'past_due', 'cancelled');
$$;

revoke execute on function public.current_entitlement(uuid) from public, anon, authenticated;
grant execute on function public.current_entitlement(uuid) to service_role;

-- Atomic promo code redemption: locks code row, enforces single-use per user & max_uses, extends promo sub.
create or replace function public.redeem_promo_code(p_uid uuid, p_code_hash bytea)
returns table (ok boolean, pro_until timestamptz)
language plpgsql
security definer
set search_path = ''
as $$
declare
    v_days int;
    v_max_uses int;
    v_uses int;
    v_expires_at timestamptz;
    v_existing_end timestamptz;
    v_new_end timestamptz;
begin
    select rc.days, rc.max_uses, rc.uses, rc.expires_at
      into v_days, v_max_uses, v_uses, v_expires_at
      from public.redeem_codes rc
     where rc.code_hash = p_code_hash
       for update;

    if not found then
        return query select false, null::timestamptz;
        return;
    end if;

    if v_uses >= v_max_uses then
        return query select false, null::timestamptz;
        return;
    end if;

    if v_expires_at is not null and v_expires_at <= now() then
        return query select false, null::timestamptz;
        return;
    end if;

    if exists (
        select 1 from public.redemptions r
         where r.code_hash = p_code_hash and r.user_id = p_uid
    ) then
        return query select false, null::timestamptz;
        return;
    end if;

    insert into public.redemptions (code_hash, user_id)
    values (p_code_hash, p_uid);

    update public.redeem_codes
       set uses = uses + 1
     where code_hash = p_code_hash;

    select s.current_period_end
      into v_existing_end
      from public.subscriptions s
     where s.provider = 'promo'
       and s.provider_sub_id = ('promo:' || p_uid::text);

    v_new_end := greatest(now(), coalesce(v_existing_end, now())) + make_interval(days => v_days);

    insert into public.subscriptions (
        user_id,
        provider,
        provider_sub_id,
        plan_id,
        status,
        current_period_end,
        cancel_at_period_end,
        updated_at
    )
    values (
        p_uid,
        'promo',
        'promo:' || p_uid::text,
        'pro_promo',
        'active',
        v_new_end,
        false,
        now()
    )
    on conflict (provider, provider_sub_id) do update
       set status = 'active',
           current_period_end = excluded.current_period_end,
           cancel_at_period_end = false,
           updated_at = now();

    return query select true, v_new_end;
end;
$$;

revoke execute on function public.redeem_promo_code(uuid, bytea) from public, anon, authenticated;
grant execute on function public.redeem_promo_code(uuid, bytea) to service_role;
