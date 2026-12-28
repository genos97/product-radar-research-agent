-- Replace typo email vk7mm@gmail.com with correct owner email vk7mmm@gmail.com
delete from public.analytics_owners
where lower(email) = 'vk7mm@gmail.com';

insert into public.analytics_owners (email)
values ('vk7mmm@gmail.com')
on conflict (email) do nothing;
