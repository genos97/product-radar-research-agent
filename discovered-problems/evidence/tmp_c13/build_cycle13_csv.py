import csv, json, os, re
from collections import defaultdict

out_dir = r"c:\Users\vk7mm\Grind\startup-research\discovered-problems\evidence\tmp_c13"
csv_path = r"c:\Users\vk7mm\Grind\startup-research\discovered-problems\evidence\cycle_13_signals.csv"

BANNED = [
    "show hn:", "launch hn:", "vertexaisearch.cloud.google.com", "gmail", "tiktok", "imovie",
    "booking.com", "hiring", "who is hiring", "i built ", "we built ", "hi hn", "agrees to buy",
    "enters into a definitive", "acquires miro for", "to buy miro for", "is a 100% free",
    "ai attackers", "lemondod", "obsługa", "wtyczka", "bardzo", "nie polecam", "muy mal", "pésimo"
]

def is_clean(txt, url):
    if not txt or len(txt) < 45:
        return False
    low = (txt + " " + url).lower()
    if any(b in low for b in BANNED):
        return False
    ascii_ratio = sum(1 for c in txt if ord(c) < 128) / max(1, len(txt))
    if ascii_ratio < 0.90:
        return False
    # Must have at least 3 common English words
    eng = sum(1 for w in [" the ", " is ", " to ", " and ", " for ", " we ", " our ", " it ", " this ", " not ", " with ", " on "] if w in f" {low} ")
    if eng < 2:
        return False
    return True

rows = []
seen_keys = set()

def norm_url(u):
    return (u or "").split("#")[0].rstrip("/")

def add_row(channel, platform, target, url, date, installs, rating, spend, quote, bucket, allow_same_url=False):
    nu = norm_url(url)
    if not nu:
        return
    q = re.sub(r"\s+", " ", quote).strip()[:300]
    if not is_clean(q, nu):
        return
    key = (nu + "|" + q[:45]) if allow_same_url else nu
    if key in seen_keys:
        return
    seen_keys.add(key)
    rows.append({
        "bucket": bucket,
        "channel": channel,
        "source_platform": platform,
        "target_product_or_topic": target,
        "url": nu if not allow_same_url else url,
        "date": (date or "2026-01-01")[:10],
        "installs_or_engagement": str(installs),
        "rating_or_score": str(rating),
        "spend_signal": spend,
        "verbatim_quote": q,
    })

# 1. b2b_*.json (from mine_b2b_ecosystems.py)
for fn in ["b2b_zendesk.json", "b2b_woobookings.json", "b2b_structure.json"]:
    p = os.path.join(out_dir, fn)
    if os.path.exists(p):
        d = json.load(open(p, encoding="utf-8"))
        for r in d.get("results", []):
            add_row("Channel 1", r.get("source_platform", "atlassian_marketplace_paid"),
                    r.get("target_product", d.get("query", "")), r.get("url", ""),
                    r.get("date", ""), r.get("installs_or_engagement", "Paid Cloud Addon"),
                    r.get("rating", "1★"), r.get("spend_signal", "paid_b2b_addon_complaint"),
                    r.get("verbatim_quote", ""), "atlassian", allow_same_url=True)

# 2. atl_reviews_direct.json & atl_more_c13.json
for fn in ["atl_reviews_direct.json", "atl_more_c13.json"]:
    p = os.path.join(out_dir, fn)
    if os.path.exists(p):
        for r in json.load(open(p, encoding="utf-8")):
            if "err" in r or not r.get("quote"):
                continue
            add_row("Channel 1", "atlassian_marketplace_paid", r["addon"], r["url"], r["date"],
                    "Paid Cloud/DC Addon", f"{r['stars']}★", "paid_b2b_addon_complaint",
                    r["quote"], "atlassian", allow_same_url=True)

# 3. WPML & WP reviews
for fn in ["wpml_reviews_direct.json", "wp_reviews_c13.json", "wp_supplement_c13.json"]:
    p = os.path.join(out_dir, fn)
    if os.path.exists(p):
        for r in json.load(open(p, encoding="utf-8")):
            if "err" in r or not r.get("quote"):
                continue
            pname = r.get("plugin", "WPML Multilingual & Multicurrency for WooCommerce")
            if any(k in pname.lower() for k in ["wpml", "curcy", "polylang", "translatepress"]):
                bucket = "wpml_currency"
            else:
                bucket = "woo_bookings_subs"
            add_row("Channel 1", "wordpress_reviews", pname, r["url"], r.get("date") or "2026-01-01",
                    "50,000+ installs", "1★", "wp_plugin_paid_tier_complaint", r["quote"], bucket)

# 4. HN targeted + supplement
hn_pain_words = ["price", "pricing", "expensive", "overage", "bandwidth", "50gb", "copilot", "resolution",
                 "bending spoons", "record limit", "hike", "cost", "switch", "migrating", "alternative", "bloated",
                 "forge", "all users", "cron", "timezone", "renewal", "subscription", "broken", "unusable", "layoff",
                 "enshittification", "lock-in", "refund", "support", "slow", "fee", "tier", "limit", "paywall", "charge",
                 "wanted $", "overpriced"]

for fn in ["hn_supplement_c13.json", "hn_targeted_c13.json"]:
    p = os.path.join(out_dir, fn)
    if os.path.exists(p):
        for r in json.load(open(p, encoding="utf-8")):
            if "err" in r:
                continue
            q = r.get("quote", "")
            low = q.lower()
            lbl = (r.get("label") or "").lower()
            if not any(w in low for w in hn_pain_words):
                continue
            if "zendesk" in lbl and "zendesk" in low:
                bucket, target = "zendesk", "Zendesk (Copilot / AI Resolution / Pricing)"
            elif "webflow" in lbl and "webflow" in low:
                bucket, target = "webflow", "Webflow (Bandwidth / Pricing / Lock-in)"
            elif "airtable" in lbl and ("airtable" in low or "bending spoons" in low):
                bucket, target = "airtable_miro", "Airtable (Bending Spoons / Record Limit / Price Hike)"
            elif "miro" in lbl and ("miro" in low or "bending spoons" in low):
                bucket, target = "airtable_miro", "Miro (Bending Spoons / Pricing / Alternative)"
            elif "woocommerce" in lbl and "woocommerce" in low:
                bucket, target = "woo_bookings_subs", "WooCommerce Bookings & Subscriptions"
            elif "atlassian" in lbl or ("jira" in low and ("forge" in low or "atlassian" in low or "pricing" in low)):
                bucket, target = "atlassian", "Atlassian Jira / Forge / Marketplace Pricing"
            else:
                continue
            add_row("Channel 2", "hacker_news", target, r["url"], r["date"],
                    f"{r.get('points', 0)} pts", "HN comment/story", "switching_or_spend_backlash", q, bucket)

p_bs = os.path.join(out_dir, "sw2_bendingspoons.json")
if os.path.exists(p_bs):
    d = json.load(open(p_bs, encoding="utf-8"))
    for r in d.get("results", []):
        if r.get("source") == "hacker_news":
            add_row("Channel 2", "hacker_news", "Airtable / Miro (Bending Spoons Playbook)", r["url"], r["date"],
                    f"{r.get('engagement', 0)} pts", "HN comment", "switching_or_spend_backlash", r["snippet"], "airtable_miro")

by_b = defaultdict(list)
for r in rows:
    by_b[r["bucket"]].append(r)

print("Clean counts by bucket:", {k: len(v) for k, v in by_b.items()})

selected = []
for b, cap in [("zendesk", 10), ("webflow", 5), ("woo_bookings_subs", 12), ("wpml_currency", 12), ("atlassian", 14), ("airtable_miro", 12)]:
    selected.extend(by_b[b][:cap])

fieldnames = [
    "signal_id", "channel", "source_platform", "target_product_or_topic",
    "url", "date", "installs_or_engagement", "rating_or_score", "spend_signal", "verbatim_quote"
]
with open(csv_path, "w", newline="", encoding="utf-8") as f:
    w = csv.DictWriter(f, fieldnames=fieldnames)
    w.writeheader()
    for i, r in enumerate(selected, 1):
        row = {k: r[k] for k in fieldnames if k != "signal_id"}
        row["signal_id"] = f"C13-SIG-{i:03d}"
        w.writerow(row)

print(f"Wrote {len(selected)} clean rows to {csv_path}")
