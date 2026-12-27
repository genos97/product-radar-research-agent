import urllib.request, urllib.parse, json

queries = [
  'factur-x woocommerce OR stripe OR error',
  'woocommerce wholesale role cache OR checkout broken',
  'b2bking OR "wholesale suite" broken OR error',
  'atlassian forge approval OR checklist OR redaction',
  'ppwr OR "declaration of conformity" compliance',
  '"vendor risk" OR "certificate of insurance" OR "contract lifecycle"'
]
out = []
for q in queries:
    url = 'https://api.github.com/search/issues?q=' + urllib.parse.quote(q) + '&sort=updated&order=desc&per_page=5'
    req = urllib.request.Request(url, headers={'User-Agent': 'ProductRadar/3.0', 'Accept': 'application/vnd.github+json'})
    try:
        with urllib.request.urlopen(req, timeout=10) as r:
            data = json.loads(r.read().decode())
            for item in data.get('items', []):
                body = (item.get('body') or '').replace('\r', ' ').replace('\n', ' ')
                out.append({
                    'query': q,
                    'date': (item.get('created_at') or '')[:10],
                    'comments': item.get('comments', 0),
                    'url': item.get('html_url'),
                    'title': item.get('title'),
                    'snippet': (item.get('title','') + ' — ' + body)[:300]
                })
    except Exception as e:
        print('GH err', q, e)

with open(r'c:\Users\vk7mm\Grind\startup-research\discovered-problems\evidence\tmp_c13\gh_issues.json', 'w', encoding='utf-8') as f:
    json.dump(out, f, indent=2)
print('GH hits:', len(out))
