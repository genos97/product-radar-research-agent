import urllib.request, urllib.parse, json, html, re

# 1. Exact-phrase HN Algolia
queries = [
  '"Factur-X"',
  '"e-invoicing" France',
  '"PPWR"',
  '"CPQ" pricing OR renewal OR expensive',
  '"contract lifecycle" OR "CLM" expensive OR renewal',
  '"certificate of insurance" OR "COI" tracking',
  '"vendor risk" spreadsheet OR expensive OR renewal',
  '"Atlassian Forge"',
  '"WooCommerce" "wholesale" OR "B2B"'
]
hn_out = []
for q in queries:
    url = 'https://hn.algolia.com/api/v1/search?query=' + urllib.parse.quote(q) + '&tags=(story,comment)&hitsPerPage=8'
    req = urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0'})
    try:
        with urllib.request.urlopen(req, timeout=10) as r:
            data = json.loads(r.read().decode())
            for h in data.get('hits', []):
                raw = h.get('comment_text') or h.get('title') or ''
                text = re.sub(r'<[^>]+>', ' ', html.unescape(raw))
                text = re.sub(r'\s+', ' ', text).strip()
                oid = h.get('objectID')
                if len(text) > 35 and not text.lower().startswith('show hn'):
                    hn_out.append({
                        'query': q,
                        'date': (h.get('created_at') or '')[:10],
                        'points': h.get('points') or 1,
                        'url': f'https://news.ycombinator.com/item?id={oid}',
                        'text': text[:350]
                    })
    except Exception as e:
        print('HN err', q, e)

with open(r'c:\Users\vk7mm\Grind\startup-research\discovered-problems\evidence\tmp_c13\hn_exact.json', 'w', encoding='utf-8') as f:
    json.dump(hn_out, f, indent=2)
print('HN exact hits:', len(hn_out))
