"""Atlassian Marketplace v4 miner (uses fetch.fetch_and_scrub + evidence)."""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
import fetch  # noqa: E402
import evidence  # noqa: E402


def mine(query: str, cache_dir: Path, fetch_log: Path | None = None, limit: int = 10) -> list[dict]:
    url = f"https://marketplace.atlassian.com/rest/2/addons?text={query}&limit={limit}"
    res = fetch.fetch_and_scrub(url, cache_dir, fetch_log)
    if not res["ok"]:
        return []
    raw = Path(res["snapshot_path"]).read_text(encoding="utf-8")
    try:
        data = json.loads(raw)
    except Exception:
        return []
    out = []
    for idx, addon in enumerate(data.get("_embedded", {}).get("addons", [])[:limit]):
        summary = (addon.get("summary") or "").strip()
        if not summary:
            continue
        rec = {
            "id": f"ATL-{idx+1:03d}",
            "source_id": "atlassian_marketplace",
            "url": url,
            "date": "2026-12-26",
            "quote": summary[:300],
            "snapshot_path": res["snapshot_path"],
            "lane": "A_indie_b2b",
            "money_signal": "none",
        }
        ok, _ = evidence.validate_evidence_record(rec)
        if ok:
            out.append(rec)
    return out
