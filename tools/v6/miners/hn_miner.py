"""Hacker News Algolia v4 miner (supports full comment_text & story_text bodies)."""
import json
import sys
import urllib.parse
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
import evidence  # noqa: E402
import fetch  # noqa: E402


def mine(
    query: str,
    cache_dir: Path,
    fetch_log: Path | None = None,
    limit: int = 10,
    run_id: str = "run_101",
    snapshots_dir: Path | None = None,
    found_by: str = "miner",
    lane: str = "A_indie_b2b",
    id_prefix: str = "HN",
    tags: str = "comment",
    source_id: str | None = None,
) -> list[dict]:
    q = urllib.parse.quote(query)
    url = f"https://hn.algolia.com/api/v1/search?query={q}&tags={tags}&hitsPerPage={limit}"
    res = fetch.fetch_and_scrub(url, cache_dir, fetch_log)
    if not res["ok"]:
        return []
    snaps = snapshots_dir or (cache_dir.parent / "snapshots")
    try:
        data = json.loads(Path(res["snapshot_path"]).read_text(encoding="utf-8"))
    except Exception:
        return []
    out = []
    for idx, hit in enumerate(data.get("hits", [])[:limit]):
        obj_id = hit.get("objectID")
        if tags == "comment":
            raw_body = hit.get("comment_text") or ""
            story_title = (hit.get("story_title") or "").strip()
            plain = evidence.clean_html_to_text(raw_body)
            if story_title and plain:
                plain = f"{story_title}: {plain}"
        else:
            title = (hit.get("title") or "").strip()
            story_txt = evidence.clean_html_to_text(hit.get("story_text") or "")
            plain = f"{title}. {story_txt}".strip() if story_txt else title

        if not plain or len(plain.strip()) < 20 or not obj_id:
            continue
        story_id = hit.get("story_id") or obj_id
        rec = evidence.make_evidence_record(
            ev_id=f"{id_prefix}-{idx+1:03d}",
            run_id=run_id,
            lane=lane,
            source_id=source_id or ("hn_india_comments" if lane == "B_india_consumer_smb" else "hn_algolia"),
            found_by=found_by,
            url=f"https://news.ycombinator.com/item?id={obj_id}",
            post_id=str(obj_id),
            group_key=f"hn:{story_id}",
            src_snapshot_path=Path(res["snapshot_path"]),
            snapshots_dir=snaps,
            plain_doc_text=plain,
            posted_at=(hit.get("created_at") or "unknown")[:10],
            posted_at_basis="exact",
            engagement={"value": hit.get("points") or 0, "unit": "upvotes", "scope": tags},
        )
        ok, _ = evidence.validate_evidence_record(rec)
        if ok:
            out.append(rec)
    return out
