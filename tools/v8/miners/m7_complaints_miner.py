"""M7 Commercial Complaints Miner for Product Radar v8 (wraps clean Shopify, US/IN iOS, Play IN, HN)."""
import json
import re
import sys
import urllib.parse
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
import evidence  # noqa: E402
import fetch  # noqa: E402
import pain_classifier  # noqa: E402

TRUNCATE_BLOCK_PAT = re.compile(r"data-truncate-content-copy[^>]*>(.*?)</div>", re.DOTALL | re.IGNORECASE)
VENDOR_REPLY_PAT = re.compile(r"^(?:thank you for|thanks for|hi there|we apologize|we are sorry|our support team|please reach out)", re.I)
QUOTED_REVIEW_PAT = re.compile(r'"((?:[^"\\]|\\.){45,600})"')
NOISE_JS_PAT = re.compile(r"(?:https?://|play\.google|googleusercontent|function\s*\(|var\s+|px;|rgb\(|aria-|data-|android\.|com\.|widget|tooltip|button|menu|privacy policy|terms of service|recordisabovefold|<src:|img element|webkit|viewport|<br\s*/?>|</div>|curated collections|bug fixes|what'?s new|performance improvements|minor fixes|ui enhancements)", re.I)


def mine_shopify(app_slug: str, cache_dir: Path, fetch_log: Path | None, limit: int = 6, run_id: str = "v8_run_501", snapshots_dir: Path | None = None, id_prefix: str = "M7SH") -> list[dict]:
    url = f"https://apps.shopify.com/{app_slug}/reviews?ratings%5B%5D=1&ratings%5B%5D=2"
    res = fetch.fetch_html_in_memory(url, fetch_log)
    if not res["ok"]:
        return []
    snaps = snapshots_dir or (cache_dir.parent / "snapshots")
    out = []
    for idx, b in enumerate(TRUNCATE_BLOCK_PAT.findall(res["html"])):
        if len(out) >= limit:
            break
        plain = re.sub(r"\s+", " ", evidence.clean_html_to_text(b)).strip()
        if len(plain) < 40 or plain.startswith("Merchants say") or VENDOR_REPLY_PAT.search(plain):
            continue
        if not pain_classifier.classify_pain(url, plain)["is_real_pain"]:
            continue
        rec = evidence.make_evidence_record(
            ev_id=f"{id_prefix}-{len(out)+1:03d}", run_id=run_id, lane="business_smb", source_id="shopify_app_reviews",
            found_by="m7_complaints", url=f"https://apps.shopify.com/{app_slug}/reviews", post_id=f"{app_slug}-{idx+1}",
            group_key=f"shopify:{app_slug}", src_snapshot_path=snaps, snapshots_dir=snaps, plain_doc_text=plain,
        )
        rec["mode"] = "M7"
        rec["record_kind"] = "complaint"
        ok, _ = evidence.validate_evidence_record(rec)
        if ok:
            out.append(rec)
    return out


def mine_app_store(app_id: str, app_slug: str, country: str, cache_dir: Path, fetch_log: Path | None, limit: int = 6, run_id: str = "v8_run_501", snapshots_dir: Path | None = None, id_prefix: str = "M7IOS") -> list[dict]:
    url = f"https://itunes.apple.com/{country}/rss/customerreviews/id={app_id}/sortBy=mostRecent/json"
    res = fetch.fetch_and_scrub(url, cache_dir, fetch_log)
    if not res["ok"]:
        return []
    snaps = snapshots_dir or (cache_dir.parent / "snapshots")
    try:
        entries = json.loads(Path(res["snapshot_path"]).read_text(encoding="utf-8")).get("feed", {}).get("entry", [])
    except Exception:
        return []
    if isinstance(entries, dict):
        entries = [entries]
    out = []
    src_id = "app_store_in_rss" if country == "in" else "app_store_us_b2b_rss"
    for idx, entry in enumerate(entries):
        if len(out) >= limit:
            break
        r_raw = entry.get("im:rating", {}).get("label")
        if r_raw is not None and int(r_raw) > 2:
            continue
        title = (entry.get("title", {}).get("label") or "").strip()
        content = (entry.get("content", {}).get("label") or "").strip()
        if not content:
            continue
        plain = f"{title}: {content}".strip() if title else content
        rec = evidence.make_evidence_record(
            ev_id=f"{id_prefix}-{len(out)+1:03d}", run_id=run_id, lane="business_smb", source_id=src_id,
            found_by="m7_complaints", url=entry.get("link", {}).get("attributes", {}).get("href", url),
            post_id=str(entry.get("id", {}).get("label") or f"ios-{idx+1}"), group_key=f"ios:{country}:{app_slug}",
            src_snapshot_path=Path(res["snapshot_path"]), snapshots_dir=snaps, plain_doc_text=plain,
            posted_at=(entry.get("updated", {}).get("label") or "unknown")[:10], posted_at_basis="exact",
            country="IN" if country == "in" else "US",
        )
        rec["mode"] = "M7"
        rec["record_kind"] = "complaint"
        ok, _ = evidence.validate_evidence_record(rec)
        if ok:
            out.append(rec)
    return out


def mine_gplay_in(pkg_id: str, cache_dir: Path, fetch_log: Path | None, limit: int = 6, run_id: str = "v8_run_501", snapshots_dir: Path | None = None, id_prefix: str = "M7GP") -> list[dict]:
    url = f"https://play.google.com/store/apps/details?id={pkg_id}&hl=en_IN&gl=IN"
    res = fetch.fetch_html_in_memory(url, fetch_log)
    if not res["ok"]:
        return []
    snaps = snapshots_dir or (cache_dir.parent / "snapshots")
    seen_txt, out = set(), []
    for idx, m in enumerate(QUOTED_REVIEW_PAT.finditer(res["html"])):
        if len(out) >= limit:
            break
        raw_s = m.group(1)
        if NOISE_JS_PAT.search(raw_s):
            continue
        try:
            decoded = json.loads(f'"{raw_s}"')
        except Exception:
            decoded = raw_s.replace('\\"', '"').replace("\\n", " ")
        clean_s = re.sub(r"\s+", " ", decoded).strip()
        if len(clean_s) < 45 or clean_s.count(" ") < 6 or clean_s in seen_txt:
            continue
        if not pain_classifier.classify_pain(url, clean_s)["is_real_pain"]:
            continue
        seen_txt.add(clean_s)
        rec = evidence.make_evidence_record(
            ev_id=f"{id_prefix}-{len(out)+1:03d}", run_id=run_id, lane="business_smb", source_id="google_play_in",
            found_by="m7_complaints", url=url, post_id=f"{pkg_id}-{idx+1}", group_key=f"gplay_in:{pkg_id}",
            src_snapshot_path=snaps, snapshots_dir=snaps, plain_doc_text=clean_s, country="IN",
        )
        rec["mode"] = "M7"
        rec["record_kind"] = "complaint"
        ok, _ = evidence.validate_evidence_record(rec)
        if ok:
            out.append(rec)
    return out
