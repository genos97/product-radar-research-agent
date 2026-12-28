-- Reserve ApexBridge product handle
insert into public.reserved_usernames (name)
values ('apexbridge')
on conflict (name) do nothing;
