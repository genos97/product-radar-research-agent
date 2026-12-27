"""Apple App Store Customer Reviews RSS v4 miner (filters 1-3 star pain reviews, full title+body)."""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
import evidence  # noqa: E402
import fetch  # noqa: E402


def mine(
    app_id: str,
    cache_dir: Path,
    fetch_log: Path | None = None,
    country: str = "in",
    limit: int = 15,
    run_id: str = "v7_run_401",
    snapshots_dir: Path | None = None,
    found_by: str = "miner",
    id_prefix: str = "IOS",
    max_rating: int = 3,
    app_slug: str = "",
) -> list[dict]:
    url = f"https://itunes.apple.com/{country}/rss/customerreviews/id={app_id}/sortBy=mostRecent/json"
    res = fetch.fetch_and_scrub(url, cache_dir, fetch_log)
    if not res["ok"]:
        return []
    snaps = snapshots_dir or (cache_dir.parent / "snapshots")
    try:
        data = json.loads(Path(res["snapshot_path"]).read_text(encoding="utf-8"))
    except Exception:
        return []
    entries = data.get("feed", {}).get("entry", [])
    if isinstance(entries, dict):
        entries = [entries]
    out = []
    lane = "B_india_consumer_smb" if country == "in" else "A_indie_b2b"
    for idx, entry in enumerate(entries):
        if len(out) >= limit:
            break
        rating_raw = entry.get("im:rating", {}).get("label")
        if rating_raw is not None:
            try:
                if int(rating_raw) > max_rating:
                    continue
            except ValueError:
                pass
        title = (entry.get("title", {}).get("label") or "").strip()
        content = (entry.get("content", {}).get("label") or "").strip()
        if not content:
            continue
        plain = f"{title}: {content}".strip() if title else content
        eid = entry.get("id", {}).get("label") or f"ios-{idx+1}"
        rec = evidence.make_evidence_record(
            ev_id=f"{id_prefix}-{len(out)+1:03d}",
            run_id=run_id,
            lane=lane,
            source_id="app_store_in_rss" if country == "in" else "app_store_us_b2b_rss",
            found_by=found_by,
            url=entry.get("link", {}).get("attributes", {}).get("href", url),
            post_id=str(eid),
            group_key=f"ios:{country}:{app_slug or app_id}",
            src_snapshot_path=Path(res["snapshot_path"]),
            snapshots_dir=snaps,
            plain_doc_text=plain,
            posted_at=(entry.get("updated", {}).get("label") or "unknown")[:10],
            posted_at_basis="exact",
            country="IN" if country == "in" else "unknown",
            country_basis="store_country" if country == "in" else "unknown",
        )
        ok, _ = evidence.validate_evidence_record(rec)
        if ok:
            out.append(rec)
    return out
