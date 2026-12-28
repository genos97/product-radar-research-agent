-- Track explicit password creation on public.profiles so OTP-only users
-- are not treated as already having a password.

alter table public.profiles
    add column if not exists password_set_at timestamptz;

create or replace function public.has_password()
returns boolean
language sql
security definer
set search_path = ''
as $$
    select coalesce(
        (select p.password_set_at is not null
           from public.profiles p
          where p.id = auth.uid()),
        false
    );
$$;

create or replace function public.mark_password_set()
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
       set password_set_at = coalesce(password_set_at, now())
     where id = v_uid;
end;
$$;

revoke execute on function public.mark_password_set() from public, anon;
grant execute on function public.mark_password_set() to authenticated;
