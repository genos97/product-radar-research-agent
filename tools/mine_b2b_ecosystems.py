#!/usr/bin/env python3
"""
mine_b2b_ecosystems.py (Product Radar v3)
Mines REAL verbatim 1-3 star buyer complaints (never marketing blurbs) across unblocked ecosystems:
  1. Atlassian Marketplace REST API v2 (cost=paid Cloud add-ons + actual 1-3 star reviews)
  2. WordPress.org ACTUAL 1-3 star Reviews RSS (paired with active_installs >= 10,000)
  3. Mozilla AMO API v5 (addons + actual 1-2 star user review bodies)
  4. Google Play Prosumer/B2B Reviews (via google-play-scraper, banning consumer giants)
  5. Shopify App Store HTML Search (extracts app listings + ratings for follow-up inspection)

Supports --exclude-memory <tested_topics_memory.json> for cross-cycle deduplication.
"""

import argparse
import csv
import datetime as dt
import email.utils
import html
import json
import os
import re
import sys
import time
import urllib.error
import urllib.parse
import urllib.request
import xml.etree.ElementTree as ET

UA = "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 ProductRadar/3.0"

BANNED_CONSUMER_GIANTS = {
    "gmail", "booking.com", "airbnb", "expedia", "tiktok", "roblox", "instagram",
    "facebook", "whatsapp", "netflix", "spotify", "uber", "lyft", "snapchat",
    "youtube studio", "imovie", "capcut", "inshot", "video lite", "discord",
    "video downloader", "videoverb", "videomaster", "magisto", "podvio", "vimeocreate",
    "acrobat reader", "smallpdf", "hubspot sales", "wcag color contrast",
    "table capture", "instant data scraper", "draw.io",
    "shipbob", "pirate ship", "veeqo", "easyship", "shippo", "netsuite", "sps commerce",
}

BANNED_FREEMIUM_WP_SLUGS = {
    "elementor", "wordpress-seo", "jetpack", "wpforms-lite", "google-site-kit",
    "complianz-gdpr", "easy-digital-downloads", "contact-form-7", "woocommerce",
    "wordfence", "akismet", "all-in-one-seo-pack", "updraftplus",
    "litespeed-cache", "wp-super-cache", "really-simple-ssl",
}

SHOPIFY_CATEGORY_MAP = {
    "orders-and-shipping": ("order", "ship", "fulfill", "return", "track", "chargeback", "dispute", "print", "invoice"),
    "finances": ("tax", "invoice", "accounting", "erp", "chargeback", "payout", "billing", "net"),
    "selling-products": ("wholesale", "b2b", "subscription", "bundle", "variant", "option", "booking", "price"),
    "store-management": ("inventory", "export", "import", "sync", "warehouse", "csv", "excel", "erp", "form"),
}


def now_utc():
    return dt.datetime.now(dt.timezone.utc)


def clean_text(text):
    if not text:
        return ""
    text = html.unescape(text)
    text = re.sub(r"<[^>]+>", " ", text)
    return re.sub(r"\s+", " ", text).strip()


NOISE_COMPLAINT_RE = re.compile(
    r"\b(?:spam\s+emails?|marketing\s+emails?|unsolicited\s+emails?|cold\s+emails?|unsubscribe)\b",
    re.I,
)


FREE_CORE_ANCHOR_RE = re.compile(
    r"(?:\$\s*0(?:\.00)?\s*/\s*(?:mo|month|yr|year)|free\s+forever|free\s+plan(?:\s+available)?|free\s+to\s+install|free\s+tier|100%\s+free)",
    re.I,
)

PLATFORM_API_BOUNDARY_RE = re.compile(
    r"\b(?:apple\s+pay|google\s+pay|shop\s+pay|paypal\s+express)\b.{0,40}\b(?:post[- ]purchase|upsell|checkout\s+extension)\b"
    r"|\b(?:100\s+variant\s+limit|max\s+100\s+variants)\b"
    r"|\b(?:hubdoc|smart\s+document\s+capture)\b",
    re.I,
)


def is_noise_complaint(text):
    return bool(NOISE_COMPLAINT_RE.search(text or "") or PLATFORM_API_BOUNDARY_RE.search(text or ""))


def truncate_quote(text, max_len=300):
    """Truncate verbatim quote cleanly at a word boundary."""
    t = (text or "").strip()
    if len(t) <= max_len:
        return t
    cut = t[: max_len - 3].rsplit(" ", 1)[0].rstrip(" ,;:-")
    return (cut or t[: max_len - 3]) + "..."


def cap_source_share(rows, max_pct=0.40):
    """Cap any single source_platform to <= max_pct when >= 2 platforms are present."""
    if not rows or max_pct <= 0 or max_pct >= 1:
        return rows
    counts = {}
    for r in rows:
        p = r.get("source_platform", "unknown")
        counts[p] = counts.get(p, 0) + 1
    if len(counts) < 2:
        return rows
    total = len(rows)
    non_max = total - max(counts.values())
    if non_max == 0:
        return rows
    # Solve cap <= max_pct * (non_max + cap) -> cap <= (max_pct / (1 - max_pct)) * non_max
    cap = max(1, int((max_pct / (1.0 - max_pct)) * non_max))
    kept, seen_counts = [], {}
    for r in rows:
        p = r.get("source_platform", "unknown")
        c = seen_counts.get(p, 0)
        if c < cap:
            kept.append(r)
            seen_counts[p] = c + 1
    return kept


def cap_platform_share(rows, platform, max_pct=0.20):
    """Cap a specific source_platform (e.g. atlassian_marketplace_paid) to <= max_pct when other platforms exist."""
    if not rows or max_pct <= 0 or max_pct >= 1:
        return rows
    other_count = sum(1 for r in rows if r.get("source_platform") != platform)
    if other_count == 0:
        return rows
    cap = max(1, int((max_pct / (1.0 - max_pct)) * other_count))
    kept, plat_count = [], 0
    for r in rows:
        if r.get("source_platform") == platform:
            if plat_count >= cap:
                continue
            plat_count += 1
        kept.append(r)
    return kept


def http_get(url, headers=None, timeout=15):
    hdrs = {"User-Agent": UA}
    if headers:
        hdrs.update(headers)
    req = urllib.request.Request(url, headers=hdrs)
    try:
        with urllib.request.urlopen(req, timeout=timeout) as r:
            return r.read().decode("utf-8", errors="replace"), r.status, None
    except urllib.error.HTTPError as e:
        return "", e.code, f"HTTP {e.code}: {e.reason}"
    except Exception as e:
        return "", 0, str(e)


def load_catalog_exclusions(catalog_path=""):
    """Load cataloged product names & wedge keywords from master_product_catalog.csv for Phase-1 deduplication."""
    if not catalog_path:
        default_path = os.path.join(
            os.path.dirname(os.path.dirname(os.path.abspath(__file__))),
            "final-reports",
            "master_product_catalog.csv",
        )
        catalog_path = default_path if os.path.exists(default_path) else ""
    if not catalog_path or not os.path.exists(catalog_path):
        return set()
    keywords = set()
    try:
        with open(catalog_path, "r", encoding="utf-8", newline="") as f:
            for row in csv.DictReader(f):
                name = (row.get("name") or "").strip().lower()
                wedge = (row.get("one_line_wedge") or "").strip().lower()
                if len(name) >= 5:
                    keywords.add(name)
                # Extract explicit "vs <incumbent>" phrases and multi-word domain phrases
                if " vs " in wedge:
                    vs_part = wedge.split(" vs ", 1)[1]
                    for token in re.findall(r"[a-z0-9][a-z0-9.+/-]{3,}", vs_part):
                        if token not in {"whole-instance", "flat-tier", "flat-rate", "native", "forge", "cloud", "shopify", "jira"}:
                            keywords.add(token)
    except Exception:
        return set()
    return keywords


def is_catalog_duplicate(row, catalog_keywords):
    if not catalog_keywords:
        return False
    haystack = (
        f"{row.get('target_product', '')} {row.get('verbatim_quote', '')} {row.get('query', '')}"
    ).lower()
    return any(kw in haystack for kw in catalog_keywords)


def load_memory(mem_path):
    if not mem_path or not os.path.exists(mem_path):
        return set(), set()
    try:
        with open(mem_path, "r", encoding="utf-8") as f:
            d = json.load(f)
        urls = set(d.get("mined_urls", []))
        topics = set(t.lower() for t in d.get("killed_topics", []))
        return urls, topics
    except Exception:
        return set(), set()


def is_banned(name):
    low = (name or "").lower()
    return any(g in low for g in BANNED_CONSUMER_GIANTS)


def parse_review_date(date_str):
    if not date_str:
        return None
    s = date_str.strip()
    for fmt in ("%Y-%m-%d", "%B %d, %Y", "%b %d, %Y"):
        try:
            return dt.datetime.strptime(s[:24], fmt).replace(tzinfo=dt.timezone.utc)
        except ValueError:
            pass
    try:
        parsed = email.utils.parsedate_to_datetime(s)
        if parsed.tzinfo is None:
            parsed = parsed.replace(tzinfo=dt.timezone.utc)
        return parsed
    except Exception:
        return None


def is_recent_date(date_str, max_age_days=540):
    if not max_age_days or max_age_days <= 0:
        return True
    parsed = parse_review_date(date_str)
    if parsed is None:
        return False
    return (now_utc() - parsed).days <= max_age_days


FREE_LITE_RE = re.compile(r"(?:\.free$|\.lite$|-free$|-lite$|\((?:free|lite)\))", re.I)


def is_free_or_lite_addon(slug_or_key, name=""):
    return bool(FREE_LITE_RE.search(slug_or_key or "") or FREE_LITE_RE.search(name or ""))


PAID_TIER_RE = re.compile(
    r"(\$\s*\d+(?:\.\d{2})?\s*/\s*(?:mo|month|yr|year|seat)|"
    r"\b(?:paid\s+plan|pro\s+version|premium\s+version|pricing\s+tier|annual\s+license|"
    r"subscription\s+required|paywall|upgrade\s+to\s+pro|enterprise\s+plan)\b)",
    re.I,
)
MONTHLY_PRICE_RE = re.compile(r"\$\s*(\d+(?:\.\d{2})?)\s*/\s*(?:mo|month)\b", re.I)
YEARLY_PRICE_RE = re.compile(r"\$\s*(\d+(?:\.\d{2})?)\s*/\s*(?:yr|year)\b", re.I)


def has_explicit_paid_price(*texts, min_monthly=29.0, min_yearly=290.0):
    """Require an explicit >=$29/mo or >=$290/yr price marker (no soft keyword fallback)."""
    combined = " ".join(t for t in texts if t)
    if not combined:
        return False
    monthly = [float(p) for p in MONTHLY_PRICE_RE.findall(combined)]
    yearly = [float(p) for p in YEARLY_PRICE_RE.findall(combined)]
    return (bool(monthly) and max(monthly) >= min_monthly) or (bool(yearly) and max(yearly) >= min_yearly)


def has_paid_tier_signal(*texts, min_monthly=29.0, min_yearly=290.0):
    """Verify commercial paid-tier backing and reject explicit sub-$29/mo (<$290/yr) tiers."""
    combined = " ".join(t for t in texts if t)
    if not combined:
        return False
    monthly = [float(p) for p in MONTHLY_PRICE_RE.findall(combined)]
    yearly = [float(p) for p in YEARLY_PRICE_RE.findall(combined)]
    if monthly or yearly:
        return (bool(monthly) and max(monthly) >= min_monthly) or (bool(yearly) and max(yearly) >= min_yearly)
    return bool(PAID_TIER_RE.search(combined))


def mine_atlassian(query, limit=20, max_review_pages=2, seen_urls=None, max_age_days=540):
    seen_urls = seen_urls or set()
    url = (
        "https://marketplace.atlassian.com/rest/2/addons?"
        f"hosting=cloud&cost=paid&text={urllib.parse.quote(query)}&limit={limit}"
    )
    raw, status, err = http_get(url, headers={"Accept": "application/json"})
    results = []
    if err or not raw:
        return results, f"Atlassian API ({status}): {err}"
    addons = json.loads(raw).get("_embedded", {}).get("addons", [])
    for a in addons:
        key = a.get("key")
        name = a.get("name", key)
        if not key or is_banned(name) or is_free_or_lite_addon(key, name):
            continue
        addon_added = 0
        for page in range(max_review_pages):
            offset = page * 25
            rev_url = (
                f"https://marketplace.atlassian.com/rest/2/addons/{urllib.parse.quote(key)}/reviews"
                f"?offset={offset}&limit=25"
            )
            r_raw, r_st, r_err = http_get(rev_url, headers={"Accept": "application/json"})
            if r_err or not r_raw:
                break
            payload = json.loads(r_raw)
            revs = payload.get("_embedded", {}).get("reviews", [])
            if not revs:
                break
            for rv in revs:
                stars = int(rv.get("stars") or 5)
                body = clean_text(rv.get("review") or "")
                rev_date = (rv.get("date") or "")[:10]
                if not is_recent_date(rev_date, max_age_days):
                    continue
                if stars <= 2 and len(body) >= 35 and not is_noise_complaint(body):
                    web_url = f"https://marketplace.atlassian.com/apps/{a.get('id', '')}/{key}?tab=reviews"
                    if web_url in seen_urls:
                        continue
                    results.append({
                        "source_platform": "atlassian_marketplace_paid",
                        "query": query,
                        "target_product": name,
                        "url": web_url,
                        "date": rev_date,
                        "installs_or_engagement": "Paid Cloud Addon",
                        "rating": f"{stars}★",
                        "spend_signal": "paid_b2b_addon_complaint",
                        "verbatim_quote": truncate_quote(body, 300),
                    })
                    addon_added += 1
                    if addon_added >= 4:
                        break
            if addon_added >= 4 or "next" not in payload.get("_links", {}):
                break
            time.sleep(0.15)
        time.sleep(0.2)
    return results, None


def mine_wp_reviews(query, min_installs=10000, plugins_limit=8, seen_urls=None, max_age_days=540, require_paid_gate=True):
    seen_urls = seen_urls or set()
    url = (
        "https://api.wordpress.org/plugins/info/1.2/?action=query_plugins"
        f"&request[search]={urllib.parse.quote(query)}&request[per_page]=30"
    )
    raw, status, err = http_get(url)
    results = []
    if err or not raw:
        return results, f"WP API ({status}): {err}"
    plugins = json.loads(raw).get("plugins", [])
    checked = 0
    for p in plugins:
        installs = int(p.get("active_installs") or 0)
        slug = p.get("slug", "")
        name = clean_text(p.get("name", slug))
        short_desc = clean_text(p.get("short_description", ""))
        if installs < min_installs or not slug or slug.lower() in BANNED_FREEMIUM_WP_SLUGS or is_banned(name) or is_free_or_lite_addon(slug, name):
            continue
        checked += 1
        rss_url = f"https://wordpress.org/support/plugin/{slug}/reviews/feed/"
        r_raw, _, r_err = http_get(rss_url)
        if r_err or not r_raw:
            continue
        try:
            root = ET.fromstring(r_raw)
        except ET.ParseError:
            continue
        plugin_added = 0
        for item in root.findall("./channel/item")[:10]:
            title = clean_text(item.findtext("title") or "")
            link = (item.findtext("link") or "").strip()
            pub_raw = (item.findtext("pubDate") or "").strip()
            if not is_recent_date(pub_raw, max_age_days):
                continue
            parsed_dt = parse_review_date(pub_raw)
            pub = parsed_dt.strftime("%Y-%m-%d") if parsed_dt else pub_raw[:16]
            desc = clean_text(item.findtext("description") or "")
            if require_paid_gate:
                if FREE_CORE_ANCHOR_RE.search(f"{short_desc} {title} {desc}") and not has_explicit_paid_price(name, short_desc, title, desc, min_monthly=49.0, min_yearly=490.0):
                    continue
                if not has_paid_tier_signal(name, short_desc, title, desc):
                    continue
            if is_noise_complaint(f"{title} {desc}"):
                continue
            # WP review RSS prefixes '(5 stars)' or 'Rating: 1 stars' - strictly reject 3, 4 & 5 star reviews!
            combined = (title + " " + desc).lower()
            if re.search(r"\b[345]\s*stars?\b", combined):
                continue
            is_neg = (
                any(s in combined for s in ["1 star", "2 star"])
                or any(w in combined for w in [
                    "broken", "broke", "paywall", "expensive", "useless", "waste",
                    "stopped", "bug", "pro version", "bloat", "refund", "cancel"
                ])
            )
            if is_neg and len(desc) >= 40 and link not in seen_urls:
                results.append({
                    "source_platform": "wordpress_reviews_rss",
                    "query": query,
                    "target_product": f"{name} ({installs:,}+ installs)",
                    "url": link or f"https://wordpress.org/support/plugin/{slug}/reviews/",
                    "date": pub,
                    "installs_or_engagement": f"{installs:,}+ installs",
                    "rating": "1-2★ review",
                    "spend_signal": "wp_plugin_paid_tier_complaint" if require_paid_gate else "wp_plugin_verbatim_complaint",
                    "verbatim_quote": f"{title}: {desc}"[:300],
                })
                plugin_added += 1
                if plugin_added >= 2:
                    break
        if checked >= plugins_limit:
            break
        time.sleep(0.2)
    return results, None


def mine_amo(query, limit=8, seen_urls=None, max_age_days=540, require_paid_gate=True):
    seen_urls = seen_urls or set()
    url = f"https://addons.mozilla.org/api/v5/addons/search/?q={urllib.parse.quote(query)}&sort=users&page_size={limit}"
    raw, status, err = http_get(url, headers={"Accept": "application/json"})
    results = []
    if err or not raw:
        return results, f"AMO API ({status}): {err}"
    for ad in json.loads(raw).get("results", []):
        slug = ad.get("slug")
        users = int(ad.get("average_daily_users") or 0)
        name_obj = ad.get("name") or {}
        name = name_obj.get("en-US") or next(iter(name_obj.values()), slug)
        summary_obj = ad.get("summary") or {}
        summary = clean_text(summary_obj.get("en-US") or next(iter(summary_obj.values()), ""))
        if not slug or users < 5000 or is_banned(name):
            continue
        for score in (1, 2):
            r_url = f"https://addons.mozilla.org/api/v5/ratings/rating/?addon={urllib.parse.quote(slug)}&score={score}&page_size=5"
            r_raw, _, r_err = http_get(r_url, headers={"Accept": "application/json"})
            if r_err or not r_raw:
                continue
            for rt in json.loads(r_raw).get("results", []):
                body = clean_text(rt.get("body") or "")
                rev_date = (rt.get("created") or "")[:10]
                if not is_recent_date(rev_date, max_age_days):
                    continue
                if require_paid_gate and not has_explicit_paid_price(name, summary, body):
                    continue
                if len(body) >= 35 and not is_noise_complaint(body):
                    rev_link = f"https://addons.mozilla.org/en-US/firefox/addon/{slug}/reviews/"
                    if rev_link in seen_urls:
                        continue
                    results.append({
                        "source_platform": "mozilla_amo_reviews",
                        "query": query,
                        "target_product": f"{name} ({users:,} daily users)",
                        "url": rev_link,
                        "date": rev_date,
                        "installs_or_engagement": f"{users:,} daily users",
                        "rating": f"{score}★",
                        "spend_signal": "browser_ext_paid_tier_complaint" if require_paid_gate else "browser_ext_verbatim_complaint",
                        "verbatim_quote": truncate_quote(body, 300),
                    })
        time.sleep(0.2)
    return results, None


def mine_gplay(query, limit=4, seen_urls=None, max_age_days=540):
    seen_urls = seen_urls or set()
    try:
        from google_play_scraper import search as gp_search, reviews as gp_reviews, Sort
    except ImportError:
        return [], "google_play_scraper not installed"
    results = []
    try:
        apps = gp_search(query, lang="en", country="us", n_hits=limit)
    except Exception as e:
        return [], f"GPlay search error: {e}"
    for a in apps:
        app_id = a.get("appId")
        title = a.get("title", app_id)
        if not app_id or is_banned(title):
            continue
        try:
            revs, _ = gp_reviews(app_id, lang="en", country="us", sort=Sort.NEWEST, count=20)
        except Exception:
            continue
        added = 0
        for rv in revs:
            score = int(rv.get("score") or 5)
            body = clean_text(rv.get("content") or "")
            rev_date = str(rv.get("at") or "")[:10]
            if not is_recent_date(rev_date, max_age_days):
                continue
            if score <= 2 and len(body) >= 40:
                u = f"https://play.google.com/store/apps/details?id={app_id}"
                if u in seen_urls:
                    continue
                results.append({
                    "source_platform": "google_play_reviews",
                    "query": query,
                    "target_product": f"{title} ({a.get('installs', 'N/A')})",
                    "url": u,
                    "date": rev_date,
                    "installs_or_engagement": str(a.get("installs") or "N/A"),
                    "rating": f"{score}★",
                    "spend_signal": "mobile_prosumer_complaint",
                    "verbatim_quote": body[:300],
                })
                added += 1
                if added >= 3:
                    break
        time.sleep(0.25)
    return results, None


def mine_shopify(query, limit=10, seen_urls=None, max_age_days=540):
    seen_urls = seen_urls or set()
    q_low = (query or "").lower()
    tokens = [t for t in re.findall(r"[a-z0-9]+", q_low) if len(t) >= 3]
    cats = [c for c, kws in SHOPIFY_CATEGORY_MAP.items() if any(k in q_low for k in kws)]
    if not cats:
        cats = ["store-management", "orders-and-shipping"]

    skip_slugs = {"cdn", "categories", "stories", "search", "login", "partners", "sitemap", "set", "partner"}
    discovered = []
    search_url = f"https://apps.shopify.com/search?q={urllib.parse.quote(query)}&pricing=paid"
    # Shopify search results load inside a deferred Turbo Frame; pass Turbo-Frame header to get actual app cards.
    s_raw, _, s_err = http_get(search_url, headers={"Turbo-Frame": "search_page", "Accept-Language": "en-US,en;q=0.9"})
    if not s_err and s_raw:
        for slug in re.findall(r"https://apps\.shopify\.com/([a-z0-9-]+)\?", s_raw):
            if slug not in skip_slugs and slug not in discovered:
                discovered.append(slug)

    if len(discovered) < limit:
        for cat in cats[:2]:
            c_raw, _, c_err = http_get(f"https://apps.shopify.com/categories/{cat}")
            if c_err or not c_raw:
                continue
            for slug in re.findall(r"https://apps\.shopify\.com/([a-z0-9-]+)\?", c_raw):
                if slug not in skip_slugs and slug not in discovered:
                    discovered.append(slug)
            time.sleep(0.2)

    if tokens:
        discovered.sort(key=lambda s: sum(1 for t in tokens if t in s), reverse=True)

    results = []
    for slug in discovered[:limit]:
        if is_free_or_lite_addon(slug) or is_banned(slug.replace("-", " ")):
            continue
        listing_url = f"https://apps.shopify.com/{slug}"
        l_raw, l_status, l_err = http_get(listing_url, headers={"Accept-Language": "en-US,en;q=0.9"})
        if l_err or l_status != 200 or not l_raw:
            continue
        l_plain_low = clean_text(l_raw).lower()
        if any(m in l_plain_low for m in ("this app is no longer available", "no longer listed on the shopify app store", "has been shut down")):
            continue
        # Scope pricing check to the app's own pricing section so "Related apps" cards don't trigger false free-plan rejections.
        pricing_block = l_raw.split('id="adp-pricing"', 1)[-1].split('id="adp-reviews"', 1)[0] if 'id="adp-pricing"' in l_raw else l_raw
        pricing_plain = clean_text(pricing_block)
        pricing_low = pricing_plain.lower()
        if re.search(r"\b(?:free\s+forever|100%\s+free)\b|\$\s*0(?:\.00)?\s*/\s*(?:mo|month|yr|year)\b", pricing_low):
            continue
        monthly_prices = [float(p) for p in MONTHLY_PRICE_RE.findall(pricing_plain)]
        yearly_prices = [float(p) for p in YEARLY_PRICE_RE.findall(pricing_plain)]
        inr_monthly = [float(p.replace(",", "")) / 84.0 for p in re.findall(r"₹\s*([\d,]+(?:\.\d{1,2})?)\s*(?:INR)?\s*/\s*(?:mo|month)", pricing_plain, re.I)]
        inr_yearly = [float(p.replace(",", "")) / 84.0 for p in re.findall(r"₹\s*([\d,]+(?:\.\d{1,2})?)\s*(?:INR)?\s*/\s*(?:yr|year)", pricing_plain, re.I)]
        all_monthly = monthly_prices + inr_monthly
        all_yearly = yearly_prices + inr_yearly
        has_valid_monthly = bool(all_monthly) and max(all_monthly) >= 29.0
        has_valid_yearly = (not all_monthly) and bool(all_yearly) and max(all_yearly) >= 290.0
        if not (has_valid_monthly or has_valid_yearly):
            continue
        price_tag = (
            f"${min(all_monthly):.0f}-${max(all_monthly):.0f}/mo"
            if has_valid_monthly
            else f"${min(all_yearly):.0f}/yr"
        )

        rev_url = f"https://apps.shopify.com/{slug}/reviews?ratings[]=1&ratings[]=2&ratings[]=3"
        if rev_url in seen_urls:
            continue
        r_raw, _, r_err = http_get(rev_url, headers={"Accept-Language": "en-US,en;q=0.9"})
        if r_err or not r_raw:
            continue
        blocks = r_raw.split("data-merchant-review=")[1:10]
        app_added = 0
        for blk in blocks:
            star_m = re.search(r'aria-label="([1-5]) out of 5 stars"', blk)
            stars = int(star_m.group(1)) if star_m else 1
            plain = clean_text(blk.split(">", 1)[-1])
            date_m = re.search(r"\b([A-Z][a-z]+ \d{1,2}, \d{4})\b", plain)
            rev_date_raw = date_m.group(1) if date_m else ""
            if not is_recent_date(rev_date_raw, max_age_days):
                continue
            parsed_dt = parse_review_date(rev_date_raw)
            rev_date = parsed_dt.strftime("%Y-%m-%d") if parsed_dt else rev_date_raw
            body = plain[date_m.end():].strip() if date_m else plain
            if stars <= 3 and len(body) >= 40 and not is_noise_complaint(body):
                results.append({
                    "source_platform": "shopify_app_store",
                    "query": query,
                    "target_product": slug,
                    "url": rev_url,
                    "date": rev_date,
                    "installs_or_engagement": "Shopify App Store 1-3★",
                    "rating": f"{stars}★",
                    "spend_signal": f"shopify_paid_plan ({price_tag})",
                    "verbatim_quote": truncate_quote(body, 300),
                })
                app_added += 1
                if app_added >= 3:
                    break
        time.sleep(0.25)
    return results, None


def main():
    parser = argparse.ArgumentParser(description="Mine verbatim 1-3 star complaints across B2B/prosumer ecosystems.")
    parser.add_argument("--query", required=True, help="Niche query (e.g. 'jira workflow', 'woocommerce checkout', 'pdf annotation')")
    parser.add_argument("--sources", default="shopify,wp_reviews,atlassian,amo", help="Comma-separated: shopify,wp_reviews,atlassian,amo,gplay")
    parser.add_argument("--max-age-days", type=int, default=540, help="Drop reviews older than N days (default 540)")
    parser.add_argument("--no-paid-gate", action="store_true", help="Disable paid-tier gate on wp_reviews and amo")
    parser.add_argument("--max-source-pct", type=float, default=0.35, help="Cap any single source_platform share when >=2 sources return rows (default 0.35)")
    parser.add_argument("--exclude-memory", default="", help="Path to tested_topics_memory.json")
    parser.add_argument("--exclude-catalog", default="", help="Path to master_product_catalog.csv (auto-loaded if present)")
    parser.add_argument("--out-csv", default="", help="Optional CSV output")
    parser.add_argument("--out-json", default="", help="Optional JSON output")
    args = parser.parse_args()

    seen_urls, killed_topics = load_memory(args.exclude_memory)
    catalog_keywords = load_catalog_exclusions(args.exclude_catalog)
    srcs = [s.strip().lower() for s in args.sources.split(",") if s.strip()]
    require_paid_gate = not args.no_paid_gate
    all_rows, errors = [], []

    if "atlassian" in srcs:
        rows, err = mine_atlassian(args.query, seen_urls=seen_urls, max_age_days=args.max_age_days)
        all_rows.extend(rows)
        if err: errors.append(err)
    if "shopify" in srcs:
        rows, err = mine_shopify(args.query, seen_urls=seen_urls, max_age_days=args.max_age_days)
        all_rows.extend(rows)
        if err: errors.append(err)
    if "wp_reviews" in srcs:
        rows, err = mine_wp_reviews(args.query, seen_urls=seen_urls, max_age_days=args.max_age_days, require_paid_gate=require_paid_gate)
        all_rows.extend(rows)
        if err: errors.append(err)
    if "amo" in srcs:
        rows, err = mine_amo(args.query, seen_urls=seen_urls, max_age_days=args.max_age_days, require_paid_gate=require_paid_gate)
        all_rows.extend(rows)
        if err: errors.append(err)
    if "gplay" in srcs:
        errors.append("google_play_reviews disabled: consumer mobile reviews excluded by Cycle 7 meta-critique")

    if killed_topics:
        all_rows = [
            r for r in all_rows
            if not any(
                kt in (r.get("target_product", "") + " " + r.get("verbatim_quote", "")).lower()
                for kt in killed_topics if len(kt) >= 5
            )
        ]
    if catalog_keywords:
        all_rows = [r for r in all_rows if not is_catalog_duplicate(r, catalog_keywords)]
    all_rows = cap_source_share(all_rows, max_pct=args.max_source_pct)
    all_rows = cap_platform_share(all_rows, "atlassian_marketplace_paid", max_pct=0.20)
    all_rows = cap_platform_share(all_rows, "wordpress_reviews_rss", max_pct=0.15)
    distinct_platforms = sorted({r.get("source_platform", "unknown") for r in all_rows})
    if len(distinct_platforms) < 4:
        errors.append(f"source_diversity_warning: only {len(distinct_platforms)} distinct platforms ({','.join(distinct_platforms)}); target >=4")

    if args.out_csv:
        os.makedirs(os.path.dirname(os.path.abspath(args.out_csv)), exist_ok=True)
        fields = ["source_platform", "query", "target_product", "url", "date", "installs_or_engagement", "rating", "spend_signal", "verbatim_quote"]
        with open(args.out_csv, "w", newline="", encoding="utf-8") as f:
            w = csv.DictWriter(f, fieldnames=fields, quoting=csv.QUOTE_ALL)
            w.writeheader()
            w.writerows(all_rows)

    if args.out_json:
        os.makedirs(os.path.dirname(os.path.abspath(args.out_json)), exist_ok=True)
        with open(args.out_json, "w", encoding="utf-8") as f:
            json.dump({"query": args.query, "count": len(all_rows), "errors": errors, "results": all_rows}, f, indent=2)

    print(json.dumps({"query": args.query, "count": len(all_rows), "errors": errors, "sample": all_rows[:5]}, indent=2))
    return 0


if __name__ == "__main__":
    sys.exit(main())
