import urllib.request, urllib.parse, json, xml.etree.ElementTree as ET, re, html

out = []

# 1. WordPress.org Support/Reviews RSS for specific plugins
wp_slugs = [
    ('worker', 'ManageWP Worker'),
    ('better-wp-security', 'SolidWP (Solid Security)'),
    ('woocommerce-bookings', 'WooCommerce Bookings'),
    ('learndash', 'LearnDash'),
    ('memberpress', 'MemberPress'),
    ('automatewoo', 'AutomateWoo'),
    ('uncanny-learndash-toolkit', 'Uncanny Toolkit for LearnDash'),
    ('paid-memberships-pro', 'Paid Memberships Pro'),
]
for slug, name in wp_slugs:
    url = f'https://wordpress.org/support/plugin/{slug}/reviews/rss/'
    try:
        req = urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0'})
        xml_data = urllib.request.urlopen(req, timeout=10).read()
        root = ET.fromstring(xml_data)
        cnt = 0
        for item in root.findall('.//item'):
            title = item.findtext('title') or ''
            link = item.findtext('link') or ''
            pub = item.findtext('pubDate') or ''
            desc = item.findtext('description') or ''
            desc_clean = re.sub('<[^>]+>', ' ', html.unescape(desc))
            desc_clean = re.sub(r'\s+', ' ', desc_clean).strip()
            if any(k in (title + ' ' + desc_clean).lower() for k in ['1 star', '2 star', 'broken', 'price', 'renewal', 'fee', 'support', 'expensive', 'worst', 'terrible', 'bug', 'issue', 'disconnect', 'crash', 'paywall', 'useless', 'waste', 'billing', 'refund', 'slow']):
                out.append({
                    'channel': 'Channel 1',
                    'source_platform': 'wordpress_org_reviews',
                    'target_product_or_topic': name,
                    'url': link,
                    'date': pub[:16],
                    'installs_or_engagement': 'WP Plugin Review',
                    'rating_or_score': '1-2 star / complaint',
                    'spend_signal': 'wp_paid_plugin_or_upsell_complaint',
                    'verbatim_quote': (title + ': ' + desc_clean)[:290]
                })
                cnt += 1
                if cnt >= 5:
                    break
    except Exception as e:
        print('WP err', slug, e)

# 2. HN Algolia for specific 2025-2026 queries
hn_queries = [
    ('Postman', 'Postman pricing paywall'),
    ('Smartsheet', 'Smartsheet pricing'),
    ('Bending Spoons', 'Bending Spoons pricing'),
    ('Bitbucket', 'Bitbucket Atlassian pricing'),
    ('ClickUp', 'ClickUp pricing seat'),
    ('EU AI Act Article 50', 'EU AI Act Article 50'),
    ('Digital Product Passport', 'Digital Product Passport'),
    ('Pay Transparency', 'Pay Transparency EU'),
]
for label, q in hn_queries:
    u = 'https://hn.algolia.com/api/v1/search_by_date?query=' + urllib.parse.quote(q) + '&tags=comment,story&hitsPerPage=15'
    try:
        data = json.loads(urllib.request.urlopen(u, timeout=10).read())
        cnt = 0
        for h in data.get('hits', []):
            txt = h.get('comment_text') or h.get('story_text') or h.get('title') or ''
            txt_clean = re.sub('<[^>]+>', ' ', html.unescape(txt))
            txt_clean = re.sub(r'\s+', ' ', txt_clean).strip()
            if len(txt_clean) < 50:
                continue
            if any(k in txt_clean.lower() for k in ['show hn', 'launch hn']):
                continue
            if any(k in txt_clean.lower() for k in ['price', 'pricing', 'cost', 'seat', 'paywall', 'self-host', 'hike', 'expensive', 'switched', 'alternative', 'compliance', 'deadline', 'broken', 'atlassian', 'postman', 'smartsheet', 'bending spoons', 'clickup']):
                oid = h.get('objectID')
                pts = h.get('points') or 0
                out.append({
                    'channel': 'Channel 2',
                    'source_platform': 'hacker_news',
                    'target_product_or_topic': label,
                    'url': f'https://news.ycombinator.com/item?id={oid}',
                    'date': (h.get('created_at') or '')[:10],
                    'installs_or_engagement': f'{pts} pts',
                    'rating_or_score': 'HN comment/story',
                    'spend_signal': 'switching_or_spend_backlash',
                    'verbatim_quote': txt_clean[:290]
                })
                cnt += 1
                if cnt >= 5:
                    break
    except Exception as e:
        print('HN err', label, e)

with open(r'c:\Users\vk7mm\Grind\startup-research\discovered-problems\evidence\tmp_c14\extra_api.json', 'w', encoding='utf-8') as f:
    json.dump(out, f, indent=2)
print('Saved', len(out), 'rows to extra_api.json')
