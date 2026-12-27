import urllib.request, urllib.parse, json, html, re
queries = [
  'WooCommerce wholesale',
  'B2BKing',
  'Atlassian Forge',
  'certificate of insurance',
  'vendor risk',
  'CPQ renewal',
  'contract lifecycle',
  'PPWR',
  'Factur-X',
  'France e-invoicing'
]
out = []
for q in queries:
    url = 'https://hn.algolia.com/api/v1/search_by_date?query=' + urllib.parse.quote(q) + '&tags=(story,comment)&hitsPerPage=8'
    req = urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0'})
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
                    'id': oid,
                    'date': (h.get('created_at') or '')[:10],
                    'points': h.get('points') or 1,
                    'url': f'https://news.ycombinator.com/item?id={oid}',
                    'text': text[:350]
                })
with open(r'c:\Users\vk7mm\Grind\startup-research\discovered-problems\evidence\tmp_c13\hn_extra.json', 'w', encoding='utf-8') as f:
    json.dump(out, f, indent=2)
print('HN hits:', len(out))
