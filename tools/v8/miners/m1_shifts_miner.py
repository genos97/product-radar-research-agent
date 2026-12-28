"""M1 Shifts / Why-Now Miner for Product Radar v8 (US Federal Register, RBI RSS, SEBI RSS)."""
import json
import sys
import xml.etree.ElementTree as ET
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
import evidence  # noqa: E402
import fetch  # noqa: E402


def _make_shift_rec(ev_id: str, run_id: str, source_id: str, url: str, post_id: str, group_key: str, snap: Path, snaps_dir: Path, plain: str, posted_at: str, country: str) -> dict | None:
    rec = evidence.make_evidence_record(
        ev_id=ev_id, run_id=run_id, lane="business_smb", source_id=source_id, found_by="m1_shifts",
        url=url, post_id=post_id, group_key=group_key, src_snapshot_path=snap, snapshots_dir=snaps_dir,
        plain_doc_text=plain, posted_at=posted_at, posted_at_basis="api_field", country=country,
    )
    rec["mode"] = "M1"
    rec["record_kind"] = "shift_event"
    rec["money"] = {"type": "none", "amount": None, "currency": None, "basis_quote": ""}
    ok, _ = evidence.validate_evidence_record(rec)
    return rec if ok else None


def mine_federal_register(term: str, cache_dir: Path, fetch_log: Path | None, limit: int = 5, run_id: str = "v8_run_501", snapshots_dir: Path | None = None, id_prefix: str = "M1FR") -> list[dict]:
    import urllib.parse
    q = urllib.parse.quote(term)
    url = f"https://www.federalregister.gov/api/v1/documents.json?per_page={limit}&conditions%5Bterm%5D={q}"
    res = fetch.fetch_and_scrub(url, cache_dir, fetch_log)
    if not res["ok"]:
        return []
    snaps = snapshots_dir or (cache_dir.parent / "snapshots")
    try:
        items = json.loads(Path(res["snapshot_path"]).read_text(encoding="utf-8")).get("results", [])
    except Exception:
        return []
    out = []
    for idx, it in enumerate(items[:limit], 1):
        title = (it.get("title") or "").strip()
        abs_txt = (it.get("abstract") or "").strip()
        hurl = it.get("html_url") or url
        doc_num = it.get("document_number") or f"fr-{idx}"
        plain = f"Regulatory Shift ({it.get('publication_date', 'unknown')}): {title}. {abs_txt}".strip()
        rec = _make_shift_rec(f"{id_prefix}-{len(out)+1:03d}", run_id, "us_federal_register", hurl, str(doc_num), f"shift:fr:{term}", Path(res["snapshot_path"]), snaps, plain, str(it.get("publication_date") or "unknown")[:10], "US")
        if rec:
            out.append(rec)
    return out


def mine_rss_shifts(url: str, source_id: str, country: str, cache_dir: Path, fetch_log: Path | None, limit: int = 5, run_id: str = "v8_run_501", snapshots_dir: Path | None = None, id_prefix: str = "M1RSS") -> list[dict]:
    res = fetch.fetch_and_scrub(url, cache_dir, fetch_log)
    if not res["ok"]:
        return []
    snaps = snapshots_dir or (cache_dir.parent / "snapshots")
    try:
        root = ET.fromstring(Path(res["snapshot_path"]).read_text(encoding="utf-8"))
    except Exception:
        return []
    out = []
    for idx, item in enumerate(root.findall(".//item")[:limit], 1):
        title = (item.findtext("title") or "").strip()
        desc = evidence.clean_html_to_text(item.findtext("description") or "").strip()
        link = (item.findtext("link") or url).strip()
        pub = (item.findtext("pubDate") or "unknown").strip()[:16]
        plain = f"{source_id} policy notice: {title}. {desc}".strip()
        rec = _make_shift_rec(f"{id_prefix}-{len(out)+1:03d}", run_id, source_id, link, f"{source_id}-{idx}", f"shift:{source_id}", Path(res["snapshot_path"]), snaps, plain, pub, country)
        if rec:
            out.append(rec)
    return out
