-- Ensure service_role has explicit table privileges for Edge Functions
grant all on table
    public.profiles,
    public.reserved_usernames,
    public.app_devices,
    public.app_login_codes
to service_role;
