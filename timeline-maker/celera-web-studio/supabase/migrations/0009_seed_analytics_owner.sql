-- Seed owner email for private Timeline Studio analytics dashboard
insert into public.analytics_owners (email)
values ('vk7mm@gmail.com')
on conflict (email) do nothing;
