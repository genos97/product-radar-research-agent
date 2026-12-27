"""DEV.to Official Articles API v6 miner."""
import json
import sys
import urllib.parse
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
import evidence  # noqa: E402
import fetch  # noqa: E402


def mine(
    tag: str = "saas",
    cache_dir: Path | None = None,
    fetch_log: Path | None = None,
    limit: int = 8,
    run_id: str = "v6_run_301",
    snapshots_dir: Path | None = None,
    found_by: str = "miner",
    lane: str = "A_indie_b2b",
    id_prefix: str = "DEVTO",
) -> list[dict]:
    t = urllib.parse.quote(tag)
    url = f"https://dev.to/api/articles?tag={t}&per_page={limit}"
    res = fetch.fetch_and_scrub(url, cache_dir, fetch_log)
    if not res["ok"]:
        return []
    snaps = snapshots_dir or (cache_dir.parent / "snapshots")
    try:
        items = json.loads(Path(res["snapshot_path"]).read_text(encoding="utf-8"))
    except Exception:
        return []
    out = []
    for item in items[:limit]:
        title = (item.get("title") or "").strip()
        desc = (item.get("description") or "").strip()
        art_url = item.get("url") or ""
        aid = item.get("id")
        if not title or not art_url or not aid:
            continue
        plain = f"{title}. {desc}".strip()
        rec = evidence.make_evidence_record(
            ev_id=f"{id_prefix}-{len(out)+1:03d}",
            run_id=run_id,
            lane=lane,
            source_id="devto_api",
            found_by=found_by,
            url=art_url,
            post_id=str(aid),
            group_key=f"devto:{tag}",
            src_snapshot_path=Path(res["snapshot_path"]),
            snapshots_dir=snaps,
            plain_doc_text=plain,
            posted_at=(item.get("published_at") or "unknown")[:10],
            posted_at_basis="exact",
        )
        ok, _ = evidence.validate_evidence_record(rec)
        if ok:
            out.append(rec)
    return out
