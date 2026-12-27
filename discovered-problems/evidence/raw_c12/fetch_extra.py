import urllib.request, urllib.parse, json, html, re, os

out_dir = r"c:\Users\vk7mm\Grind\startup-research\discovered-problems\evidence\raw_c12"

# 1. GitHub Issues
gh_queries = [
    "xero multi-entity OR consolidation OR sync created:>2025-01-01",
    "quickbooks online sync OR invoice OR fee created:>2025-01-01",
    "hubspot dedupe OR cpq OR quote OR commission created:>2025-01-01",
    "shopify subscription OR customizer OR line_item OR checkout created:>2025-01-01",
]
gh_out = []
seen = set()
for q in gh_queries:
    url = "https://api.github.com/search/issues?q=" + urllib.parse.quote(q) + "&sort=comments&order=desc&per_page=10"
    try:
        req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0", "Accept": "application/vnd.github+json"})
        data = json.loads(urllib.request.urlopen(req, timeout=12).read().decode("utf-8"))
        for it in data.get("items", []):
            u = it.get("html_url")
            if u in seen: continue
            seen.add(u)
            body = re.sub(r"\s+", " ", (it.get("body") or "")).strip()
            gh_out.append({
                "q": q,
                "date": (it.get("created_at") or "")[:10],
                "url": u,
                "comments": it.get("comments", 0),
                "title": it.get("title", ""),
                "body": body[:280],
            })
    except Exception as e:
        print("GH ERR", q, e)

with open(os.path.join(out_dir, "gh_issues.json"), "w", encoding="utf-8") as f:
    json.dump(gh_out, f, indent=2)
print("GH saved:", len(gh_out))

# 2. Additional HN Algolia queries
hn_queries = [
    "HubSpot expensive",
    "HubSpot CRM pricing",
    "QuickBooks expensive",
    "Xero accounting",
    "Shopify subscriptions",
    "Shopify upsell",
]
hn_out = []
hn_seen = set()
for q in hn_queries:
    url = "https://hn.algolia.com/api/v1/search?query=" + urllib.parse.quote(q) + "&tags=comment&hitsPerPage=15"
    try:
        req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
        data = json.loads(urllib.request.urlopen(req, timeout=12).read().decode("utf-8"))
        for h in data.get("hits", []):
            dt = (h.get("created_at") or "")[:10]
            if dt < "2024-06-01": continue
            txt = html.unescape(re.sub("<[^>]+>", " ", h.get("comment_text") or ""))
            txt = re.sub(r"\s+", " ", txt).strip()
            oid = h.get("objectID")
            if oid in hn_seen or len(txt) < 60: continue
            hn_seen.add(oid)
            hn_out.append({
                "q": q,
                "date": dt,
                "url": f"https://news.ycombinator.com/item?id={oid}",
                "points": h.get("points") or 0,
                "text": txt[:300],
            })
    except Exception as e:
        print("HN ERR", q, e)

with open(os.path.join(out_dir, "hn_extra.json"), "w", encoding="utf-8") as f:
    json.dump(hn_out, f, indent=2)
print("HN extra saved:", len(hn_out))
