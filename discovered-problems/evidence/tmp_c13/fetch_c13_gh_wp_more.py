import urllib.request, urllib.parse, re, html, json

out_dir = r"c:\Users\vk7mm\Grind\startup-research\discovered-problems\evidence\tmp_c13"

# 1. GitHub Issues API (2025-2026)
gh_queries = [
    ("WooCommerce Subscriptions/Bookings", "woocommerce subscriptions OR bookings renewal OR timezone OR cron created:>=2025-01-01"),
    ("WPML WooCommerce", "wpml woocommerce currency OR checkout OR bloat created:>=2025-01-01"),
    ("Zendesk Copilot/Pricing", "zendesk copilot OR \"ai resolution\" OR \"price increase\" created:>=2025-01-01"),
    ("Webflow bandwidth/export", "webflow bandwidth OR 50gb OR overage OR pricing created:>=2025-01-01"),
    ("Airtable record limit", "airtable \"record limit\" OR \"rate limit\" OR \"price\" created:>=2025-01-01"),
    ("Jira Forge pricing/Structure", "jira forge pricing OR \"all users\" OR structure created:>=2025-01-01"),
]
gh_out = []
for label, q in gh_queries:
    url = f"https://api.github.com/search/issues?q={urllib.parse.quote(q)}&sort=comments&order=desc&per_page=10"
    try:
        req = urllib.request.Request(url, headers={"User-Agent": "ProductRadar/3.0", "Accept": "application/vnd.github+json"})
        data = json.loads(urllib.request.urlopen(req, timeout=15).read().decode("utf-8"))
        for it in data.get("items", []):
            body = re.sub(r"\s+", " ", (it.get("body") or "").strip())
            title = (it.get("title") or "").strip()
            txt = f"{title} — {body}"[:300]
            gh_out.append({
                "label": label,
                "url": it.get("html_url"),
                "date": (it.get("created_at") or "")[:10],
                "comments": it.get("comments", 0),
                "quote": txt,
            })
    except Exception as e:
        gh_out.append({"label": label, "err": str(e)})
open(f"{out_dir}\\gh_targeted_c13.json", "w", encoding="utf-8").write(json.dumps(gh_out, indent=2))

# 2. Additional Atlassian Marketplace 1-3 star reviews for Forge / Structure / Rich Filters / BigPicture / EazyBI
atl_more = [
    ("Structure by Tempo", "com.almworks.jira.structure", "1210617"),
    ("Rich Filters for Jira Dashboards", "com.qotilabs.jira.rich-filters-plugin", "1214789"),
    ("eazyBI Reports and Charts", "com.eazybi.jira.plugins.eazybi-jira", "1211051"),
    ("BigPicture PPM", "eu.softwareplant.bigpicture", "1212259"),
    ("ScriptRunner for Jira", "com.onresolve.jira.groovy.groovyrunner", "6820"),
]
atl_out = []
for name, key, app_id in atl_more:
    url = f"https://marketplace.atlassian.com/rest/2/addons/{key}/reviews?limit=30&offset=0"
    try:
        req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0", "Accept": "application/json"})
        data = json.loads(urllib.request.urlopen(req, timeout=15).read().decode("utf-8"))
        for r in data.get("_embedded", {}).get("reviews", []):
            stars = r.get("stars", 5)
            rev = re.sub(r"\s+", " ", (r.get("review") or "").strip())
            if stars <= 3 and len(rev) > 40:
                atl_out.append({
                    "addon": name,
                    "stars": stars,
                    "date": (r.get("date") or "")[:10],
                    "url": f"https://marketplace.atlassian.com/apps/{app_id}?tab=reviews",
                    "quote": rev[:300],
                })
    except Exception as e:
        atl_out.append({"addon": name, "err": str(e)})
open(f"{out_dir}\\atl_more_c13.json", "w", encoding="utf-8").write(json.dumps(atl_out, indent=2))

print("GH:", len(gh_out), "ATL more:", len(atl_out))
