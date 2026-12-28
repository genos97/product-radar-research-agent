-- Celera Timeline Reel private live analytics & real-vs-test tracking
-- All tables are strictly locked to service_role; zero public/anon/authenticated reads.

create table if not exists public.analytics_owners (
    email text primary key,
    created_at timestamptz not null default now()
);

alter table public.analytics_owners enable row level security;
revoke all on table public.analytics_owners from public, anon, authenticated;
grant all on table public.analytics_owners to service_role;

create table if not exists public.timeline_events (
    id bigint generated always as identity primary key,
    event_type text not null check (
        event_type in (
            'page_view',
            'upload_click',
            'timeline_extracted',
            'extract_failed',
            'reel_generated',
            'reel_downloaded',
            'button_click'
        )
    ),
    visitor_id text not null check (char_length(visitor_id) between 8 and 64),
    session_id text not null default '' check (char_length(session_id) <= 64),
    is_test boolean not null default false,
    is_authed boolean not null default false,
    page text not null default '/timeline' check (char_length(page) <= 64),
    label text not null default '' check (char_length(label) <= 64),
    referrer_host text not null default '' check (char_length(referrer_host) <= 80),
    duration_sec int check (duration_sec is null or (duration_sec > 0 and duration_sec <= 300)),
    theme text not null default '' check (char_length(theme) <= 32),
    created_at timestamptz not null default now()
);

create index if not exists idx_timeline_events_created_at
    on public.timeline_events (created_at desc);

create index if not exists idx_timeline_events_type_test_created
    on public.timeline_events (event_type, is_test, created_at desc);

create index if not exists idx_timeline_events_visitor_test
    on public.timeline_events (is_test, visitor_id);

alter table public.timeline_events enable row level security;
revoke all on table public.timeline_events from public, anon, authenticated;
grant all on table public.timeline_events to service_role;

-- Checks whether an email belongs to analytics_owners (case-insensitive).
create or replace function public.is_analytics_owner(p_email text)
returns boolean
language sql
stable
security definer
set search_path = ''
as $$
    select exists (
        select 1
          from public.analytics_owners ao
         where lower(ao.email) = lower(trim(coalesce(p_email, '')))
    );
$$;

revoke execute on function public.is_analytics_owner(text) from public, anon, authenticated;
grant execute on function public.is_analytics_owner(text) to service_role;

-- Aggregated analytics payload for the private owner dashboard.
create or replace function public.get_timeline_analytics_summary(
    p_since timestamptz default null
)
returns jsonb
language plpgsql
stable
security definer
set search_path = ''
as $$
declare
    v_since timestamptz := coalesce(p_since, '1970-01-01T00:00:00Z'::timestamptz);
    v_real jsonb;
    v_test jsonb;
    v_daily jsonb;
    v_clicks jsonb;
    v_recent jsonb;
    v_active_24h int;
    v_total_accounts int;
    v_total_exports_db int;
begin
    select jsonb_build_object(
        'unique_visitors', count(distinct visitor_id) filter (where event_type = 'page_view'),
        'page_views', count(*) filter (where event_type = 'page_view'),
        'upload_clicks', count(*) filter (where event_type = 'upload_click'),
        'extracts_done', count(*) filter (where event_type = 'timeline_extracted'),
        'extract_failed', count(*) filter (where event_type = 'extract_failed'),
        'reels_generated', count(*) filter (where event_type = 'reel_generated'),
        'reels_downloaded', count(*) filter (where event_type = 'reel_downloaded'),
        'total_clicks', count(*) filter (where event_type in ('button_click', 'upload_click'))
    )
    into v_real
    from public.timeline_events
    where is_test = false
      and created_at >= v_since;

    select jsonb_build_object(
        'unique_visitors', count(distinct visitor_id) filter (where event_type = 'page_view'),
        'page_views', count(*) filter (where event_type = 'page_view'),
        'upload_clicks', count(*) filter (where event_type = 'upload_click'),
        'extracts_done', count(*) filter (where event_type = 'timeline_extracted'),
        'extract_failed', count(*) filter (where event_type = 'extract_failed'),
        'reels_generated', count(*) filter (where event_type = 'reel_generated'),
        'reels_downloaded', count(*) filter (where event_type = 'reel_downloaded'),
        'total_clicks', count(*) filter (where event_type in ('button_click', 'upload_click'))
    )
    into v_test
    from public.timeline_events
    where is_test = true
      and created_at >= v_since;

    select count(distinct visitor_id)
      into v_active_24h
      from public.timeline_events
     where is_test = false
       and event_type = 'page_view'
       and created_at >= now() - interval '24 hours';

    select count(*), coalesce(sum(total_exports), 0)
      into v_total_accounts, v_total_exports_db
      from public.timeline_usage;

    select coalesce(jsonb_agg(row_to_json(d) order by d.day asc), '[]'::jsonb)
      into v_daily
      from (
          select to_char(date_trunc('day', created_at at time zone 'UTC'), 'YYYY-MM-DD') as day,
                 count(distinct visitor_id) filter (where is_test = false and event_type = 'page_view') as real_visitors,
                 count(*) filter (where is_test = false and event_type = 'upload_click') as real_uploads,
                 count(*) filter (where is_test = false and event_type = 'timeline_extracted') as real_extracts,
                 count(*) filter (where is_test = false and event_type = 'reel_generated') as real_reels,
                 count(*) filter (where is_test = false and event_type = 'reel_downloaded') as real_downloads,
                 count(*) filter (where is_test = true and event_type = 'reel_generated') as test_reels
            from public.timeline_events
           where created_at >= greatest(v_since, now() - interval '14 days')
           group by 1
      ) d;

    select coalesce(jsonb_agg(row_to_json(c) order by c.real_count desc, c.test_count desc), '[]'::jsonb)
      into v_clicks
      from (
          select coalesce(nullif(label, ''), 'unlabeled') as label,
                 count(*) filter (where is_test = false) as real_count,
                 count(*) filter (where is_test = true) as test_count
            from public.timeline_events
           where event_type in ('button_click', 'upload_click')
             and created_at >= v_since
           group by 1
           order by count(*) filter (where is_test = false) desc, count(*) desc
           limit 16
      ) c;

    select coalesce(jsonb_agg(row_to_json(r) order by r.created_at desc), '[]'::jsonb)
      into v_recent
      from (
          select id,
                 event_type,
                 is_test,
                 is_authed,
                 page,
                 label,
                 referrer_host,
                 duration_sec,
                 theme,
                 created_at
            from public.timeline_events
           where created_at >= v_since
           order by created_at desc
           limit 40
      ) r;

    return jsonb_build_object(
        'real', coalesce(v_real, '{}'::jsonb),
        'test', coalesce(v_test, '{}'::jsonb),
        'active_24h', coalesce(v_active_24h, 0),
        'total_usage_accounts', coalesce(v_total_accounts, 0),
        'total_usage_exports', coalesce(v_total_exports_db, 0),
        'daily', v_daily,
        'click_breakdown', v_clicks,
        'recent_events', v_recent,
        'generated_at', now()
    );
end;
$$;

revoke execute on function public.get_timeline_analytics_summary(timestamptz) from public, anon, authenticated;
grant execute on function public.get_timeline_analytics_summary(timestamptz) to service_role;
