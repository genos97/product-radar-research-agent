"""WordPress.org Plugin Support Forum & Low-Star Review RSS v5 miner."""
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
    run_id: str = "v7_run_201",
    snapshots_dir: Path | None = None,
    found_by: str = "miner",
    lane: str = "A_indie_b2b",
    id_prefix: str = "WPS",
    mode: str = "support",  # 'support' (forum bugs/issues) or 'reviews' (low-star only)
    source_id: str | None = None,
) -> list[dict]:
    if mode == "support":
        url = f"https://wordpress.org/support/plugin/{plugin_slug}/feed/"
        src_id = source_id or ("wp_india_support_rss" if lane == "B_india_consumer_smb" else "wp_support_rss")
    else:
        url = f"https://wordpress.org/support/plugin/{plugin_slug}/reviews/feed/?filter=1"
        src_id = source_id or "wp_1star_reviews"

    res = fetch.fetch_and_scrub(url, cache_dir, fetch_log)
    if not res["ok"]:
        return []
    snaps = snapshots_dir or (cache_dir.parent / "snapshots")
    try:
        root = ET.fromstring(Path(res["snapshot_path"]).read_text(encoding="utf-8"))
    except Exception:
        return []
    out = []
    for idx, item in enumerate(root.findall(".//item")):
        if len(out) >= limit:
            break
        title = (item.findtext("title") or "").strip()
        if mode == "reviews" and ("(5 stars)" in title.lower() or "(4 stars)" in title.lower()):
            continue
        desc = evidence.clean_html_to_text(item.findtext("description") or "")
        link = (item.findtext("link") or url).strip()
        plain = f"{title}: {desc}".strip() if desc else title
        if not plain or len(plain) < 20:
            continue
        rec = evidence.make_evidence_record(
            ev_id=f"{id_prefix}-{len(out)+1:03d}",
            run_id=run_id,
            lane=lane,
            source_id=src_id,
            found_by=found_by,
            url=link,
            post_id=link.rstrip("/").split("/")[-1] or f"wps-{idx+1}",
            group_key=f"wp:{mode}:{plugin_slug}",
            src_snapshot_path=Path(res["snapshot_path"]),
            snapshots_dir=snaps,
            plain_doc_text=plain,
        )
        ok, _ = evidence.validate_evidence_record(rec)
        if ok:
            out.append(rec)
    return out
