"""
Claim & Quote Auditor (F8) for Product Radar v4 (§6.2).
Verifies 100% of quotes against scrubbed snapshots, checks canonical URLs,
verifies claims, and checks money basis_quote substrings.
"""

import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import evidence  # noqa: E402
import ledger  # noqa: E402

REDIRECT_URL_PAT = re.compile(r"(?:google\.com/url\?|vertexaisearch|/search\?q=)", re.IGNORECASE)


def audit_candidate(base: Path, cand: dict, import_mode: bool = False) -> dict:
    cand_id = cand["cand_id"]
    rev = int(cand.get("investigation_cycles", 1)) or 1
    ev_map = ledger.read_latest_by_id(base / "v4" / "evidence.jsonl", id_field="id")
    cl_map = ledger.read_latest_by_id(base / "v4" / "claims.jsonl", id_field="claim_id")

    ev_ids = list(cand.get("evidence_ids") or [])
    cand_evs = [ev_map[eid] for eid in ev_ids if eid in ev_map]

    checked = 0
    in_snap = 0
    canonical_ok = 0
    confirmed_money = 0
    failed_evs = []

    for e in cand_evs:
        checked += 1
        ok, errs = evidence.validate_evidence_record(e, base_dir=base)
        if "quote_not_in_snapshot" not in errs and "snapshot_missing" not in errs:
            in_snap += 1
        else:
            failed_evs.append({"id": e["id"], "errors": errs})
        if not REDIRECT_URL_PAT.search(e.get("url", "")):
            canonical_ok += 1
        m = e.get("money") if isinstance(e.get("money"), dict) else {"type": e.get("money_signal", "none"), "basis_quote": e.get("basis_quote", "")}
        if ok and m.get("type", "none") != "none" and m.get("basis_quote"):
            confirmed_money += 1

    unverified_claims = []
    for cid in cand.get("claim_ids") or []:
        c = cl_map.get(cid)
        if not c or c.get("status") != "verified":
            unverified_claims.append(cid)

    q_rate = round(in_snap / checked, 4) if checked > 0 else 0.0
    passed = (checked > 0 and q_rate == 1.0 and canonical_ok == checked and len(unverified_claims) == 0)

    report = {
        "cand_id": cand_id,
        "rev": rev,
        "import_mode": import_mode,
        "checked_evidence": checked,
        "quote_in_snapshot_rate": q_rate,
        "canonical_url_ok": canonical_ok == checked,
        "confirmed_money_count": confirmed_money,
        "unverified_claims": unverified_claims,
        "failed_evidence": failed_evs,
        "verdict": "pass" if passed else ("import_unverified" if import_mode else "fail"),
    }

    audit_dir = base / "v4" / "audit"
    audit_dir.mkdir(parents=True, exist_ok=True)
    ledger.atomic_write_json(audit_dir / f"{cand_id}_r{rev}.json", report)
    return report
