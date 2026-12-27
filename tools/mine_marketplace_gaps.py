#!/usr/bin/env python3
"""
mine_marketplace_gaps.py
Mines proven-demand, decaying or low-rated software across public marketplace APIs:
  1. WordPress Plugin Directory API (active_installs >= min_installs AND (rating <= max_rating OR stale > 365d))
  2. VS Code Marketplace API (installs >= min_installs AND (rating <= max_rating OR stale > 365d))
  3. Apple App Store Search + RSS Customer Reviews (1-3 star verbatim complaints)
  4. GitHub Repositories / High-Issue Tool Pain (paced politely <= 8 req/min)

For Chrome Web Store & Shopify App Store (JS-rendered), use `obscura` MCP (`browser_navigate` + `browser_extract`)
and merge findings into the same CSV/JSON schema.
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

UA = "Mozilla/5.0 (Windows NT 10.0; Win64; x64) ProductRadar/2.0"


def http_json(url, method="GET", body=None, headers=None, timeout=15):
    hdrs = {"User-Agent": UA}
    if headers:
        hdrs.update(headers)
    data = body.encode("utf-8") if isinstance(body, str) else body
    req = urllib.request.Request(url, data=data, headers=hdrs, method=method)
    try:
        with urllib.request.urlopen(req, timeout=timeout) as resp:
            return json.loads(resp.read().decode("utf-8", errors="replace")), resp.status, None
    except urllib.error.HTTPError as e:
        return None, e.code, f"HTTP {e.code}: {e.reason}"
    except Exception as e:
        return None, 0, str(e)


def strip_html(text):
    if not text:
        return ""
    text = re.sub(r"<[^>]+>", " ", text)
    return re.sub(r"\s+", " ", text).strip()


def days_since(date_str):
    if not date_str:
        return None
    for fmt in ("%Y-%m-%d", "%Y-%m-%dT%H:%M:%SZ", "%Y-%m-%d %H:%M:%S"):
        try:
            clean = date_str[:19] if "T" in date_str or " " in date_str else date_str[:10]
            if date_str.endswith("Z"):
                clean = date_str[:19] + "Z"
            d = dt.datetime.strptime(clean, fmt)
            return (dt.datetime.utcnow() - d).days
        except ValueError:
            continue
    try:
        d = dt.datetime.fromisoformat(date_str.replace("Z", "+00:00")).replace(tzinfo=None)
        return (dt.datetime.utcnow() - d).days
    except Exception:
        return None


def mine_wordpress(query, min_installs=10000, max_rating=3.8, stale_days=365, limit=25):
    url = (
        "https://api.wordpress.org/plugins/info/1.2/?action=query_plugins"
        f"&request[search]={urllib.parse.quote(query)}&request[per_page]=50"
    )
    data, status, err = http_json(url)
    results = []
    if err or not data:
        return results, f"WordPress API error ({status}): {err}"
    for p in data.get("plugins", []):
        installs = int(p.get("active_installs") or 0)
        rating_pct = float(p.get("rating") or 0)  # 0..100
        stars = round(rating_pct / 20.0, 2)
        num_ratings = int(p.get("num_ratings") or 0)
        last_upd = (p.get("last_updated") or "")[:10]
        age_days = days_since(last_upd)
        is_stale = age_days is not None and age_days >= stale_days
        if installs >= min_installs and (stars <= max_rating or is_stale):
            slug = p.get("slug", "")
            results.append({
                "source": "wordpress_plugins",
                "query": query,
                "name": strip_html(p.get("name", "")),
                "url": f"https://wordpress.org/plugins/{slug}/",
                "installs_or_users": installs,
                "rating": stars,
                "review_count": num_ratings,
                "last_updated": last_upd,
                "days_stale": age_days,
                "signal_type": "low_rating_high_install" if stars <= max_rating else "abandoned_high_install",
                "snippet": strip_html(p.get("short_description", ""))[:280],
            })
        if len(results) >= limit:
            break
    return results, None


def mine_vscode(query, min_installs=10000, max_rating=3.8, stale_days=365, limit=25):
    url = "https://marketplace.visualstudio.com/_apis/public/gallery/extensionquery"
    payload = json.dumps({
        "filters": [{
            "criteria": [
                {"filterType": 8, "value": "Microsoft.VisualStudio.Code"},
                {"filterType": 10, "value": query},
            ],
            "pageNumber": 1,
            "pageSize": 50,
            "sortBy": 4,  # InstallCount
            "sortOrder": 2,
        }],
        "flags": 914,
    })
    headers = {
        "Content-Type": "application/json",
        "Accept": "application/json;api-version=3.0-preview.1",
    }
    data, status, err = http_json(url, method="POST", body=payload, headers=headers)
    results = []
    if err or not data:
        return results, f"VS Code API error ({status}): {err}"
    exts = (data.get("results") or [{}])[0].get("extensions", [])
    for ext in exts:
        stats = {s["statisticName"]: s["value"] for s in ext.get("statistics", [])}
        installs = int(stats.get("install", 0))
        stars = round(float(stats.get("averagerating", 0)), 2)
        rating_count = int(stats.get("ratingcount", 0))
        last_upd = (ext.get("lastUpdated") or "")[:10]
        age_days = days_since(last_upd)
        is_stale = age_days is not None and age_days >= stale_days
        if installs >= min_installs and rating_count >= 5 and (stars <= max_rating or is_stale):
            pub = ext.get("publisher", {}).get("publisherName", "")
            name = ext.get("extensionName", "")
            results.append({
                "source": "vscode_marketplace",
                "query": query,
                "name": ext.get("displayName", name),
                "url": f"https://marketplace.visualstudio.com/items?itemName={pub}.{name}",
                "installs_or_users": installs,
                "rating": stars,
                "review_count": rating_count,
                "last_updated": last_upd,
                "days_stale": age_days,
                "signal_type": "low_rating_high_install" if stars <= max_rating else "abandoned_high_install",
                "snippet": strip_html(ext.get("shortDescription", ""))[:280],
            })
        if len(results) >= limit:
            break
    return results, None


def mine_app_store(query, country="us", max_rating=3, apps_limit=5, reviews_per_app=10):
    search_url = (
        f"https://itunes.apple.com/search?term={urllib.parse.quote(query)}"
        f"&country={country}&entity=software&limit={apps_limit}"
    )
    data, status, err = http_json(search_url)
    results = []
    if err or not data:
        return results, f"iTunes Search error ({status}): {err}"
    for app in data.get("results", []):
        track_id = app.get("trackId")
        track_name = app.get("trackName", "")
        avg_rating = round(float(app.get("averageUserRating") or 0), 2)
        rating_cnt = int(app.get("userRatingCount") or 0)
        if not track_id or rating_cnt < 20:
            continue
        rss_url = f"https://itunes.apple.com/{country}/rss/customerreviews/id={track_id}/sortby=mostrecent/json"
        rss, r_status, r_err = http_json(rss_url)
        if r_err or not rss:
            continue
        entries = rss.get("feed", {}).get("entry", [])
        if isinstance(entries, dict):
            entries = [entries]
        pulled = 0
        for e in entries:
            if "im:rating" not in e:
                continue
            stars = int(e["im:rating"]["label"])
            if stars <= max_rating:
                title = e.get("title", {}).get("label", "")
                body = e.get("content", {}).get("label", "")
                updated = (e.get("updated", {}).get("label", ""))[:10]
                link = (e.get("link", {}).get("attributes", {}).get("href")
                        or app.get("trackViewUrl", f"https://apps.apple.com/{country}/app/id{track_id}"))
                results.append({
                    "source": f"app_store_{country}",
                    "query": query,
                    "name": f"{track_name} (avg {avg_rating}★)",
                    "url": link,
                    "installs_or_users": rating_cnt,
                    "rating": stars,
                    "review_count": rating_cnt,
                    "last_updated": updated,
                    "days_stale": days_since(updated),
                    "signal_type": f"app_store_{stars}star_review",
                    "snippet": f"{title}: {strip_html(body)}"[:280],
                })
                pulled += 1
                if pulled >= reviews_per_app:
                    break
        time.sleep(0.3)
    return results, None


def mine_github_pain(query, limit=10):
    url = (
        "https://api.github.com/search/repositories?q="
        + urllib.parse.quote(f"{query} in:name,description stars:>500")
        + f"&sort=stars&order=desc&per_page={min(limit, 20)}"
    )
    data, status, err = http_json(url, headers={"Accept": "application/vnd.github+json"})
    results = []
    if err or not data:
        return results, f"GitHub API error ({status}): {err}"
    for r in data.get("items", []):
        stars = int(r.get("stargazers_count") or 0)
        issues = int(r.get("open_issues_count") or 0)
        pushed = (r.get("pushed_at") or "")[:10]
        age = days_since(pushed)
        if issues >= 50 or (age is not None and age >= 365):
            results.append({
                "source": "github_repos",
                "query": query,
                "name": r.get("full_name", ""),
                "url": r.get("html_url", ""),
                "installs_or_users": stars,
                "rating": issues,
                "review_count": issues,
                "last_updated": pushed,
                "days_stale": age,
                "signal_type": "abandoned_popular_oss" if (age and age >= 365) else "high_issue_oss",
                "snippet": strip_html(r.get("description") or "")[:280],
            })
    return results, None


def main():
    parser = argparse.ArgumentParser(
        description="Mine decaying/low-rated high-install tools across WordPress, VS Code, App Store, and GitHub."
    )
    parser.add_argument("--query", required=True, help="Keyword to search (e.g. 'invoice', 'seo', 'pdf', 'analytics')")
    parser.add_argument("--sources", default="wordpress,vscode,appstore", help="Comma-separated: wordpress,vscode,appstore,github")
    parser.add_argument("--min-installs", type=int, default=10000, help="Minimum active installs/ratings (default 10000)")
    parser.add_argument("--max-rating", type=float, default=3.8, help="Max star rating for gap signal (default 3.8)")
    parser.add_argument("--stale-days", type=int, default=365, help="Days since update to flag stale (default 365)")
    parser.add_argument("--country", default="us", help="App Store country code (default us)")
    parser.add_argument("--out-csv", default="", help="Optional CSV output path")
    parser.add_argument("--out-json", default="", help="Optional JSON output path")
    args = parser.parse_args()

    srcs = [s.strip().lower() for s in args.sources.split(",") if s.strip()]
    all_rows, errors = [], []

    if "wordpress" in srcs:
        rows, err = mine_wordpress(args.query, args.min_installs, args.max_rating, args.stale_days)
        all_rows.extend(rows)
        if err:
            errors.append(err)
    if "vscode" in srcs:
        rows, err = mine_vscode(args.query, args.min_installs, args.max_rating, args.stale_days)
        all_rows.extend(rows)
        if err:
            errors.append(err)
    if "appstore" in srcs:
        rows, err = mine_app_store(args.query, args.country)
        all_rows.extend(rows)
        if err:
            errors.append(err)
    if "github" in srcs:
        rows, err = mine_github_pain(args.query)
        all_rows.extend(rows)
        if err:
            errors.append(err)

    if args.out_csv:
        os.makedirs(os.path.dirname(os.path.abspath(args.out_csv)), exist_ok=True)
        fields = ["source", "query", "name", "url", "installs_or_users", "rating", "review_count", "last_updated", "days_stale", "signal_type", "snippet"]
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
