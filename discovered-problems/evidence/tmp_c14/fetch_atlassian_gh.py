import urllib.request, urllib.parse, json, re

out = []

# 1. Atlassian Marketplace REST API directly for eazyBI, Deep Clone, Elements Copy, Table Filter
addons = [
    ("1211051", "eazyBI Reports and Charts for Jira", "https://marketplace.atlassian.com/apps/1211051/eazybi-reports-and-charts-for-jira?tab=reviews"),
    ("1218651", "Deep Clone for Jira", "https://marketplace.atlassian.com/apps/1218651/deep-clone-for-jira?tab=reviews"),
    ("1211214", "Elements Copy & Sync", "https://marketplace.atlassian.com/apps/1211214/elements-copy-sync-jira-issues?tab=reviews"),
    ("27447", "Table Filter, Charts & Spreadsheets for Confluence", "https://marketplace.atlassian.com/apps/27447/com.stiltsoft.confluence.plugin.tablefilter.tablefilter?tab=reviews"),
]
for app_id, name, web_url in addons:
    api_url = f"https://marketplace.atlassian.com/rest/2/addons/{app_id}/reviews?limit=25"
    try:
        req = urllib.request.Request(api_url, headers={"User-Agent": "Mozilla/5.0", "Accept": "application/json"})
        data = json.loads(urllib.request.urlopen(req, timeout=10).read())
        reviews = data.get("_embedded", {}).get("reviews", [])
        cnt = 0
        for r in reviews:
            stars = r.get("stars", 5)
            txt = (r.get("review") or "").strip()
            dt = (r.get("date") or "")[:10]
            if stars <= 3 and len(txt) > 30:
                txt_clean = re.sub(r"\s+", " ", txt)
                out.append({
                    "channel": "Channel 1",
                    "source_platform": "atlassian_marketplace_paid",
                    "target_product_or_topic": name,
                    "url": web_url,
                    "date": dt,
                    "installs_or_engagement": "Paid Cloud Addon",
                    "rating_or_score": f"{stars}★",
                    "spend_signal": "paid_b2b_addon_complaint",
                    "verbatim_quote": txt_clean[:290]
                })
                cnt += 1
                if cnt >= 5:
                    break
    except Exception as e:
        print("Atlassian err", app_id, e)

# 2. GitHub Search Issues API for 2025-2026 regulatory/compliance & SaaS switching pain
gh_queries = [
    ("EU AI Act Article 50 / C2PA", '"EU AI Act" "Article 50" OR "C2PA" transparency'),
    ("PPWR / Digital Product Passport", '"Digital Product Passport" OR "PPWR" "Declaration of Conformity"'),
    ("EU Pay Transparency", '"Pay Transparency" "gender pay gap"'),
    ("Postman self-host / paywall", 'Postman "collection runner" OR "paywall" OR "pricing"'),
]
for label, q in gh_queries:
    u = "https://api.github.com/search/issues?q=" + urllib.parse.quote(q) + "&sort=created&order=desc&per_page=8"
    try:
        req = urllib.request.Request(u, headers={"User-Agent": "product-radar-v3", "Accept": "application/vnd.github+json"})
        data = json.loads(urllib.request.urlopen(req, timeout=10).read())
        cnt = 0
        for it in data.get("items", []):
            title = it.get("title") or ""
            body = (it.get("body") or "").strip()
            body_clean = re.sub(r"\s+", " ", re.sub(r"[#*`>\[\]]", " ", body)).strip()
            quote = (title + ": " + body_clean)[:290]
            if len(quote) < 40:
                continue
            out.append({
                "channel": "Channel 2",
                "source_platform": "github_issues",
                "target_product_or_topic": label,
                "url": it.get("html_url"),
                "date": (it.get("created_at") or "")[:10],
                "installs_or_engagement": f"{it.get('comments', 0)} comments",
                "rating_or_score": "GitHub Issue",
                "spend_signal": "compliance_or_tooling_pain",
                "verbatim_quote": quote
            })
            cnt += 1
            if cnt >= 4:
                break
    except Exception as e:
        print("GH err", label, e)

with open(r"c:\Users\vk7mm\Grind\startup-research\discovered-problems\evidence\tmp_c14\atlassian_gh_api.json", "w", encoding="utf-8") as f:
    json.dump(out, f, indent=2)
print("Saved", len(out), "rows to atlassian_gh_api.json")
