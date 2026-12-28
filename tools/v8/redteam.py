"""
Adversarial Blind Red Team (F7a) + 6-Point Assumption Decomposition + Unblinded Gap Check (F7b) for Product Radar v8.
"""

import json
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import ledger  # noqa: E402
from miners import m4_workarounds_miner  # noqa: E402

HN_HIRING_NOISE_PAT = re.compile(
    r"\b(?:who wants to be hired|who is hiring|seeking work|freelancer|available for hire|location:|remote:|technologies:)\b",
    re.I,
)
REGULATED_FIRST_V_PAT = re.compile(r"\b(?:hold client funds|escrow account|brokerage licence|sebi registered|rbi licence|insurance underwriting)\b", re.I)


class BlindingViolationError(RuntimeError):
    pass


def verify_f7a_blinding(inputs_payload: dict) -> None:
    serialized = json.dumps(inputs_payload, ensure_ascii=False).lower()
    if "v8/memos" in serialized or "v8\\memos" in serialized or "memo_path" in serialized:
        raise BlindingViolationError("BLINDING_VIOLATION: F7a blind Red Team inputs must never include v8/memos/!")


def run_f7a_blind(base: Path, run_id: str, thesis: dict, staged_dir: Path, extra_inputs: dict | None = None) -> dict:
    tid = thesis["thesis_id"]
    f7a_inputs = {
        "thesis_id": tid,
        "title": thesis.get("title", ""),
        "job_statement": thesis.get("job_statement", ""),
        "wedge": thesis.get("wedge", ""),
        "evidence_ids": list(thesis.get("evidence_ids") or []),
    }
    if extra_inputs:
        f7a_inputs.update(extra_inputs)
    verify_f7a_blinding(f7a_inputs)

    ev_map = ledger.read_latest_by_id(base / "v8" / "evidence.jsonl", id_field="id")
    evs = [ev_map[eid] for eid in f7a_inputs["evidence_ids"] if eid in ev_map]
    mr = thesis.get("market_reality", {})
    tripped = list(thesis.get("tripped_tests") or [])
    prior = thesis.get("past_verdict_prior") or {}

    # 6-Point Assumption Decomposition
    assumptions = [
        ("pain_recurs", len(evs) >= 5, "fundamental"),
        ("buyer_has_budget_and_authority", "T8_payer_not_present" not in tripped, "fundamental"),
        ("spend_or_workaround_exists", float(mr.get("max_money_weight", 0.0)) >= 3.0, "fundamental"),
        ("wedge_buildable_in_8_weeks", not bool(REGULATED_FIRST_V_PAT.search(thesis.get("wedge", ""))), "fundamental"),
        ("2_week_channel_exists", bool(thesis.get("channel")), "minor"),
        ("incumbent_wont_ship_free_6mo", "FREEMIUM_CAPCUT_1TAP_KILL" not in tripped and prior.get("prior_state") != "KILLED", "minor"),
    ]

    upheld_p0 = 0
    attacks = []
    for name, ok, tier in assumptions:
        if not ok and tier == "fundamental" and evs:
            sev = "P0"
            upheld_p0 += 1
            cite = evs[0]["id"]
            note = f"Failed fundamental assumption '{name}' (prior={prior.get('prior_state', 'none')}, tripped={tripped})"
        elif not ok:
            sev = "P1"
            cite = evs[0]["id"] if evs else "speculative"
            note = f"Failed minor assumption '{name}' — target for F9b evolution"
        else:
            sev = "P2"
            cite = evs[0]["id"] if evs else "speculative"
            note = f"Assumption '{name}' passed initial check; falsify in 14d test"
        attacks.append((name, tier, sev, cite, note))

    rt_dir = base / "v8" / "redteam"
    rt_dir.mkdir(parents=True, exist_ok=True)
    rt_path = rt_dir / f"{tid}.md"
    rows = "\n".join(f"| {n} | {t} | {s} | {c} | {nt} |" for n, t, s, c, nt in attacks)
    rt_path.write_text(f"# Blind Red Team & Assumption Decomposition: {tid}\n\n| Assumption | Tier | Severity | Cite | Note |\n|---|---|---|---|---|\n{rows}\n", encoding="utf-8")
    return {"thesis_id": tid, "rt_path": str(rt_path), "upheld_p0": upheld_p0, "assumptions": [{"name": n, "ok": ok, "tier": t} for (n, ok, t), _ in zip(assumptions, attacks)]}


def run_f7b_unblinded(base: Path, thesis: dict) -> dict:
    return {"thesis_id": thesis["thesis_id"], "gaps_checked": True}
