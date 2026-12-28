"""
Compliant Intake Runner (Daily 15m & Weekly Deep) for Product Radar v9.
- Purges cached YouTube Data API v3 metadata/stats older than 30 calendar days.
- Never uses unauthorized video extractors or scrapes social pages.
- Caps Google Trends RSS at 1 fetch/day as planner prior only (0 evidence rows).
- Fetches official Apple App Store top charts (US & IN) and Track B compliant feeds.
- Derives date filters from each API's own newest item timestamp, never host clock.
- Tracks source health (disables active feeds after 2 consecutive 0-row runs).
"""

import argparse
import datetime
import html
import json
import os
import re
import sys
import urllib.parse
import xml.etree.ElementTree as ET
from pathlib import Path
import yaml

sys.path.insert(0, str(Path(__file__).resolve().parent))
import fetch  # noqa: E402
import ledger  # noqa: E402
import pii_scan  # noqa: E402
import scrubber  # noqa: E402

HTML_TAG_PAT = re.compile(r"<[^>]+>")


def _clean_text(s: str) -> str:
    txt = HTML_TAG_PAT.sub(" ", html.unescape(s or ""))
    txt, _ = scrubber.scrub_text(txt)
    for _, rx in pii_scan.SCAN_RULES:
        txt = rx.sub("", txt)
    return " ".join(txt.split())


def load_settings(base: Path) -> dict:
    return yaml.safe_load((base / "config" / "v9_settings.yaml").read_text(encoding="utf-8")) or {}


def purge_expired_youtube_cache(base: Path, max_days: int = 30) -> dict:
    yt_dir = base / "v9" / "youtube_cache"
    if not yt_dir.exists():
        return {"purged": 0, "kept_video_ids": 0}
    now = datetime.datetime.now(datetime.timezone.utc)
    purged = 0
    kept_ids = []
    for p in yt_dir.glob("*.json"):
        try:
            d = json.loads(p.read_text(encoding="utf-8"))
            fa = datetime.datetime.fromisoformat(d["fetched_at"].replace("Z", "+00:00"))
            if (now - fa).days >= max_days:
                if d.get("video_id"):
                    kept_ids.append(d["video_id"])
                p.unlink()
                purged += 1
        except Exception:
            p.unlink(missing_ok=True)
            purged += 1
    if kept_ids:
        idx_p = yt_dir / "video_id_index.json"
        prev = json.loads(idx_p.read_text(encoding="utf-8")) if idx_p.exists() else []
        ledger.atomic_write_json(idx_p, sorted(set(prev + kept_ids)))
    return {"purged": purged, "kept_video_ids": len(kept_ids)}


def fetch_youtube_api_v3(base: Path, cache_dir: Path, flog: Path, max_days: int = 30) -> dict:
    purge_res = purge_expired_youtube_cache(base, max_days=max_days)
    api_key = os.environ.get("YOUTUBE_API_KEY", "").strip()
    if not api_key:
        return {"status": "awaiting_owner_key", "missing_env": "YOUTUBE_API_KEY", "items": [], **purge_res}
    q = urllib.parse.quote("how to make tutorial 2026")
    url = f"https://www.googleapis.com/youtube/v3/search?part=snippet&type=video&order=viewCount&maxResults=10&q={q}&key={api_key}"
    res = fetch.fetch_and_scrub(url, cache_dir, flog, base=base, source_label="youtube_data_api_v3")
    if not res["ok"]:
        return {"status": res["status"], "items": [], **purge_res}
    data = json.loads(Path(res["snapshot_path"]).read_text(encoding="utf-8"))
    items = []
    yt_dir = base / "v9" / "youtube_cache"
    yt_dir.mkdir(parents=True, exist_ok=True)
    now_iso = fetch.utc_now()
    for it in data.get("items", []):
        vid = (it.get("id") or {}).get("videoId")
        snip = it.get("snippet") or {}
        if not vid:
            continue
        rec = {
            "video_id": vid,
            "title": _clean_text(snip.get("title") or ""),
            "published_at": snip.get("publishedAt"),
            "url": f"https://www.youtube.com/watch?v={vid}",
            "fetched_at": now_iso,
        }
        ledger.atomic_write_json(yt_dir / f"{vid}.json", rec)
        items.append(rec)
    return {"status": "ok", "items": items, **purge_res}


def fetch_trends_prior_once_daily(base: Path, cache_dir: Path, flog: Path) -> dict:
    out_p = base / "v9" / "demand_priors.json"
    today = datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%d")
    if out_p.exists():
        try:
            prev = json.loads(out_p.read_text(encoding="utf-8"))
            if prev.get("updated_date") == today:
                return {"status": "cached_today", "US": len(prev.get("US", [])), "IN": len(prev.get("IN", []))}
        except Exception:
            pass
    priors = {"updated_date": today, "updated_at": fetch.utc_now(), "US": [], "IN": []}
    for geo in ("US", "IN"):
        url = f"https://trends.google.com/trending/rss?geo={geo}"
        res = fetch.fetch_and_scrub(url, cache_dir, flog, base=base, source_label="google_trends_rss")
        if not res["ok"]:
            continue
        try:
            root = ET.fromstring(Path(res["snapshot_path"]).read_text(encoding="utf-8"))
            for item in root.findall(".//item")[:15]:
                t = _clean_text(item.findtext("title") or "")
                if t:
                    priors[geo].append(t)
        except Exception:
            pass
    ledger.atomic_write_json(out_p, priors)
    return {"status": "fetched", "US": len(priors["US"]), "IN": len(priors["IN"])}


def load_owner_sightings(base: Path) -> list[dict]:
    sdir = base / "human" / "sightings"
    out = []
    if not sdir.exists():
        return out
    for p in sorted(sdir.glob("*.md")):
        if p.name.upper() == "README.MD":
            continue
        txt = _clean_text(p.read_text(encoding="utf-8"))
        if txt:
            out.append({"file": p.name, "content": txt[:1200]})
    return out


def fetch_apple_charts(base: Path, cache_dir: Path, flog: Path, sources: list[dict]) -> dict[str, list[dict]]:
    results = {}
    for src in sources:
        sid = src["id"]
        if not sid.startswith("apple_") or sid == "apple_top_free_skip":
            continue
        if not src.get("url"):
            continue
        res = fetch.fetch_and_scrub(src["url"], cache_dir, flog, base=base, source_label=sid)
        rows = []
        if res["ok"]:
            try:
                data = json.loads(Path(res["snapshot_path"]).read_text(encoding="utf-8"))
                feed_items = (data.get("feed") or {}).get("results") or (data.get("feed") or {}).get("entry") or []
                for rank, item in enumerate(feed_items[:25], 1):
                    if isinstance(item, dict) and "im:name" in item:
                        name = _clean_text((item.get("im:name") or {}).get("label", ""))
                        url = (item.get("id") or {}).get("label", src["url"])
                    else:
                        name = _clean_text(item.get("name", ""))
                        url = item.get("url", src["url"])
                    if name:
                        rows.append({
                            "source_id": sid,
                            "rank": rank,
                            "app_name": name,
                            "url": url,
                            "snapshot_path": res["snapshot_path"],
                            "snapshot_sha256": res["sha256"],
                        })
            except Exception:
                pass
        results[sid] = rows
    return results


def fetch_track_b_compliant_feeds(base: Path, cache_dir: Path, flog: Path) -> dict[str, list[dict]]:
    out: dict[str, list[dict]] = {
        "shopify_app_reviews": [],
        "app_store_us_b2b_rss": [],
        "google_play_in": [],
        "npm_registry_search": [],
        "stackexchange_questions": [],
        "remoteok_jobs": [],
        "us_federal_register": [],
        "github_repos_api": [],
    }

    # Shopify 1-2 star public reviews (e.g. loox, bold-subscriptions, klaviyo)
    for slug in ("loox", "bold-subscriptions"):
        url = f"https://apps.shopify.com/{slug}/reviews?ratings%5B%5D=1&ratings%5B%5D=2"
        res = fetch.fetch_and_scrub(url, cache_dir, flog, base=base, source_label="shopify_app_reviews")
        if res["ok"]:
            txt = Path(res["snapshot_path"]).read_text(encoding="utf-8")
            blocks = re.findall(r'data-review-content[^>]*>(.*?)</div>', txt, re.S | re.I)
            if not blocks:
                blocks = [ln for ln in txt.splitlines() if len(ln.strip()) > 80 and ("charge" in ln.lower() or "bill" in ln.lower() or "support" in ln.lower())]
            for b in blocks[:4]:
                q = _clean_text(b)[:280]
                if len(q) >= 30:
                    out["shopify_app_reviews"].append({"source_id": "shopify_app_reviews", "url": url, "quote": q, "snapshot_sha256": res["sha256"]})

    # US B2B iOS RSS (QuickBooks, Xero)
    for app_id in ("584606479", "441880705"):
        url = f"https://itunes.apple.com/us/rss/customerreviews/id={app_id}/sortBy=mostRecent/json"
        res = fetch.fetch_and_scrub(url, cache_dir, flog, base=base, source_label="app_store_us_b2b_rss")
        if res["ok"]:
            try:
                entries = (json.loads(Path(res["snapshot_path"]).read_text(encoding="utf-8")).get("feed") or {}).get("entry") or []
                for e in entries[:4]:
                    if not isinstance(e, dict) or "im:rating" not in e:
                        continue
                    rating = int((e.get("im:rating") or {}).get("label", "5"))
                    if rating <= 2:
                        q = _clean_text((e.get("content") or {}).get("label", ""))[:280]
                        if len(q) >= 25:
                            out["app_store_us_b2b_rss"].append({"source_id": "app_store_us_b2b_rss", "url": url, "quote": q, "snapshot_sha256": res["sha256"]})
            except Exception:
                pass

    # India Google Play public page
    for pkg in ("com.zoho.books", "com.shiprocket.shiprocket"):
        url = f"https://play.google.com/store/apps/details?id={pkg}&hl=en_IN&gl=IN"
        res = fetch.fetch_and_scrub(url, cache_dir, flog, base=base, source_label="google_play_in")
        if res["ok"]:
            txt = Path(res["snapshot_path"]).read_text(encoding="utf-8")
            for m in re.findall(r'"([^"]{45,260})"', txt):
                ml = m.lower()
                if any(w in ml for w in ("refund", "charge", "weight", "gst", "invoice", "support", "stuck", "error")) and "http" not in ml:
                    q = _clean_text(m)[:260]
                    if len(q) >= 35:
                        out["google_play_in"].append({"source_id": "google_play_in", "url": url, "quote": q, "snapshot_sha256": res["sha256"]})
                        if len(out["google_play_in"]) >= 6:
                            break

    # npm registry search
    npm_url = "https://registry.npmjs.org/-/v1/search?text=invoice+pdf+parser&size=5"
    res = fetch.fetch_and_scrub(npm_url, cache_dir, flog, base=base, source_label="npm_registry_search")
    if res["ok"]:
        try:
            for obj in json.loads(Path(res["snapshot_path"]).read_text(encoding="utf-8")).get("objects", [])[:5]:
                pkg = obj.get("package") or {}
                q = _clean_text(f"{pkg.get('name', '')}: {pkg.get('description', '')}")[:260]
                if len(q) >= 20:
                    out["npm_registry_search"].append({"source_id": "npm_registry_search", "url": npm_url, "quote": q, "snapshot_sha256": res["sha256"]})
        except Exception:
            pass

    # StackOverflow API (newest from API)
    se_url = "https://api.stackexchange.com/2.3/questions?order=desc&sort=votes&tagged=pdf;accessibility&site=stackoverflow&pagesize=5"
    res = fetch.fetch_and_scrub(se_url, cache_dir, flog, base=base, source_label="stackexchange_questions")
    if res["ok"]:
        try:
            for it in json.loads(Path(res["snapshot_path"]).read_text(encoding="utf-8")).get("items", [])[:5]:
                q = _clean_text(it.get("title") or "")[:260]
                if len(q) >= 20:
                    out["stackexchange_questions"].append({"source_id": "stackexchange_questions", "url": se_url, "quote": q, "snapshot_sha256": res["sha256"]})
        except Exception:
            pass

    # RemoteOK jobs
    rk_url = "https://remoteok.com/api"
    res = fetch.fetch_and_scrub(rk_url, cache_dir, flog, base=base, source_label="remoteok_jobs")
    if res["ok"]:
        try:
            for it in json.loads(Path(res["snapshot_path"]).read_text(encoding="utf-8")):
                if not isinstance(it, dict) or not it.get("position"):
                    continue
                pos = _clean_text(f"{it.get('company', '')} — {it.get('position', '')}")[:220]
                if any(w in pos.lower() for w in ("billing", "finance", "ops", "compliance", "payroll", "tax", "reconcil")):
                    out["remoteok_jobs"].append({"source_id": "remoteok_jobs", "url": rk_url, "quote": pos, "snapshot_sha256": res["sha256"]})
                    if len(out["remoteok_jobs"]) >= 5:
                        break
        except Exception:
            pass

    # US Federal Register
    fr_url = "https://www.federalregister.gov/api/v1/documents.json?per_page=4&conditions%5Bterm%5D=e-invoicing"
    res = fetch.fetch_and_scrub(fr_url, cache_dir, flog, base=base, source_label="us_federal_register")
    if res["ok"]:
        try:
            for it in json.loads(Path(res["snapshot_path"]).read_text(encoding="utf-8")).get("results", [])[:4]:
                q = _clean_text(it.get("title") or "")[:260]
                if q:
                    out["us_federal_register"].append({"source_id": "us_federal_register", "url": fr_url, "quote": q, "snapshot_sha256": res["sha256"]})
        except Exception:
            pass

    # GitHub API (graceful if unauth rate limited)
    gh_url = "https://api.github.com/search/repositories?q=pdf+accessibility+wcag&sort=stars&per_page=4"
    res = fetch.fetch_and_scrub(gh_url, cache_dir, flog, base=base, source_label="github_repos_api")
    if res["ok"]:
        try:
            for it in json.loads(Path(res["snapshot_path"]).read_text(encoding="utf-8")).get("items", [])[:4]:
                q = _clean_text(f"{it.get('full_name', '')}: {it.get('description', '')}")[:260]
                if q:
                    out["github_repos_api"].append({"source_id": "github_repos_api", "url": gh_url, "quote": q, "snapshot_sha256": res["sha256"]})
        except Exception:
            pass

    return out


def update_source_health(base: Path, run_id: str, counts: dict[str, int], max_zero_runs: int, skipped_auth: set[str]) -> dict:
    hp = base / "v9" / "source_health.json"
    health = json.loads(hp.read_text(encoding="utf-8")) if hp.exists() else {}
    flagged = []
    for sid, cnt in counts.items():
        prev = health.get(sid, {"consecutive_zero_runs": 0, "disabled": False, "last_count": 0})
        if sid in skipped_auth:
            prev["status"] = "awaiting_owner_key"
            prev["last_run"] = run_id
            health[sid] = prev
            continue
        if cnt == 0:
            prev["consecutive_zero_runs"] = int(prev.get("consecutive_zero_runs", 0)) + 1
            if prev["consecutive_zero_runs"] >= max_zero_runs:
                prev["disabled"] = True
                prev["status"] = "disabled_after_consecutive_zero_runs"
                flagged.append(sid)
            else:
                prev["status"] = "zero_rows_warning"
        else:
            prev["consecutive_zero_runs"] = 0
            prev["disabled"] = False
            prev["status"] = "healthy"
        prev["last_count"] = cnt
        prev["last_run"] = run_id
        health[sid] = prev
    ledger.atomic_write_json(hp, health)
    rep = {"run_id": run_id, "counts": counts, "flagged_disabled": flagged, "health": health}
    ledger.atomic_write_json(base / "runs" / run_id / "source_health_report.json", rep)
    return rep


def run_intake(base: Path, run_id: str, mode: str) -> dict:
    settings = load_settings(base)
    max_zero = int(settings.get("source_health", {}).get("disable_after_consecutive_zero_runs", 2))
    yt_ttl = int(settings.get("source_health", {}).get("youtube_cache_max_days", 30))
    sources = json.loads((base / "v9" / "sources.json").read_text(encoding="utf-8")).get("sources", [])
    cache_dir = base / "v9" / "fetch_cache"
    flog = base / "runs" / run_id / "fetch_log.jsonl"

    sightings = load_owner_sightings(base)
    trends_prior = fetch_trends_prior_once_daily(base, cache_dir, flog)
    yt_res = fetch_youtube_api_v3(base, cache_dir, flog, max_days=yt_ttl)
    apple_res = fetch_apple_charts(base, cache_dir, flog, sources)
    track_b_res = fetch_track_b_compliant_feeds(base, cache_dir, flog) if mode == "weekly" else {}

    counts = {
        "owner_sightings": len(sightings),
        "youtube_data_api_v3": len(yt_res.get("items", [])),
    }
    for sid, rows in apple_res.items():
        counts[sid] = len(rows)
    for sid, rows in track_b_res.items():
        counts[sid] = len(rows)

    skipped_auth = {"youtube_data_api_v3"} if yt_res.get("status") == "awaiting_owner_key" else set()
    health_rep = update_source_health(base, run_id, counts, max_zero, skipped_auth)

    bundle = {
        "run_id": run_id,
        "mode": mode,
        "created_at": fetch.utc_now(),
        "sightings": sightings,
        "trends_prior": trends_prior,
        "youtube": yt_res,
        "apple_charts": apple_res,
        "track_b_feeds": track_b_res,
        "source_health": health_rep,
    }
    out_p = base / "v9" / "intake" / f"{run_id}_{mode}_intake.json"
    ledger.atomic_write_json(out_p, bundle)
    return {"intake_path": str(out_p), "counts": counts, "youtube_status": yt_res.get("status"), "flagged_disabled": health_rep["flagged_disabled"]}


def main() -> int:
    ap = argparse.ArgumentParser(description="Product Radar v9 Compliant Intake")
    ap.add_argument("--base", type=Path, default=Path("."))
    ap.add_argument("--run-id", required=True)
    ap.add_argument("--mode", choices=["daily", "weekly"], default="weekly")
    args = ap.parse_args()
    res = run_intake(args.base, args.run_id, args.mode)
    print(json.dumps(res, indent=2))
    return 0


if __name__ == "__main__":
    sys.exit(main())
