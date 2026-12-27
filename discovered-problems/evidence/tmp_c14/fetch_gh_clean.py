import urllib.request, urllib.parse, json, re

out = []

# Clean GitHub searches (search repositories & issues with exact phrases, no loose OR 50)
gh_queries = [
    ("EU AI Act Article 50 / C2PA", '"EU AI Act" "Article 50"'),
    ("C2PA content provenance", '"C2PA" "transparency" "AI"'),
    ("PPWR / Digital Product Passport", '"Digital Product Passport" "EU"'),
    ("PPWR Declaration of Conformity", '"PPWR" "packaging"'),
    ("EU Pay Transparency Directive", '"Pay Transparency" "gender pay gap"'),
    ("LearnDash / MemberPress / AutomateWoo", '"LearnDash" OR "MemberPress" OR "AutomateWoo" "price" OR "broken" OR "renewal"'),
]

for label, q in gh_queries:
    u = "https://api.github.com/search/repositories?q=" + urllib.parse.quote(q) + "&sort=updated&order=desc&per_page=5"
    try:
        req = urllib.request.Request(u, headers={"User-Agent": "product-radar-v3", "Accept": "application/vnd.github+json"})
        data = json.loads(urllib.request.urlopen(req, timeout=10).read())
        for it in data.get("items", [])[:3]:
            desc = (it.get("description") or "").strip()
            if len(desc) < 25:
                continue
            out.append({
                "channel": "Channel 2",
                "source_platform": "github_repos",
                "target_product_or_topic": label,
                "url": it.get("html_url"),
                "date": (it.get("pushed_at") or "")[:10],
                "installs_or_engagement": f"{it.get('stargazers_count', 0)} stars",
                "rating_or_score": "GitHub Repo",
                "spend_signal": "compliance_or_tooling_gap",
                "verbatim_quote": f"{it.get('full_name')}: {desc}"[:290]
            })
    except Exception as e:
        print("GH repo err", label, e)

# Also search Atlassian Community via Discourse/JSON if accessible, or WordPress.org support topics via WP API/RSS
# Let's check WordPress.org support/plugin/woocommerce/reviews/rss and paid-memberships-pro
wp_extra = [
    ("woocommerce", "WooCommerce Core / Bookings / Subscriptions"),
    ("learndash-lms", "LearnDash"),
    ("solid-security", "SolidWP"),
    ("kadence-blocks", "KadenceWP / StellarWP"),
]
import xml.etree.ElementTree as ET, html
for slug, name in wp_extra:
    url = f"https://wordpress.org/support/plugin/{slug}/reviews/rss/"
    try:
        req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
        xml_data = urllib.request.urlopen(req, timeout=10).read()
        root = ET.fromstring(xml_data)
        cnt = 0
        for item in root.findall(".//item"):
            title = item.findtext("title") or ""
            link = item.findtext("link") or ""
            pub = item.findtext("pubDate") or ""
            desc = item.findtext("description") or ""
            desc_clean = re.sub(r"\s+", " ", re.sub("<[^>]+>", " ", html.unescape(desc))).strip()
            if "1 star" in desc_clean.lower() or "2 star" in desc_clean.lower() or "3 star" in desc_clean.lower():
                out.append({
                    "channel": "Channel 1",
                    "source_platform": "wordpress_org_reviews",
                    "target_product_or_topic": name,
                    "url": link,
                    "date": pub[:16],
                    "installs_or_engagement": "WP Plugin Review",
                    "rating_or_score": "1-3★",
                    "spend_signal": "wp_paid_plugin_or_upsell_complaint",
                    "verbatim_quote": (title + ": " + desc_clean)[:290]
                })
                cnt += 1
                if cnt >= 4:
                    break
    except Exception as e:
        print("WP extra err", slug, e)

with open(r"c:\Users\vk7mm\Grind\startup-research\discovered-problems\evidence\tmp_c14\gh_wp_clean.json", "w", encoding="utf-8") as f:
    json.dump(out, f, indent=2)
print("Saved", len(out), "rows to gh_wp_clean.json")
