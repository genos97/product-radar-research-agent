"""WordPress.org Plugin Reviews RSS v4 miner (extracts title + full review body)."""
import sys
import xml.etree.ElementTree as ET
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
import evidence  # noqa: E402
import fetch  # noqa: E402


def mine(
    plugin_slug: str,
    cache_dir: Path,
    fetch_log: Path | None = None,
    limit: int = 10,
    run_id: str = "run_101",
    snapshots_dir: Path | None = None,
    found_by: str = "miner",
    lane: str = "A_indie_b2b",
    id_prefix: str = "WPR",
) -> list[dict]:
    url = f"https://wordpress.org/support/plugin/{plugin_slug}/reviews/feed/"
    res = fetch.fetch_and_scrub(url, cache_dir, fetch_log)
    if not res["ok"]:
        return []
    snaps = snapshots_dir or (cache_dir.parent / "snapshots")
    try:
        root = ET.fromstring(Path(res["snapshot_path"]).read_text(encoding="utf-8"))
    except Exception:
        return []
    out = []
    for idx, item in enumerate(root.findall(".//item")[:limit]):
        title = (item.findtext("title") or "").strip()
        desc = evidence.clean_html_to_text(item.findtext("description") or "")
        link = (item.findtext("link") or url).strip()
        plain = f"{title}: {desc}".strip() if desc else title
        if not plain or len(plain) < 15:
            continue
        rec = evidence.make_evidence_record(
            ev_id=f"{id_prefix}-{idx+1:03d}",
            run_id=run_id,
            lane=lane,
            source_id="wp_reviews_rss",
            found_by=found_by,
            url=link,
            post_id=link.rstrip("/").split("/")[-1] or f"wpr-{idx+1}",
            group_key=f"wp:{plugin_slug}",
            src_snapshot_path=Path(res["snapshot_path"]),
            snapshots_dir=snaps,
            plain_doc_text=plain,
        )
        ok, _ = evidence.validate_evidence_record(rec)
        if ok:
            out.append(rec)
    return out
