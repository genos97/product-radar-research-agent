-- Grant SELECT on public.profiles to authenticated users (RLS profiles_read_own restricts to auth.uid())
grant select on table public.profiles to authenticated;

-- Backfill profile rows for any auth.users created before 0001_accounts.sql ran
insert into public.profiles (id)
select id from auth.users
on conflict (id) do nothing;
