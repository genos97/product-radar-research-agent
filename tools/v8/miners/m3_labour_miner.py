"""M3 Labour & Service-Spend Miner for Product Radar v8 (Greenhouse, Ashby, RemoteOK)."""
import json
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
import evidence  # noqa: E402
import fetch  # noqa: E402

OPS_ROLE_PAT = re.compile(
    r"\b(?:payroll|bookkeep|billing|accounts payable|accounts receivable|reconcil|revops|compliance|audit|tax|finance ops|operations|support ops|data analyst|video editor|content ops)\b",
    re.I,
)


def _make_labour_rec(ev_id: str, run_id: str, source_id: str, url: str, post_id: str, group_key: str, snap: Path, snaps_dir: Path, plain: str) -> dict | None:
    rec = evidence.make_evidence_record(
        ev_id=ev_id, run_id=run_id, lane="business_smb", source_id=source_id, found_by="m3_labour",
        url=url, post_id=post_id, group_key=group_key, src_snapshot_path=snap, snapshots_dir=snaps_dir,
        plain_doc_text=plain, posted_at="recent", posted_at_basis="api_field",
    )
    rec["mode"] = "M3"
    rec["record_kind"] = "labour_signal"
    rec["money"] = {"type": "pays_person", "amount": None, "currency": "USD", "basis_quote": "hiring"} if "hiring" in plain.lower() else rec["money"]
    ok, _ = evidence.validate_evidence_record(rec)
    return rec if ok else None


def mine_greenhouse(board: str, cache_dir: Path, fetch_log: Path | None, limit: int = 5, run_id: str = "v8_run_501", snapshots_dir: Path | None = None, id_prefix: str = "M3GH") -> list[dict]:
    url = f"https://boards-api.greenhouse.io/v1/boards/{board}/jobs"
    res = fetch.fetch_and_scrub(url, cache_dir, fetch_log)
    if not res["ok"]:
        return []
    snaps = snapshots_dir or (cache_dir.parent / "snapshots")
    try:
        jobs = json.loads(Path(res["snapshot_path"]).read_text(encoding="utf-8")).get("jobs", [])
    except Exception:
        return []
    out = []
    for j in jobs:
        if len(out) >= limit:
            break
        title = (j.get("title") or "").strip()
        if not OPS_ROLE_PAT.search(title):
            continue
        loc = (j.get("location") or {}).get("name") or "Remote"
        jurl = j.get("absolute_url") or url
        plain = f"Company ({board}) hiring {title} ({loc}) to manually run recurring operational workflows."
        rec = _make_labour_rec(f"{id_prefix}-{len(out)+1:03d}", run_id, "greenhouse_boards", jurl, str(j.get("id") or len(out)+1), f"ats:greenhouse:{board}", Path(res["snapshot_path"]), snaps, plain)
        if rec:
            out.append(rec)
    return out


def mine_ashby(board: str, cache_dir: Path, fetch_log: Path | None, limit: int = 5, run_id: str = "v8_run_501", snapshots_dir: Path | None = None, id_prefix: str = "M3ASH") -> list[dict]:
    url = f"https://api.ashbyhq.com/posting-api/job-board/{board}"
    res = fetch.fetch_and_scrub(url, cache_dir, fetch_log)
    if not res["ok"]:
        return []
    snaps = snapshots_dir or (cache_dir.parent / "snapshots")
    try:
        jobs = json.loads(Path(res["snapshot_path"]).read_text(encoding="utf-8")).get("jobs", [])
    except Exception:
        return []
    out = []
    for idx, j in enumerate(jobs, 1):
        if len(out) >= limit:
            break
        title = (j.get("title") or "").strip()
        if not OPS_ROLE_PAT.search(title):
            continue
        jurl = j.get("jobUrl") or j.get("applyUrl") or url
        plain = f"Company ({board}) hiring {title} to handle recurring operational workflows."
        rec = _make_labour_rec(f"{id_prefix}-{len(out)+1:03d}", run_id, "ashby_boards", jurl, str(j.get("id") or idx), f"ats:ashby:{board}", Path(res["snapshot_path"]), snaps, plain)
        if rec:
            out.append(rec)
    return out


def mine_remoteok(query_tag: str, cache_dir: Path, fetch_log: Path | None, limit: int = 5, run_id: str = "v8_run_501", snapshots_dir: Path | None = None, id_prefix: str = "M3ROK") -> list[dict]:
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
        if not OPS_ROLE_PAT.search(f"{pos} {desc[:400]}"):
            continue
        if query_tag and query_tag.lower() not in f"{pos} {desc[:500]}".lower():
            continue
        sal_min, sal_max = item.get("salary_min") or 0, item.get("salary_max") or 0
        sal_str = f"paying ${sal_min}-${sal_max}/yr" if sal_min and int(sal_min) > 0 else "hiring full-time ops staff"
        plain = f"Company hiring {pos} ({sal_str}) to manually handle workflow: {desc[:200]}"
        jid = str(item.get("id") or len(out) + 1)
        rec = _make_labour_rec(f"{id_prefix}-{len(out)+1:03d}", run_id, "remoteok_jobs", item.get("url") or f"https://remoteok.com/remote-jobs/{jid}", jid, f"remoteok:{query_tag or 'ops'}", Path(res["snapshot_path"]), snaps, plain)
        if rec:
            out.append(rec)
    return out
