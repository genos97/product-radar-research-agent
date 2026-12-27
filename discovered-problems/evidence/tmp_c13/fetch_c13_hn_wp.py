import urllib.request, urllib.parse, re, html, json

out_dir = r"c:\Users\vk7mm\Grind\startup-research\discovered-problems\evidence\tmp_c13"

# 1. HN Algolia simple queries (2025-2026)
hn_queries = [
    ("Zendesk Copilot", "Zendesk"),
    ("Webflow bandwidth", "Webflow"),
    ("Airtable Bending Spoons", "Airtable"),
    ("Miro Bending Spoons", "Miro"),
    ("WooCommerce Bookings", "WooCommerce"),
    ("Jira Forge", "Jira Forge"),
]
hn_out = []
keywords = ["price", "pricing", "expensive", "overage", "bandwidth", "50gb", "copilot", "ai ", "resolution",
            "bending spoons", "record limit", "hike", "cost", "switch", "migrating", "alternative", "bloated",
            "forge", "all users", "cron", "timezone", "renewal", "subscription", "broken", "1 star", "unusable"]
for label, q in hn_queries:
    for tag in ["comment", "story"]:
        url = f"https://hn.algolia.com/api/v1/search_by_date?query={urllib.parse.quote(q)}&tags={tag}&numericFilters=created_at_i>1735689600&hitsPerPage=50"
        try:
            data = json.loads(urllib.request.urlopen(url, timeout=15).read().decode("utf-8"))
            for h in data.get("hits", []):
                txt = h.get("comment_text") or h.get("story_text") or h.get("title") or ""
                txt = re.sub(r"<[^>]+>", " ", txt)
                txt = re.sub(r"\s+", " ", html.unescape(txt)).strip()
                low = txt.lower()
                if not txt or len(txt) < 40:
                    continue
                if low.startswith("show hn:") or low.startswith("launch hn:"):
                    continue
                if any(k in low for k in keywords) and q.split()[0].lower() in low:
                    hn_out.append({
                        "label": label,
                        "tag": tag,
                        "url": f"https://news.ycombinator.com/item?id={h.get('objectID')}",
                        "date": (h.get("created_at") or "")[:10],
                        "points": h.get("points") or 0,
                        "quote": txt[:300],
                    })
        except Exception as e:
            hn_out.append({"label": label, "err": str(e)})
open(f"{out_dir}\\hn_targeted_c13.json", "w", encoding="utf-8").write(json.dumps(hn_out, indent=2))

# 2. WordPress.org 1-star reviews for WooCommerce Bookings / Subscriptions / Multicurrency plugins
wp_plugins = [
    ("WooCommerce Bookings & Appointments", "https://wordpress.org/support/plugin/woocommerce-bookings-and-appointments/reviews/?filter=1"),
    ("Booking Calendar", "https://wordpress.org/support/plugin/booking/reviews/?filter=1"),
    ("Subscriptions for WooCommerce", "https://wordpress.org/support/plugin/subscriptions-for-woocommerce/reviews/?filter=1"),
    ("WPML Multilingual & Multicurrency", "https://wordpress.org/support/plugin/woocommerce-multilingual/reviews/?filter=1"),
    ("CURCY Multi Currency for WooCommerce", "https://wordpress.org/support/plugin/woo-multi-currency/reviews/?filter=1"),
]
wp_out = []
for pname, list_url in wp_plugins:
    try:
        req = urllib.request.Request(list_url, headers={"User-Agent": "Mozilla/5.0"})
        body = urllib.request.urlopen(req, timeout=15).read().decode("utf-8", "ignore")
        links = re.findall(r'href="(https://wordpress\.org/support/topic/[^"]+)"', body)
        seen = []
        for l in links:
            if l not in seen:
                seen.append(l)
        for u in seen[:4]:
            req2 = urllib.request.Request(u, headers={"User-Agent": "Mozilla/5.0"})
            b2 = urllib.request.urlopen(req2, timeout=15).read().decode("utf-8", "ignore")
            dt = re.search(r'<span class="bbp-topic-post-date">([^<]+)</span>', b2) or re.search(r'datetime="([^"]+)"', b2)
            content = re.search(r'<div class="bbp-topic-content">(.*?)</div>\s*</div>', b2, re.S)
            txt = re.sub(r"<[^>]+>", " ", content.group(1)) if content else ""
            txt = re.sub(r"\s+", " ", html.unescape(txt)).strip()
            if txt:
                wp_out.append({
                    "plugin": pname,
                    "url": u,
                    "date": dt.group(1).strip()[:10] if dt else "",
                    "quote": txt[:300],
                })
    except Exception as e:
        wp_out.append({"plugin": pname, "err": str(e)})
open(f"{out_dir}\\wp_reviews_c13.json", "w", encoding="utf-8").write(json.dumps(wp_out, indent=2))

print("HN filtered:", len(hn_out), "WP:", len(wp_out))
