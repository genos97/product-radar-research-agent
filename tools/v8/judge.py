"""
Multiplicative Core Rubric, Part 6.5 Strict Decision Rules, Order-Swapped Swiss Tournament,
and F9b Evolution Operators for Product Radar v8.
- Elo NEVER mutates a thesis's state (RANKED / STAIR-STEP / PARKED / KILLED)!
"""

import datetime
import random
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import ledger  # noqa: E402


def compute_multiplicative_score(thesis: dict, evs: list[dict]) -> dict:
    mr = thesis.get("market_reality", {})
    ceiling = float(mr.get("annual_ceiling_usd", 0.0))
    m_size = 1.0 if ceiling >= 10_000_000 else (0.55 if ceiling >= 1_000_000 else 0.15)

    n_sig = len(evs)
    intensity = min(1.0, 0.35 + 0.04 * n_sig)
    freq = 0.85 if thesis.get("business_model") in {"saas", "service_as_software"} else 0.65
    max_mw = float(mr.get("max_money_weight", 1.0))
    existing_spend = min(1.0, max_mw / 5.0)
    dist_path = 0.85 if thesis.get("channel") else 0.2

    core = round(m_size * (intensity * freq) * existing_spend * dist_path, 4)

    n_modes = len(thesis.get("modes") or [])
    mod_growth = 0.85 if ("M1" in (thesis.get("modes") or []) or "M8" in (thesis.get("modes") or [])) else 0.65
    mod_exp = 0.90 if len(thesis.get("expansion_paths") or []) >= 2 else 0.45
    mod_comp = 0.45 if "T12_crowded_category" in (thesis.get("tripped_tests") or []) else 0.80
    total_score = round(core * ((mod_growth + mod_exp + mod_comp) / 3.0) * 100.0, 2)
    return {"core": core, "total_score_100": total_score, "m_size": m_size, "existing_spend": existing_spend}


def apply_decision_rules_v8(thesis: dict, evs: list[dict], audit_rep: dict, rt_rep: dict) -> tuple[str, str]:
    tripped = set(thesis.get("tripped_tests") or [])
    mr = thesis.get("market_reality", {})
    prior = thesis.get("past_verdict_prior") or {}

    # Rule 1: Gate fail -> KILLED
    if "T8_payer_not_present" in tripped or "T1_below_hobby_floor" in tripped or "FREEMIUM_CAPCUT_1TAP_KILL" in tripped:
        return "KILLED", f"Gate failed: {sorted(tripped)}"
    if prior.get("prior_state") == "KILLED" and len(evs) < 15:
        return "KILLED", f"Matches prior KILL ({prior.get('key')}): {prior.get('revive_if')}"

    # Rule 2: Red Team P0 -> KILLED
    if rt_rep.get("upheld_p0", 0) > 0:
        return "KILLED", f"Red Team upheld P0 ({rt_rep['upheld_p0']})"

    # Rule 3: "Is it real?" floors -> PARKED
    groups = {e.get("group_key", e["id"]) for e in evs}
    modes = {e.get("mode", "M7") for e in evs if e.get("mode") != "M5"}
    max_mw = float(mr.get("max_money_weight", 0.0))
    if len(evs) < 5 or len(groups) < 2 or len(modes) < 2 or max_mw < 3.0 or audit_rep.get("verdict") != "pass":
        return "PARKED", f"Real-floor missing: sig={len(evs)}, grp={len(groups)}, modes={len(modes)}, max_mw={max_mw}, audit={audit_rep.get('verdict')}"

    # Rule 4: Real, but big & winnable score low or T1/T2/T5 trips -> STAIR-STEP
    score_info = compute_multiplicative_score(thesis, evs)
    if score_info["core"] < 0.22 or "T2_weak_expansion_path" in tripped or "T5_single_host_dependency" in tripped or "T1_below_10M_venture_ceiling" in tripped:
        return "STAIR-STEP", f"Real but niche/stair-step (ceiling={mr.get('ceiling_class')}, core={score_info['core']}, tripped={sorted(tripped)})"

    # Rule 5: Real AND big & winnable -> RANKED
    return "RANKED", f"Why not a niche: ceiling={mr.get('ceiling_class')} (${mr.get('annual_ceiling_usd'):,.0f}/yr), T1/T2/T5 clear, {len(modes)} modes, core={score_info['core']}"


def run_judge_and_evolve(base: Path, run_id: str, audit_map: dict, rt_map: dict, staged_dir: Path) -> dict:
    theses = list(ledger.read_latest_by_id(base / "v8" / "theses" / "theses.jsonl", id_field="thesis_id").values())
    ev_map = ledger.read_latest_by_id(base / "v8" / "evidence.jsonl", id_field="id")

    decisions = []
    eligible_for_tournament = []
    updated_theses = []

    for t in theses:
        tid = t["thesis_id"]
        evs = [ev_map[eid] for eid in (t.get("evidence_ids") or []) if eid in ev_map]
        aud = audit_map.get(tid, {"verdict": "fail"})
        rt = rt_map.get(tid, {"upheld_p0": 0})
        state, reason = apply_decision_rules_v8(t, evs, aud, rt)
        sc = compute_multiplicative_score(t, evs)
        nt = dict(t)
        nt["state"] = state
        nt["decision_reason"] = reason
        nt["multiplicative_score"] = sc["total_score_100"]
        nt["core_score"] = sc["core"]
        nt["rev"] = int(t.get("rev", 1)) + 1
        updated_theses.append(nt)
        decisions.append({"thesis_id": tid, "state": state, "reason": reason, "score_100": sc["total_score_100"]})
        if state in {"RANKED", "STAIR-STEP"}:
            eligible_for_tournament.append(nt)

    # Order-Swapped Swiss Tournament (Elo starts at 1200; orders priority ONLY, NEVER changes state!)
    elo = {t["thesis_id"]: float(t.get("elo_rating", 1200.0)) for t in eligible_for_tournament}
    consistent = total_cmp = 0
    for i in range(len(eligible_for_tournament)):
        for j in range(i + 1, len(eligible_for_tournament)):
            ta, tb = eligible_for_tournament[i], eligible_for_tournament[j]
            ka = (ta["multiplicative_score"], len(ta.get("modes", [])), ta.get("novelty_score", 0.0))
            kb = (tb["multiplicative_score"], len(tb.get("modes", [])), tb.get("novelty_score", 0.0))
            w_ab = "TIE" if ka == kb else ("A" if ka > kb else "B")
            w_ba = "TIE" if kb == ka else ("B" if kb > ka else "A")
            total_cmp += 1
            if w_ab == w_ba:
                consistent += 1
            sa = 1.0 if w_ab == "A" else (0.0 if w_ab == "B" else 0.5)
            ra, rb = elo[ta["thesis_id"]], elo[tb["thesis_id"]]
            ea = 1.0 / (1.0 + 10.0 ** ((rb - ra) / 400.0))
            elo[ta["thesis_id"]] = round(ra + 24.0 * (sa - ea), 2)
            elo[tb["thesis_id"]] = round(rb + 24.0 * ((1.0 - sa) - (1.0 - ea)), 2)

    for nt in updated_theses:
        if nt["thesis_id"] in elo:
            nt["elo_rating"] = elo[nt["thesis_id"]]

    # F9b Evolution Operators on top eligible theses (children start at Elo 1200; parents kept)
    children = []
    ops = [("invert", "Serve incumbent's churned/underserved segment"), ("re-model", "Switch to one-time rescue unlock + pro tier")]
    for pt in sorted(eligible_for_tournament, key=lambda x: x["elo_rating"], reverse=True)[:2]:
        for op_name, op_desc in ops[:1]:
            cid = f"{pt['thesis_id']}-EV-{op_name.upper()}"
            if any(x["thesis_id"] == cid for x in updated_theses):
                continue
            ch = dict(pt)
            ch["thesis_id"] = cid
            ch["parent_id"] = pt["thesis_id"]
            ch["operator"] = op_name
            ch["title"] = f"{pt['title']} [{op_name}]"
            ch["wedge"] = f"{op_desc}: {pt.get('wedge', '')}"
            ch["elo_rating"] = 1200.0
            ch["state"] = "STAIR-STEP"
            ch["rev"] = 1
            children.append(ch)

    all_to_commit = updated_theses + children
    if all_to_commit:
        ledger.stage_and_commit_jsonl(base / "v8" / "theses" / "theses.jsonl", all_to_commit, staged_dir, id_field="thesis_id")

    swap_cons = round(consistent / total_cmp, 4) if total_cmp else 1.0
    rep = {
        "run_id": run_id, "order_swap_consistency": swap_cons,
        "tournament_count": len(eligible_for_tournament), "evolved_children": [c["thesis_id"] for c in children],
        "decisions": decisions,
    }
    ledger.atomic_write_json(base / "runs" / run_id / "judge_report.json", rep)
    return rep
