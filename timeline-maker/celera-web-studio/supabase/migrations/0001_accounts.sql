-- Celera accounts for Phantom Touch (Phase 1)
-- Migration: 0001_accounts.sql

create table if not exists public.profiles (
    id uuid primary key references auth.users(id) on delete cascade,
    username text unique,
    plan text not null default 'free' check (plan in ('free', 'pro')),
    terms_version text,
    terms_accepted_at timestamptz,
    username_changed_at timestamptz,
    created_at timestamptz not null default now(),
    updated_at timestamptz not null default now(),
    constraint username_format check (
        username is null
        or (
            username ~ '^[a-z][a-z0-9_.]{2,19}$'
            and username !~ '\.\.'
            and username !~ '\.$'
        )
    )
);

create or replace function public.set_profiles_updated_at()
returns trigger
language plpgsql
security definer
set search_path = ''
as $$
begin
    new.updated_at := now();
    return new;
end;
$$;

drop trigger if exists profiles_set_updated_at on public.profiles;
create trigger profiles_set_updated_at
    before update on public.profiles
    for each row
    execute function public.set_profiles_updated_at();

create table if not exists public.reserved_usernames (
    name text primary key
);

insert into public.reserved_usernames (name) values
    ('admin'), ('administrator'), ('root'), ('system'),
    ('support'), ('help'), ('security'), ('billing'),
    ('celera'), ('phantom'), ('phantomtouch'), ('official'),
    ('staff'), ('team'), ('moderator'), ('mod'),
    ('api'), ('www'), ('mail'), ('null')
on conflict (name) do nothing;

create table if not exists public.app_devices (
    id uuid primary key default gen_random_uuid(),
    user_id uuid not null references auth.users(id) on delete cascade,
    token_hash bytea not null unique,
    device_name text,
    app_version text,
    created_at timestamptz not null default now(),
    last_seen_at timestamptz,
    revoked_at timestamptz
);

create index if not exists app_devices_user_id_idx on public.app_devices (user_id);

create table if not exists public.app_login_codes (
    code_hash bytea primary key,
    user_id uuid not null references auth.users(id) on delete cascade,
    challenge text not null,
    expires_at timestamptz not null,
    used_at timestamptz
);

create index if not exists app_login_codes_expires_at_idx on public.app_login_codes (expires_at);

-- RLS on everything. Clients may only read their own profile; every write goes through RPCs / Edge Functions.
alter table public.profiles enable row level security;
alter table public.reserved_usernames enable row level security;
alter table public.app_devices enable row level security;
alter table public.app_login_codes enable row level security;

drop policy if exists profiles_read_own on public.profiles;
create policy profiles_read_own on public.profiles
    for select to authenticated
    using (id = (select auth.uid()));

grant select on table public.profiles to authenticated;

-- New auth user -> empty profile row
create or replace function public.handle_new_user()
returns trigger
language plpgsql
security definer
set search_path = ''
as $$
begin
    insert into public.profiles (id) values (new.id)
    on conflict (id) do nothing;
    return new;
end;
$$;

drop trigger if exists on_auth_user_created on auth.users;
create trigger on_auth_user_created
    after insert on auth.users
    for each row
    execute function public.handle_new_user();

-- RPCs (all security definer set search_path = '')

create or replace function public.username_available(p_name text)
returns boolean
language plpgsql
security definer
set search_path = ''
as $$
declare
    v_name text;
begin
    v_name := lower(btrim(coalesce(p_name, '')));
    if v_name = '' then
        return false;
    end if;
    if not (v_name ~ '^[a-z][a-z0-9_.]{2,19}$' and v_name !~ '\.\.' and v_name !~ '\.$') then
        return false;
    end if;
    if exists (select 1 from public.reserved_usernames r where r.name = v_name) then
        return false;
    end if;
    if exists (select 1 from public.profiles p where p.username = v_name) then
        return false;
    end if;
    return true;
end;
$$;

create or replace function public.claim_username(p_name text)
returns void
language plpgsql
security definer
set search_path = ''
as $$
declare
    v_uid uuid;
    v_name text;
begin
    v_uid := auth.uid();
    if v_uid is null then
        raise exception 'not_signed_in';
    end if;

    v_name := lower(btrim(coalesce(p_name, '')));
    if exists (select 1 from public.reserved_usernames r where r.name = v_name) then
        raise exception 'username_reserved';
    end if;

    update public.profiles
       set username = v_name,
           username_changed_at = now()
     where id = v_uid
       and (
           username is null
           or created_at > now() - interval '24 hours'
           or username_changed_at is null
           or username_changed_at < now() - interval '30 days'
       );

    if not found then
        raise exception 'username_cooldown';
    end if;
end;
$$;

create or replace function public.has_password()
returns boolean
language sql
security definer
set search_path = ''
as $$
    select coalesce(
        (select u.encrypted_password is not null and u.encrypted_password <> ''
           from auth.users u
          where u.id = auth.uid()),
        false
    );
$$;

create or replace function public.accept_terms(p_version text)
returns void
language plpgsql
security definer
set search_path = ''
as $$
declare
    v_uid uuid;
begin
    v_uid := auth.uid();
    if v_uid is null then
        raise exception 'not_signed_in';
    end if;

    update public.profiles
       set terms_version = p_version,
           terms_accepted_at = now()
     where id = v_uid;
end;
$$;

create or replace function public.list_my_devices()
returns table (
    id uuid,
    device_name text,
    app_version text,
    created_at timestamptz,
    last_seen_at timestamptz,
    revoked_at timestamptz
)
language sql
security definer
set search_path = ''
as $$
    select d.id,
           d.device_name,
           d.app_version,
           d.created_at,
           d.last_seen_at,
           d.revoked_at
      from public.app_devices d
     where d.user_id = auth.uid()
     order by coalesce(d.last_seen_at, d.created_at) desc;
$$;

create or replace function public.revoke_device(p_id uuid)
returns void
language plpgsql
security definer
set search_path = ''
as $$
declare
    v_uid uuid;
begin
    v_uid := auth.uid();
    if v_uid is null then
        raise exception 'not_signed_in';
    end if;

    update public.app_devices
       set revoked_at = now()
     where id = p_id
       and user_id = v_uid
       and revoked_at is null;
end;
$$;

create or replace function public.revoke_all_devices()
returns void
language plpgsql
security definer
set search_path = ''
as $$
declare
    v_uid uuid;
begin
    v_uid := auth.uid();
    if v_uid is null then
        raise exception 'not_signed_in';
    end if;

    update public.app_devices
       set revoked_at = now()
     where user_id = v_uid
       and revoked_at is null;
end;
$$;

-- Lock down RPC execution to authenticated users only
revoke execute on function
    public.username_available(text),
    public.claim_username(text),
    public.has_password(),
    public.accept_terms(text),
    public.list_my_devices(),
    public.revoke_device(uuid),
    public.revoke_all_devices()
from public, anon;

grant execute on function
    public.username_available(text),
    public.claim_username(text),
    public.has_password(),
    public.accept_terms(text),
    public.list_my_devices(),
    public.revoke_device(uuid),
    public.revoke_all_devices()
to authenticated;

-- Daily cleanup of expired one-time login codes when pg_cron is enabled
do $$
begin
    if exists (select 1 from pg_extension where extname = 'pg_cron') then
        perform cron.schedule(
            'celera_cleanup_expired_login_codes',
            '17 3 * * *',
            $cmd$delete from public.app_login_codes where expires_at < now() - interval '1 day';$cmd$
        );
    end if;
end
$$;
