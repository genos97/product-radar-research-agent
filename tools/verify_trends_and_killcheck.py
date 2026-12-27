#!/usr/bin/env python3
"""
verify_trends_and_killcheck.py
Deterministic demand-pull & early kill-check verifier:
  1. Queries Google Autocomplete for high-intent buyer prefixes ("alternative", "pricing", "too expensive", "best", "automate").
  2. Computes HN Algolia 12-month vs. prior-12-month mention velocity as a deterministic demand-trend proxy.
  3. Verifies HTTP status + extracts clean text snippets from competitor pricing/changelog URLs.
"""

import argparse
import datetime as dt
import json
import os
import re
import sys
import time
import urllib.error
import urllib.parse
import urllib.request

UA = "Mozilla/5.0 (Windows NT 10.0; Win64; x64) ProductRadar/2.0"


def http_get(url, timeout=12):
    req = urllib.request.Request(url, headers={"User-Agent": UA})
    try:
        with urllib.request.urlopen(req, timeout=timeout) as resp:
            return resp.read().decode("utf-8", errors="replace"), resp.status, None
    except urllib.error.HTTPError as e:
        return "", e.code, f"HTTP {e.code}: {e.reason}"
    except Exception as e:
        return "", 0, str(e)


STOPWORDS = {
    "a", "an", "and", "app", "as", "at", "automation", "by", "engine", "for",
    "from", "in", "into", "of", "on", "or", "platform", "saas", "service",
    "software", "solution", "system", "the", "to", "tool", "via", "with",
}


def extract_buyer_search_terms(topic, explicit_terms=None):
    """Return concise 2-3 word buyer-intent search terms for Google Autocomplete."""
    if explicit_terms:
        return [t.strip() for t in explicit_terms if t.strip()][:4]

    cleaned = re.sub(r"\([^)]*\)", " ", topic or "")
    words = re.findall(r"[A-Za-z0-9][A-Za-z0-9+.-]*", cleaned)
    terms = []
    if 1 <= len(words) <= 3:
        terms.append(" ".join(words))

    content = [w for w in words if w.lower() not in STOPWORDS]
    if len(content) >= 2:
        terms.append(" ".join(content[:3]))
        if len(content) >= 3:
            terms.append(" ".join(content[:2]))
            terms.append(" ".join(content[-2:]))
    elif content:
        terms.append(content[0])

    deduped = []
    seen = set()
    for t in terms:
        low = t.lower()
        if low not in seen:
            seen.add(low)
            deduped.append(t)
    return deduped[:3] or [topic]


def get_autocomplete(term, search_terms=None):
    terms = extract_buyer_search_terms(term, explicit_terms=search_terms)
    out = {}
    for q_term in terms:
        patterns = [
            f"{q_term} alternative",
            f"{q_term} pricing",
            f"best {q_term} tool",
            f"how to automate {q_term}",
        ]
        for p in patterns:
            url = f"https://suggestqueries.google.com/complete/search?client=firefox&q={urllib.parse.quote(p)}"
            raw, status, err = http_get(url)
            if err or not raw:
                out[p] = {"error": err or f"status {status}", "suggestions": []}
            else:
                try:
                    parsed = json.loads(raw)
                    out[p] = {"suggestions": parsed[1][:8] if len(parsed) > 1 else []}
                except Exception as e:
                    out[p] = {"error": str(e), "suggestions": []}
            time.sleep(0.2)
    return out


def get_hn_velocity(term):
    now = int(dt.datetime.utcnow().timestamp())
    y1 = now - 365 * 86400
    y2 = now - 730 * 86400

    def count_window(start_ts, end_ts):
        url = (
            "https://hn.algolia.com/api/v1/search?"
            f"query={urllib.parse.quote(term)}"
            f"&numericFilters=created_at_i>{start_ts},created_at_i<{end_ts}"
            "&hitsPerPage=1"
        )
        raw, status, err = http_get(url)
        if err or not raw:
            return None, err
        return int(json.loads(raw).get("nbHits") or 0), None

    recent, e1 = count_window(y1, now)
    prior, e2 = count_window(y2, y1)
    direction = "unknown"
    ratio = None
    if recent is not None and prior is not None:
        if prior == 0:
            direction = "emerging" if recent > 0 else "flat_zero"
        else:
            ratio = round(recent / prior, 2)
            direction = "rising" if ratio >= 1.15 else ("declining" if ratio <= 0.85 else "stable")
    return {
        "last_12m_hits": recent,
        "prior_12m_hits": prior,
        "yoy_ratio": ratio,
        "direction": direction,
        "errors": [e for e in (e1, e2) if e],
    }


DELISTED_RE = re.compile(
    r"\b(?:no longer available|delisted|has been shut down|shutting down|sunset(?:ted|ting)?|deprecated|no longer listed)\b",
    re.I,
)
FREE_ANCHOR_RE = re.compile(
    r"(?:\$\s*0(?:\.00)?\s*/\s*(?:mo|month|yr|year)|free\s+forever|free\s+plan(?:\s+available)?|free\s+to\s+install|free\s+tier|free\s+edition|100%\s+free)",
    re.I,
)
MONTHLY_PRICE_RE = re.compile(
    r"\$\s*(\d+(?:\.\d{1,2})?)\s*(?:/|\s+per\s+)(?:mo|month)\b",
    re.I,
)
YEARLY_PRICE_RE = re.compile(
    r"\$\s*(\d+(?:\.\d{1,2})?)\s*(?:/|\s+per\s+)(?:yr|year)\b",
    re.I,
)


def check_urls(urls):
    checked = []
    for u in urls:
        raw, status, err = http_get(u)
        snippet = ""
        flags = []
        min_detected_monthly_price = None
        if raw:
            no_script = re.sub(r"<(script|style)[^>]*>.*?</\1>", " ", raw, flags=re.S | re.I)
            text = re.sub(r"<[^>]+>", " ", no_script)
            clean = re.sub(r"\s+", " ", text).strip()
            snippet = clean[:600]
            if DELISTED_RE.search(clean[:4000]):
                flags.append("delisted_or_deprecated")
            if FREE_ANCHOR_RE.search(clean[:4000]):
                flags.append("free_core_anchor_detected")
            paid_prices = [float(p) for p in MONTHLY_PRICE_RE.findall(clean[:8000]) if float(p) > 0]
            yearly_prices = [float(p) for p in YEARLY_PRICE_RE.findall(clean[:8000]) if float(p) > 0]
            if paid_prices:
                min_detected_monthly_price = min(paid_prices)
                if min_detected_monthly_price < 29.0:
                    flags.append("sub_29_paid_tier_detected")
            elif yearly_prices and min(yearly_prices) < 290.0:
                min_detected_monthly_price = round(min(yearly_prices) / 12.0, 2)
                flags.append("sub_29_paid_tier_detected")
        if status in (404, 410):
            flags.append("http_not_found")
        checked.append({
            "url": u,
            "http_status": status,
            "reachable": status == 200,
            "error": err,
            "flags": flags,
            "min_detected_monthly_price": min_detected_monthly_price,
            "text_preview": snippet,
        })
    return checked


def evaluate_kill_check(
    autocomplete,
    hn_velocity,
    paid_reviews_count=0,
    min_paid_price=0.0,
    core_anchor_price=None,
    competitor_urls=None,
):
    unique_suggestions = set()
    for entry in autocomplete.values():
        for s in entry.get("suggestions", []):
            unique_suggestions.add(s.strip().lower())
    total_suggestions = len(unique_suggestions)
    has_paid_backing = paid_reviews_count >= 5 and min_paid_price >= 29.0
    reasons = []
    if total_suggestions == 0 and not has_paid_backing:
        reasons.append("0_autocomplete_without_paid_marketplace_backing")
    if hn_velocity.get("direction") == "declining" and not has_paid_backing:
        reasons.append("declining_hn_velocity_without_paid_backing")
    if core_anchor_price is not None and core_anchor_price < 29.0:
        reasons.append("sub_29_or_free_core_anchor")
    if 0 < min_paid_price < 29.0:
        reasons.append("min_paid_price_below_29")
    if competitor_urls:
        all_flags = {f for u in competitor_urls for f in u.get("flags", [])}
        if "delisted_or_deprecated" in all_flags or all(u.get("http_status") in (404, 410) for u in competitor_urls):
            reasons.append("competitor_delisted_or_unreachable")
        if core_anchor_price is None and "free_core_anchor_detected" in all_flags and min_paid_price < 49.0:
            reasons.append("free_core_anchor_detected_in_url")
        if "sub_29_paid_tier_detected" in all_flags and min_paid_price < 49.0 and (core_anchor_price is None or core_anchor_price < 29.0):
            reasons.append("sub_29_paid_tier_detected_in_url")
    return {
        "status": "AUTO_REJECT" if reasons else "PASS",
        "reasons": reasons,
        "total_autocomplete_suggestions": total_suggestions,
        "has_paid_marketplace_backing": has_paid_backing,
        "paid_reviews_count": paid_reviews_count,
        "min_paid_price": min_paid_price,
        "core_anchor_price": core_anchor_price,
    }


def main():
    parser = argparse.ArgumentParser(description="Verify demand velocity & competitor pricing/changelog URLs.")
    parser.add_argument("--topic", required=True, help="Topic or competitor name")
    parser.add_argument("--search-terms", default="", help="Optional comma-separated 2-3 word buyer-intent search terms for Autocomplete")
    parser.add_argument("--urls", default="", help="Comma-separated competitor pricing/changelog URLs to verify")
    parser.add_argument("--paid-reviews-count", type=int, default=0, help="Verified 1-2 star paid marketplace reviews count")
    parser.add_argument("--min-paid-price", type=float, default=0.0, help="Minimum monthly USD price of the paid app")
    parser.add_argument("--core-anchor-price", type=float, default=None, help="Incumbent core tier monthly USD price (e.g. 0 for $0/mo)")
    parser.add_argument("--out-json", default="", help="Optional output JSON path")
    args = parser.parse_args()

    url_list = [u.strip() for u in args.urls.split(",") if u.strip()]
    search_terms = [t.strip() for t in args.search_terms.split(",") if t.strip()]
    autocomplete = get_autocomplete(args.topic, search_terms=search_terms or None)
    hn_velocity = get_hn_velocity(args.topic)
    checked_urls = check_urls(url_list) if url_list else []
    report = {
        "topic": args.topic,
        "checked_at_utc": dt.datetime.utcnow().strftime("%Y-%m-%dT%H:%M:%SZ"),
        "autocomplete": autocomplete,
        "hn_velocity": hn_velocity,
        "kill_check": evaluate_kill_check(
            autocomplete,
            hn_velocity,
            paid_reviews_count=args.paid_reviews_count,
            min_paid_price=args.min_paid_price,
            core_anchor_price=args.core_anchor_price,
            competitor_urls=checked_urls,
        ),
        "competitor_urls": checked_urls,
    }

    if args.out_json:
        os.makedirs(os.path.dirname(os.path.abspath(args.out_json)), exist_ok=True)
        with open(args.out_json, "w", encoding="utf-8") as f:
            json.dump(report, f, indent=2)

    print(json.dumps(report, indent=2))
    return 0


if __name__ == "__main__":
    sys.exit(main())
