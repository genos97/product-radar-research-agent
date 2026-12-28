"""
Strict Deterministic Auditor (F8) for Product Radar v8.
Verifies 100% quote-in-snapshot, zero redirect URLs, and sizing-input citations.
"""

import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import evidence  # noqa: E402
import ledger  # noqa: E402

REDIRECT_URL_PAT = re.compile(r"(?:google\.com/url\?|vertexaisearch|/search\?q=)", re.IGNORECASE)


def audit_thesis(base: Path, thesis: dict) -> dict:
    tid = thesis["thesis_id"]
    ev_map = ledger.read_latest_by_id(base / "v8" / "evidence.jsonl", id_field="id")
    evs = [ev_map[eid] for eid in (thesis.get("evidence_ids") or []) if eid in ev_map]

    checked = in_snap = canonical_ok = 0
    failed = []
    for e in evs:
        checked += 1
        ok, errs = evidence.validate_evidence_record(e, base_dir=base)
        if "quote_not_in_snapshot" not in errs and "snapshot_missing" not in errs:
            in_snap += 1
        else:
            failed.append({"id": e["id"], "errors": errs})
        if not REDIRECT_URL_PAT.search(e.get("url", "")):
            canonical_ok += 1

    sizing_cited = bool(thesis.get("buyer_n_citation")) and bool(thesis.get("spend_pool_citation"))
    q_rate = round(in_snap / checked, 4) if checked > 0 else 0.0
    passed = (checked > 0 and q_rate == 1.0 and canonical_ok == checked and sizing_cited)

    rep = {
        "thesis_id": tid, "checked": checked, "quote_in_snapshot_rate": q_rate,
        "canonical_url_ok": canonical_ok == checked, "sizing_cited": sizing_cited,
        "failed_evidence": failed, "verdict": "pass" if passed else "fail",
    }
    adir = base / "v8" / "audit"
    adir.mkdir(parents=True, exist_ok=True)
    ledger.atomic_write_json(adir / f"{tid}.json", rep)
    return rep
