import urllib.request, urllib.parse, re, html, json

out_dir = r"c:\Users\vk7mm\Grind\startup-research\discovered-problems\evidence\tmp_c13"

# 1. WPML 1-star reviews
wpml_urls = [
    "https://wordpress.org/support/topic/run-run-now/",
    "https://wordpress.org/support/topic/auto-renewed-without-warning/",
    "https://wordpress.org/support/topic/to-slow-down-your-site-install-wpml/",
    "https://wordpress.org/support/topic/slow-buggy-house-of-cards/",
    "https://wordpress.org/support/topic/very-costly-plugin/",
    "https://wordpress.org/support/topic/speed-performance-issues-database-bloat-limited-support/",
    "https://wordpress.org/support/topic/ridiculously-buggy-albeit-committed-support-during-work-hours/",
]
wpml_out = []
for u in wpml_urls:
    try:
        req = urllib.request.Request(u, headers={"User-Agent": "Mozilla/5.0"})
        body = urllib.request.urlopen(req, timeout=15).read().decode("utf-8", "ignore")
        dt = re.search(r'<span class="bbp-topic-post-date">([^<]+)</span>', body)
        if not dt:
            dt = re.search(r'datetime="([^"]+)"', body)
        content = re.search(r'<div class="bbp-topic-content">(.*?)</div>\s*</div>', body, re.S)
        txt = re.sub(r"<[^>]+>", " ", content.group(1)) if content else ""
        txt = re.sub(r"\s+", " ", html.unescape(txt)).strip()
        wpml_out.append({"url": u, "date": dt.group(1).strip() if dt else "", "quote": txt[:300]})
    except Exception as e:
        wpml_out.append({"url": u, "err": str(e)})
open(f"{out_dir}\\wpml_reviews_direct.json", "w", encoding="utf-8").write(json.dumps(wpml_out, indent=2))

# 2. HN Algolia targeted queries (2025-2026)
hn_queries = [
    ("Zendesk", "Zendesk price OR Copilot OR AI"),
    ("Webflow", "Webflow bandwidth OR pricing OR 50GB"),
    ("Airtable", "Airtable Bending Spoons OR record limit OR price"),
    ("Miro", "Miro Bending Spoons OR pricing"),
    ("WooCommerce Bookings Subscriptions", "WooCommerce Bookings OR Subscriptions"),
    ("Jira Forge Structure Rich Filters", "Jira Forge OR Structure pricing"),
]
hn_out = []
for label, q in hn_queries:
    url = f"https://hn.algolia.com/api/v1/search_by_date?query={urllib.parse.quote(q)}&numericFilters=created_at_i>1735689600&hitsPerPage=15"
    try:
        data = json.loads(urllib.request.urlopen(url, timeout=15).read().decode("utf-8"))
        for h in data.get("hits", []):
            txt = h.get("comment_text") or h.get("story_text") or h.get("title") or ""
            txt = re.sub(r"<[^>]+>", " ", txt)
            txt = re.sub(r"\s+", " ", html.unescape(txt)).strip()
            if not txt:
                continue
            hn_out.append({
                "label": label,
                "url": f"https://news.ycombinator.com/item?id={h.get('objectID')}",
                "date": (h.get("created_at") or "")[:10],
                "points": h.get("points") or 0,
                "quote": txt[:300],
            })
    except Exception as e:
        hn_out.append({"label": label, "err": str(e)})
open(f"{out_dir}\\hn_targeted_c13.json", "w", encoding="utf-8").write(json.dumps(hn_out, indent=2))

# 3. Atlassian Marketplace reviews API for Structure & Rich Filters
atl_addons = [
    ("Structure by Tempo", "com.almworks.jira.structure"),
    ("Rich Filters for Jira Dashboards", "com.qotilabs.jira.rich-filters-plugin"),
]
atl_out = []
for name, key in atl_addons:
    for offset in [0, 20]:
        url = f"https://marketplace.atlassian.com/rest/2/addons/{key}/reviews?limit=20&offset={offset}"
        try:
            req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0", "Accept": "application/json"})
            data = json.loads(urllib.request.urlopen(req, timeout=15).read().decode("utf-8"))
            for r in data.get("_embedded", {}).get("reviews", []):
                stars = r.get("stars", 5)
                if stars <= 3:
                    atl_out.append({
                        "addon": name,
                        "key": key,
                        "stars": stars,
                        "date": (r.get("date") or "")[:10],
                        "url": f"https://marketplace.atlassian.com/apps/{'1210617' if 'structure' in key else '1214789'}?tab=reviews",
                        "quote": re.sub(r"\s+", " ", (r.get("review") or "").strip())[:300],
                    })
        except Exception as e:
            atl_out.append({"addon": name, "err": str(e)})
open(f"{out_dir}\\atl_reviews_direct.json", "w", encoding="utf-8").write(json.dumps(atl_out, indent=2))

print("WPML:", len(wpml_out), "HN:", len(hn_out), "ATL:", len(atl_out))
