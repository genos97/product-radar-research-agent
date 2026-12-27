import urllib.request, urllib.parse, json, html, re

queries = [
  'Salesforce CPQ',
  'contract management expensive',
  'COI insurance tracking',
  'vendor risk management',
  'Ironclad',
  'e-invoicing Stripe',
  'WooCommerce B2B',
  'Jira checklist'
]
out = []
for q in queries:
    url = 'https://hn.algolia.com/api/v1/search_by_date?query=' + urllib.parse.quote(q) + '&tags=(story,comment)&hitsPerPage=6'
    req = urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0'})
    try:
        with urllib.request.urlopen(req, timeout=10) as r:
            data = json.loads(r.read().decode())
            for h in data.get('hits', []):
                raw = h.get('comment_text') or h.get('title') or ''
                text = re.sub(r'<[^>]+>', ' ', html.unescape(raw))
                text = re.sub(r'\s+', ' ', text).strip()
                oid = h.get('objectID')
                if len(text) > 40 and not text.lower().startswith('show hn'):
                    out.append({
                        'query': q,
                        'date': (h.get('created_at') or '')[:10],
                        'points': h.get('points') or 1,
                        'url': f'https://news.ycombinator.com/item?id={oid}',
                        'text': text[:350]
                    })
    except Exception as e:
        print('HN err', q, e)

with open(r'c:\Users\vk7mm\Grind\startup-research\discovered-problems\evidence\tmp_c13\hn_more.json', 'w', encoding='utf-8') as f:
    json.dump(out, f, indent=2)
print('HN more hits:', len(out))
