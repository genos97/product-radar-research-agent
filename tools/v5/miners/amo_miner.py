"""Mozilla Add-ons (AMO) v4 miner (extracts full review body)."""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
import evidence  # noqa: E402
import fetch  # noqa: E402


def mine(
    addon_slug: str,
    cache_dir: Path,
    fetch_log: Path | None = None,
    limit: int = 10,
    run_id: str = "run_101",
    snapshots_dir: Path | None = None,
    found_by: str = "miner",
    lane: str = "A_indie_b2b",
    id_prefix: str = "AMO",
) -> list[dict]:
    url = f"https://addons.mozilla.org/api/v5/ratings/rating/?addon={addon_slug}&score=1,2&page_size={limit}"
    res = fetch.fetch_and_scrub(url, cache_dir, fetch_log)
    if not res["ok"]:
        return []
    snaps = snapshots_dir or (cache_dir.parent / "snapshots")
    try:
        data = json.loads(Path(res["snapshot_path"]).read_text(encoding="utf-8"))
    except Exception:
        return []
    out = []
    for idx, r in enumerate(data.get("results", [])[:limit]):
        body = evidence.clean_html_to_text(r.get("body") or "").strip()
        if not body or len(body) < 15:
            continue
        rid = str(r.get("id", idx + 1))
        rec = evidence.make_evidence_record(
            ev_id=f"{id_prefix}-{idx+1:03d}",
            run_id=run_id,
            lane=lane,
            source_id="mozilla_amo",
            found_by=found_by,
            url=f"https://addons.mozilla.org/en-US/firefox/addon/{addon_slug}/reviews/{rid}/",
            post_id=rid,
            group_key=f"amo:{addon_slug}",
            src_snapshot_path=Path(res["snapshot_path"]),
            snapshots_dir=snaps,
            plain_doc_text=body,
            posted_at=(r.get("created") or "unknown")[:10],
            posted_at_basis="exact",
        )
        ok, _ = evidence.validate_evidence_record(rec)
        if ok:
            out.append(rec)
    return out
