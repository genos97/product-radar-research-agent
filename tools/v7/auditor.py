"""
Strict Claim, Quote, Purity, & Commercial-Spend Auditor (F8) for Product Radar v7.
"""

import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import evidence  # noqa: E402
import ledger  # noqa: E402
import money_verifier  # noqa: E402
import pain_classifier  # noqa: E402
import v7_mandate  # noqa: E402

REDIRECT_URL_PAT = re.compile(r"(?:google\.com/url\?|vertexaisearch|/search\?q=)", re.IGNORECASE)


def audit_candidate(base: Path, cand: dict) -> dict:
    cand_id = cand["cand_id"]
    rev = int(cand.get("investigation_cycles", 1)) or 1
    ev_map = ledger.read_latest_by_id(base / "v7" / "evidence.jsonl", id_field="id")
    cl_map = ledger.read_latest_by_id(base / "v7" / "claims.jsonl", id_field="claim_id")

    ev_ids = list(cand.get("evidence_ids") or [])
    cand_evs = [ev_map[eid] for eid in ev_ids if eid in ev_map]

    checked = in_snap = canonical_ok = confirmed_money = commercial_money = 0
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

        p_res = pain_classifier.classify_pain(e.get("url", ""), e.get("quote", ""))
        m_res = money_verifier.verify_money_signal(e.get("quote", ""), is_real_pain=p_res["is_real_pain"])
        if ok and p_res["is_real_pain"] and m_res["type"] != "none" and m_res["basis_quote"]:
            confirmed_money += 1
            if e.get("source_id") in v7_mandate.COMMERCIAL_MONEY_SOURCES:
                commercial_money += 1

    unverified_claims = [cid for cid in (cand.get("claim_ids") or []) if cl_map.get(cid, {}).get("status") != "verified"]
    purity = float(cand.get("cluster_purity", 0.0))
    q_rate = round(in_snap / checked, 4) if checked > 0 else 0.0
    passed = (checked > 0 and q_rate == 1.0 and canonical_ok == checked and len(unverified_claims) == 0 and purity >= 0.75)

    report = {
        "cand_id": cand_id, "rev": rev, "checked_evidence": checked,
        "quote_in_snapshot_rate": q_rate, "canonical_url_ok": canonical_ok == checked,
        "confirmed_money_count": confirmed_money, "commercial_money_count": commercial_money,
        "cluster_purity": purity, "unverified_claims": unverified_claims,
        "failed_evidence": failed_evs, "verdict": "pass" if passed else "fail",
    }
    audit_dir = base / "v7" / "audit"
    audit_dir.mkdir(parents=True, exist_ok=True)
    ledger.atomic_write_json(audit_dir / f"{cand_id}_r{rev}.json", report)
    return report
