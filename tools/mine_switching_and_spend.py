#!/usr/bin/env python3
"""
mine_switching_and_spend.py (Product Radar v3)
Mines live switching triggers and active spend signals across unblocked public APIs:
  1. Hacker News Algolia API (stories & comments with recency filter, hard-banning Show HN self-promos)
  2. StackExchange API v2.3 (advanced search)
  3. GitHub Issues Search API (politely paced <= 8 req/min)

Enforces strict buyer-intent filters, consumer-giant bans, and --exclude-memory cross-cycle dedup.
"""

import argparse
import csv
import datetime as dt
import json
import os
import re
import sys
import time
import urllib.error
import urllib.parse
import urllib.request

UA = "Mozilla/5.0 (Windows NT 10.0; Win64; x64) ProductRadar/3.0"

DEFAULT_PHRASES = [
    "switched from",
    "price increase",
    "too expensive",
    "alternative to",
    "still doing this in Excel",
    "we pay someone",
    "would pay for",
    "csv export broken",
    "quickbooks sync",
]

SELF_PROMO_MARKERS = (
    "show hn", "hey hn, i built", "hello hn, i'm", "i built ", "i launched ",
    "i'm building ", "we built ", "we launched ", "check out my", "my new app",
)

PROMO_NOISE_RE = re.compile(
    r"\b(webinar|hosting a|join us|register now|sign up free|live demo|book a demo|podcast|episode \d+|sponsored"
    r"|this blog breaks down|find the best|value prop is|no complaints|tried it and it['’]s great)\b",
    re.IGNORECASE,
)

OSS_DROPIN_RE = re.compile(
    r"\b(glitchtip|opentofu|trivy|growthbook|unleash|flagsmith|infisical|grafana oncall)\b",
    re.IGNORECASE,
)

HORIZONTAL_SUITE_RE = re.compile(
    r"\b(quickbooks|xero|hubspot|salesforce|netsuite)\b",
    re.IGNORECASE,
)

GENERIC_SUITE_COMPLAINT_RE = re.compile(
    r"\b(alternative to|replace|replacing|switch(?:ed|ing)?\s+(?:away\s+)?from|crm|general ledger|accounting software)\b",
    re.IGNORECASE,
)

SCOPED_WEDGE_RE = re.compile(
    r"\b(migrat\w*|export\w*|import\w*|sync\w*|reconcil\w*|consolidat\w*|multi-entity|compliance|e-invoic\w*|vat|tax|audit|webhook|api)\b",
    re.IGNORECASE,
)

INTENT_MARKERS = (
    "$", "pricing", "price", "price hike", "renewal", "per-seat", "per seat",
    "switched from", "paying", "cancel", "expensive", "replaced", "alternative to",
    "would pay", "we pay", "cost",
)


def now_utc():
    return dt.datetime.now(dt.timezone.utc)


def http_json(url, headers=None, timeout=15):
    hdrs = {"User-Agent": UA}
    if headers:
        hdrs.update(headers)
    req = urllib.request.Request(url, headers=hdrs)
    try:
        with urllib.request.urlopen(req, timeout=timeout) as resp:
            return json.loads(resp.read().decode("utf-8", errors="replace")), resp.status, None
    except urllib.error.HTTPError as e:
        return None, e.code, f"HTTP {e.code}: {e.reason}"
    except Exception as e:
        return None, 0, str(e)


def clean_text(text):
    if not text:
        return ""
    text = re.sub(r"<[^>]+>", " ", text)
    text = (text.replace("&#x27;", "'").replace("&quot;", '"')
                .replace("&amp;", "&").replace("&lt;", "<").replace("&gt;", ">"))
    return re.sub(r"\s+", " ", text).strip()


def load_memory_urls(mem_path):
    if not mem_path or not os.path.exists(mem_path):
        return set()
    try:
        with open(mem_path, "r", encoding="utf-8") as f:
            return set(json.load(f).get("mined_urls", []))
    except Exception:
        return set()


def is_clean_buyer_signal(text, title=""):
    combined = title + " " + text
    low = combined.lower()
    if any(m in low for m in SELF_PROMO_MARKERS):
        return False
    if PROMO_NOISE_RE.search(combined):
        return False
    if OSS_DROPIN_RE.search(combined):
        return False
    if (
        HORIZONTAL_SUITE_RE.search(combined)
        and GENERIC_SUITE_COMPLAINT_RE.search(combined)
        and not SCOPED_WEDGE_RE.search(combined)
    ):
        return False
    if len(text) < 60:
        return False
    return any(m in low for m in INTENT_MARKERS)


def mine_hn(query, days_back=365, hits_per_page=25):
    cutoff = int((now_utc() - dt.timedelta(days=days_back)).timestamp())
    url = (
        "https://hn.algolia.com/api/v1/search_by_date?"
        f"query={urllib.parse.quote(query)}"
        f"&tags=(story,comment)"
        f"&numericFilters=created_at_i>{cutoff}"
        f"&hitsPerPage={hits_per_page}"
    )
    data, status, err = http_json(url)
    results = []
    if err or not data:
        return results, f"HN Algolia error ({status}): {err}"
    for h in data.get("hits", []):
        oid = h.get("objectID")
        if not oid:
            continue
        is_comment = "comment" in (h.get("_tags") or [])
        title = clean_text(h.get("title") or "")
        text = clean_text(h.get("comment_text") if is_comment else (h.get("story_text") or title))
        if not is_clean_buyer_signal(text, title):
            continue
        eng = int(h.get("points") or h.get("num_comments") or 0)
        if not is_comment and eng < 3:
            continue
        results.append({
            "source": "hacker_news",
            "query": query,
            "date": (h.get("created_at") or "")[:10],
            "engagement": eng,
            "scope": "comment" if is_comment else "story",
            "url": f"https://news.ycombinator.com/item?id={oid}",
            "snippet": text[:300],
        })
    return results, None


def mine_stackexchange(query, site="stackoverflow", pagesize=15):
    url = (
        "https://api.stackexchange.com/2.3/search/advanced?"
        f"order=desc&sort=votes&q={urllib.parse.quote(query)}"
        f"&site={urllib.parse.quote(site)}&pagesize={pagesize}"
    )
    data, status, err = http_json(url)
    results = []
    if err or not data:
        return results, f"StackExchange error ({status}): {err}"
    for item in data.get("items", []):
        created = dt.datetime.fromtimestamp(item.get("creation_date", 0), dt.timezone.utc).strftime("%Y-%m-%d")
        results.append({
            "source": f"stackexchange_{site}",
            "query": query,
            "date": created,
            "engagement": int(item.get("score") or 0),
            "scope": "question",
            "url": item.get("link", ""),
            "snippet": clean_text(item.get("title", ""))[:300],
        })
    return results, None


def mine_github_issues(query, per_page=10):
    url = (
        "https://api.github.com/search/issues?"
        f"q={urllib.parse.quote(query + ' is:issue')}&sort=reactions-+1&order=desc&per_page={per_page}"
    )
    data, status, err = http_json(url, headers={"Accept": "application/vnd.github+json"})
    results = []
    if err or not data:
        return results, f"GitHub Issues error ({status}): {err}"
    for item in data.get("items", []):
        reactions = int((item.get("reactions") or {}).get("total_count") or 0)
        comments = int(item.get("comments") or 0)
        eng = reactions + comments
        if eng < 2:
            continue
        title = clean_text(item.get("title", ""))
        body = clean_text(item.get("body") or "")
        if not is_clean_buyer_signal(f"{title} {body}", title):
            continue
        results.append({
            "source": "github_issues",
            "query": query,
            "date": (item.get("created_at") or "")[:10],
            "engagement": eng,
            "scope": "issue",
            "url": item.get("html_url", ""),
            "snippet": f"{title} - {body}"[:300],
        })
    return results, None


def extract_entity_key(snippet, fallback=""):
    """Extract a normalized entity/company key from a snippet for diversity capping."""
    multi_word = re.findall(r"\b([A-Z][a-z]+(?:\s+[A-Z][a-z]+)+)\b", snippet or "")
    if multi_word:
        return multi_word[0].lower()
    domains = re.findall(r"\b([a-z0-9-]+\.(?:com|io|co|net|org|app))\b", (snippet or "").lower())
    if domains:
        return domains[0]
    return (fallback or "unknown").lower()


def main():
    parser = argparse.ArgumentParser(description="Mine switching & spend signals from HN, StackExchange, and GitHub.")
    parser.add_argument("--topic", required=True, help="Product/workflow topic")
    parser.add_argument("--phrases", default="", help="Comma-separated custom phrases (optional)")
    parser.add_argument("--sources", default="hn,stackexchange", help="Comma-separated: hn,stackexchange,github")
    parser.add_argument("--days-back", type=int, default=365, help="Lookback days for HN (default 365)")
    parser.add_argument("--max-rows-per-query", type=int, default=4, help="Max rows per query per source (default 4)")
    parser.add_argument("--max-rows-per-entity", type=int, default=3, help="Max rows per entity across results (default 3)")
    parser.add_argument("--exclude-memory", default="", help="Path to tested_topics_memory.json")
    parser.add_argument("--out-csv", default="", help="Optional CSV output path")
    parser.add_argument("--out-json", default="", help="Optional JSON output path")
    args = parser.parse_args()

    phrases = [p.strip() for p in args.phrases.split(",") if p.strip()] if args.phrases else DEFAULT_PHRASES
    srcs = [s.strip().lower() for s in args.sources.split(",") if s.strip()]

    all_rows, seen_urls, errors = [], load_memory_urls(args.exclude_memory), []

    for phrase in phrases:
        q = f"{args.topic} {phrase}".strip()
        if "hn" in srcs:
            rows, err = mine_hn(q, days_back=args.days_back, hits_per_page=15)
            added_for_query = 0
            for r in rows:
                if added_for_query >= args.max_rows_per_query:
                    break
                if r["url"] not in seen_urls:
                    seen_urls.add(r["url"])
                    all_rows.append(r)
                    added_for_query += 1
            if err:
                errors.append(err)
            time.sleep(0.25)

    if "stackexchange" in srcs:
        rows, err = mine_stackexchange(args.topic, site="stackoverflow", pagesize=15)
        added_for_query = 0
        for r in rows:
            if added_for_query >= args.max_rows_per_query:
                break
            if r["url"] not in seen_urls:
                seen_urls.add(r["url"])
                all_rows.append(r)
                added_for_query += 1
        if err:
            errors.append(err)

    if "github" in srcs:
        rows, err = mine_github_issues(f"{args.topic} alternative OR expensive", per_page=10)
        added_for_query = 0
        for r in rows:
            if added_for_query >= args.max_rows_per_query:
                break
            if r["url"] not in seen_urls:
                seen_urls.add(r["url"])
                all_rows.append(r)
                added_for_query += 1
        if err:
            errors.append(err)

    all_rows.sort(key=lambda x: (x["engagement"], x["date"]), reverse=True)

    entity_counts = {}
    deduped_rows = []
    for r in all_rows:
        ent = extract_entity_key(r.get("snippet", ""), fallback=r.get("query", ""))
        if entity_counts.get(ent, 0) < args.max_rows_per_entity:
            entity_counts[ent] = entity_counts.get(ent, 0) + 1
            deduped_rows.append(r)
    all_rows = deduped_rows

    if args.out_csv:
        os.makedirs(os.path.dirname(os.path.abspath(args.out_csv)), exist_ok=True)
        fields = ["source", "query", "date", "engagement", "scope", "url", "snippet"]
        with open(args.out_csv, "w", newline="", encoding="utf-8") as f:
            w = csv.DictWriter(f, fieldnames=fields, quoting=csv.QUOTE_ALL)
            w.writeheader()
            w.writerows(all_rows)

    if args.out_json:
        os.makedirs(os.path.dirname(os.path.abspath(args.out_json)), exist_ok=True)
        with open(args.out_json, "w", encoding="utf-8") as f:
            json.dump({"topic": args.topic, "count": len(all_rows), "errors": errors, "results": all_rows}, f, indent=2)

    print(json.dumps({"topic": args.topic, "count": len(all_rows), "errors": errors, "sample": all_rows[:5]}, indent=2))
    return 0


if __name__ == "__main__":
    sys.exit(main())
