-- Celera Timeline Reel usage tracking, RLS, and atomic server-only export gate

create table public.timeline_usage (
    user_id uuid primary key references auth.users(id) on delete cascade,
    free_trial_used boolean not null default false,
    total_exports int not null default 0 check (total_exports >= 0),
    updated_at timestamptz not null default now()
);

alter table public.timeline_usage enable row level security;

create policy timeline_usage_read_own on public.timeline_usage
    for select to authenticated
    using (user_id = (select auth.uid()));

grant select on table public.timeline_usage to authenticated;
grant all on table public.timeline_usage to service_role;

-- Atomically authorizes and consumes 1 export (Pro unlimited -> 1 Free trial -> Paywall).
create or replace function public.consume_timeline_export(p_uid uuid)
returns table (
    allowed boolean,
    source text,
    free_trial_used boolean,
    total_exports int,
    is_pro boolean
)
language plpgsql
security definer
set search_path = ''
as $$
declare
    v_plan text;
    v_row public.timeline_usage%rowtype;
begin
    select ce.plan into v_plan
      from public.current_entitlement(p_uid) ce;

    insert into public.timeline_usage (user_id, free_trial_used, total_exports, updated_at)
    values (p_uid, false, 0, now())
    on conflict (user_id) do nothing;

    select * into v_row
      from public.timeline_usage tu
     where tu.user_id = p_uid
       for update;

    if v_plan = 'pro' then
        update public.timeline_usage
           set total_exports = v_row.total_exports + 1,
               updated_at = now()
         where user_id = p_uid
         returning * into v_row;

        return query select true, 'pro'::text, v_row.free_trial_used, v_row.total_exports, true;
        return;
    end if;

    if not v_row.free_trial_used then
        update public.timeline_usage
           set free_trial_used = true,
               total_exports = v_row.total_exports + 1,
               updated_at = now()
         where user_id = p_uid
         returning * into v_row;

        return query select true, 'free_trial'::text, v_row.free_trial_used, v_row.total_exports, false;
        return;
    end if;

    return query select false, 'paywall'::text, v_row.free_trial_used, v_row.total_exports, false;
end;
$$;

revoke execute on function public.consume_timeline_export(uuid) from public, anon, authenticated;
grant execute on function public.consume_timeline_export(uuid) to service_role;
