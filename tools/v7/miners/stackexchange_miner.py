"""StackExchange Public API v4 miner (uses /search/excerpts for full question+excerpt text)."""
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
    id_prefix: str = "SE",
    source_id: str | None = None,
) -> list[dict]:
    q = urllib.parse.quote(query)
    url = f"https://api.stackexchange.com/2.3/search/excerpts?order=desc&sort=relevance&q={q}&site=stackoverflow&pagesize={limit}"
    res = fetch.fetch_and_scrub(url, cache_dir, fetch_log)
    if not res["ok"]:
        return []
    snaps = snapshots_dir or (cache_dir.parent / "snapshots")
    try:
        data = json.loads(Path(res["snapshot_path"]).read_text(encoding="utf-8"))
    except Exception:
        return []
    out = []
    for idx, item in enumerate(data.get("items", [])[:limit]):
        title = evidence.clean_html_to_text(item.get("title") or "").strip()
        excerpt = evidence.clean_html_to_text(item.get("excerpt") or "").strip()
        qid = item.get("question_id")
        if not title or not qid:
            continue
        link = f"https://stackoverflow.com/questions/{qid}"
        plain = f"{title}. {excerpt}".strip() if excerpt else title
        rec = evidence.make_evidence_record(
            ev_id=f"{id_prefix}-{idx+1:03d}",
            run_id=run_id,
            lane=lane,
            source_id=source_id or ("stackexchange_india" if lane == "B_india_consumer_smb" else "stackexchange_api"),
            found_by=found_by,
            url=link,
            post_id=str(qid),
            group_key=f"stackoverflow:{qid}",
            src_snapshot_path=Path(res["snapshot_path"]),
            snapshots_dir=snaps,
            plain_doc_text=plain,
            engagement={"value": item.get("score", 0), "unit": "score", "scope": "post"},
        )
        ok, _ = evidence.validate_evidence_record(rec)
        if ok:
            out.append(rec)
    return out
