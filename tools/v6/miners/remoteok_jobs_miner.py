"""RemoteOK B2B Ops & Finance Jobs API v6 miner (pays_person proof)."""
import json
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
import evidence  # noqa: E402
import fetch  # noqa: E402

OPS_JOB_PAT = re.compile(
    r"\b(?:bookkeep|billing|accounts payable|accounts receivable|reconcil|revops|compliance|payroll|invoice|qa engineer|data entry|stripe|shopify|quickbooks|finance ops)\b",
    re.I,
)


def mine(
    query_tag: str = "",
    cache_dir: Path | None = None,
    fetch_log: Path | None = None,
    limit: int = 8,
    run_id: str = "v6_run_301",
    snapshots_dir: Path | None = None,
    found_by: str = "miner",
    id_prefix: str = "ROK",
) -> list[dict]:
    url = "https://remoteok.com/api"
    res = fetch.fetch_and_scrub(url, cache_dir, fetch_log)
    if not res["ok"]:
        return []
    snaps = snapshots_dir or (cache_dir.parent / "snapshots")
    try:
        items = json.loads(Path(res["snapshot_path"]).read_text(encoding="utf-8"))
    except Exception:
        return []
    out = []
    for item in items:
        if len(out) >= limit:
            break
        if not isinstance(item, dict) or not item.get("position"):
            continue
        pos = str(item.get("position", "")).strip()
        desc = evidence.clean_html_to_text(str(item.get("description", ""))).strip()
        sal_min = item.get("salary_min") or 0
        sal_max = item.get("salary_max") or 0
        if not OPS_JOB_PAT.search(f"{pos} {desc[:500]}"):
            continue
        if query_tag and query_tag.lower() not in f"{pos} {desc[:600]}".lower():
            continue
        sal_str = f"paying ${sal_min}-${sal_max}/yr" if sal_min and int(sal_min) > 0 else "hiring full-time ops staff"
        plain = f"Company hiring {pos} ({sal_str}) to manually handle workflow: {desc[:220]}"
        jid = str(item.get("id") or len(out) + 1)
        job_url = item.get("url") or f"https://remoteok.com/remote-jobs/{jid}"
        rec = evidence.make_evidence_record(
            ev_id=f"{id_prefix}-{len(out)+1:03d}",
            run_id=run_id,
            lane="A_indie_b2b",
            source_id="remoteok_jobs",
            found_by=found_by,
            url=job_url,
            post_id=jid,
            group_key=f"remoteok:{jid}",
            src_snapshot_path=Path(res["snapshot_path"]),
            snapshots_dir=snaps,
            plain_doc_text=plain,
            posted_at=(item.get("date") or "unknown")[:10],
            posted_at_basis="exact",
        )
        ok, _ = evidence.validate_evidence_record(rec)
        if ok:
            out.append(rec)
    return out
