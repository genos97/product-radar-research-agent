import urllib.request, urllib.parse, re, html, json

out_dir = r"c:\Users\vk7mm\Grind\startup-research\discovered-problems\evidence\tmp_c13"

# 1. HN Algolia 2025-2026 targeted phrase searches
hn_phrases = [
    ("Miro", "Miro Bending Spoons"),
    ("Miro", "Miro pricing"),
    ("Miro", "Miro expensive"),
    ("Webflow", "Webflow bandwidth"),
    ("Webflow", "Webflow pricing"),
    ("Zendesk", "Zendesk AI"),
    ("Zendesk", "Zendesk pricing"),
    ("Airtable", "Airtable record limit"),
    ("Airtable", "Airtable Bending Spoons"),
    ("Atlassian Forge", "Atlassian Forge"),
    ("Atlassian Pricing", "Atlassian all users"),
    ("WooCommerce Subscriptions", "WooCommerce Subscriptions"),
]
hn_out = []
seen_urls = set()
for label, q in hn_phrases:
    for tag in ["comment", "story"]:
        url = f"https://hn.algolia.com/api/v1/search_by_date?query={urllib.parse.quote(q)}&tags={tag}&numericFilters=created_at_i>1735689600&hitsPerPage=20"
        try:
            data = json.loads(urllib.request.urlopen(url, timeout=15).read().decode("utf-8"))
            for h in data.get("hits", []):
                u = f"https://news.ycombinator.com/item?id={h.get('objectID')}"
                if u in seen_urls:
                    continue
                txt = h.get("comment_text") or h.get("story_text") or h.get("title") or ""
                txt = re.sub(r"<[^>]+>", " ", txt)
                txt = re.sub(r"\s+", " ", html.unescape(txt)).strip()
                low = txt.lower()
                if not txt or len(txt) < 50:
                    continue
                if low.startswith("show hn:") or low.startswith("launch hn:") or "hiring" in low[:40]:
                    continue
                seen_urls.add(u)
                hn_out.append({
                    "label": label,
                    "query": q,
                    "url": u,
                    "date": (h.get("created_at") or "")[:10],
                    "points": h.get("points") or 0,
                    "quote": txt[:300],
                })
        except Exception:
            pass
open(f"{out_dir}\\hn_supplement_c13.json", "w", encoding="utf-8").write(json.dumps(hn_out, indent=2))

# 2. WP.org 1-star reviews for booking/subscription/multilingual plugins
wp_plugins = [
    ("Bookly", "https://wordpress.org/support/plugin/bookly-responsive-appointment-booking-tool/reviews/?filter=1"),
    ("Amelia", "https://wordpress.org/support/plugin/ameliabooking/reviews/?filter=1"),
    ("LatePoint", "https://wordpress.org/support/plugin/latepoint/reviews/?filter=1"),
    ("Polylang", "https://wordpress.org/support/plugin/polylang/reviews/?filter=1"),
    ("TranslatePress", "https://wordpress.org/support/plugin/translatepress-multilingual/reviews/?filter=1"),
    ("WooCommerce Payments", "https://wordpress.org/support/plugin/woocommerce-payments/reviews/?filter=1"),
]
wp_out = []
for pname, list_url in wp_plugins:
    try:
        req = urllib.request.Request(list_url, headers={"User-Agent": "Mozilla/5.0"})
        body = urllib.request.urlopen(req, timeout=15).read().decode("utf-8", "ignore")
        links = []
        for l in re.findall(r'href="(https://wordpress\.org/support/topic/[^"]+)"', body):
            if l not in links:
                links.append(l)
        for u in links[:3]:
            req2 = urllib.request.Request(u, headers={"User-Agent": "Mozilla/5.0"})
            b2 = urllib.request.urlopen(req2, timeout=15).read().decode("utf-8", "ignore")
            dt = re.search(r'datetime="([^"]+)"', b2)
            content = re.search(r'<div class="bbp-topic-content">(.*?)</div>\s*</div>', b2, re.S)
            txt = re.sub(r"<[^>]+>", " ", content.group(1)) if content else ""
            txt = re.sub(r"\s+", " ", html.unescape(txt)).strip()
            if txt and len(txt) > 30:
                wp_out.append({
                    "plugin": pname,
                    "url": u,
                    "date": dt.group(1)[:10] if dt else "2026-01-01",
                    "quote": txt[:300],
                })
    except Exception:
        pass
open(f"{out_dir}\\wp_supplement_c13.json", "w", encoding="utf-8").write(json.dumps(wp_out, indent=2))

print("HN supp:", len(hn_out), "WP supp:", len(wp_out))
