"""
Pairwise Judge (F9) and V6 §6.4 Deterministic Decision Table.
Requires >=3 confirmed money quotes (>=2 from COMMERCIAL_MONEY_SOURCES) & purity >=0.75.
"""

import datetime
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import ledger  # noqa: E402


def score_pair_deterministic(cand_a: dict, cand_b: dict, audit_map: dict) -> str:
    def key(c: dict) -> tuple:
        aud = audit_map.get(c["cand_id"], {})
        return (
            aud.get("commercial_money_count", 0),
            aud.get("confirmed_money_count", 0),
            float(c.get("cluster_purity", 0.0)),
            c.get("independent_signals", 0),
            c.get("distinct_sources", 0),
            c["cand_id"],
        )
    ka, kb = key(cand_a), key(cand_b)
    if ka[:-1] == kb[:-1]:
        return "TIE"
    return "A" if ka > kb else "B"


def apply_decision_table_v6(cand: dict, audit_rep: dict, rt_upheld_p0: int, beliefs_map: dict) -> tuple[str, str, list[str]]:
    hl = cand.get("hard_limit_check", {})
    if hl.get("verdict") == "fail":
        return "KILLED", f"Hard limit violated: {hl.get('limit')}", []
    if rt_upheld_p0 > 0:
        return "KILLED", f"Upheld evidence-backed P0 ({rt_upheld_p0})", []

    any_tested = False
    for bid in cand.get("belief_ids", []):
        b = beliefs_map.get(bid, {})
        if b.get("test_status") == "tested":
            any_tested = True
        if b.get("test_status") == "found_unanswered" and (bid.endswith("-B1") or bid.endswith("-B2")):
            return "KILLED", f"Unanswered falsifier on {bid}", []

    n_sig = int(cand.get("independent_signals", 0))
    n_grp = int(cand.get("distinct_groups", 0))
    n_src = int(cand.get("distinct_sources", 0))
    n_mon = int(audit_rep.get("confirmed_money_count", 0))
    n_comm = int(audit_rep.get("commercial_money_count", 0))
    purity = float(cand.get("cluster_purity", 0.0))
    aud_pass = audit_rep.get("verdict") == "pass"

    missing = []
    if n_sig < 15:
        missing.append(f"independent_signals:{n_sig}<15")
    if n_grp < 5:
        missing.append(f"distinct_groups:{n_grp}<5")
    if n_src < 3:
        missing.append(f"distinct_sources:{n_src}<3")
    if n_mon < 3:
        missing.append(f"confirmed_money:{n_mon}<3")
    if n_comm < 2:
        missing.append(f"commercial_money:{n_comm}<2")
    if purity < 0.75:
        missing.append(f"cluster_purity:{purity}<0.75")
    if not aud_pass:
        missing.append(f"audit:{audit_rep.get('verdict', 'missing')}")
    if not any_tested:
        missing.append("no_falsifier_tested")

    if not missing:
        return "RANKED", f"Passed all V6 §6.4 bars (sig={n_sig}, grp={n_grp}, src={n_src}, mon={n_mon}, comm_mon={n_comm}, purity={purity})", []
    return "PARKED", f"Missing: {', '.join(missing)}", missing


def run_judge(base: Path, run_id: str, candidates: list[dict], audit_map: dict, rt_map: dict, staged_dir: Path) -> dict:
    beliefs_map = ledger.load_beliefs(base).get("beliefs", {})
    ranked_pool = [c for c in ledger.read_latest_by_id(base / "v6" / "candidates.jsonl", "cand_id").values() if c.get("state") == "RANKED"]
    cold_start = len(ranked_pool) < 3

    elo: dict[str, float] = {c["cand_id"]: float(c.get("rank_rating", 1500.0)) for c in candidates}
    comparisons = []
    consistent_cnt = 0

    for i in range(len(candidates)):
        for j in range(i + 1, len(candidates)):
            ca, cb = candidates[i], candidates[j]
            w_ab = score_pair_deterministic(ca, cb, audit_map)
            w_ba_raw = score_pair_deterministic(cb, ca, audit_map)
            w_ba = "TIE" if w_ba_raw == "TIE" else ("B" if w_ba_raw == "A" else "A")
            consistent = (w_ab == w_ba)
            if consistent:
                consistent_cnt += 1
            final_w = w_ab if consistent else "TIE"

            ra, rb = elo[ca["cand_id"]], elo[cb["cand_id"]]
            ea = 1.0 / (1.0 + 10.0 ** ((rb - ra) / 400.0))
            sa = 1.0 if final_w == "A" else (0.0 if final_w == "B" else 0.5)
            elo[ca["cand_id"]] = round(ra + 24.0 * (sa - ea), 2)
            elo[cb["cand_id"]] = round(rb + 24.0 * ((1.0 - sa) - (1.0 - ea)), 2)
            comparisons.append({"a": ca["cand_id"], "b": cb["cand_id"], "winner_ab": w_ab, "winner_ba": w_ba, "consistent": consistent, "final": final_w})

    swap_consistency = round(consistent_cnt / len(comparisons), 4) if comparisons else 1.0
    decisions = []
    next_rev_dt = (datetime.date.today() + datetime.timedelta(days=14)).isoformat()

    for c in candidates:
        cid = c["cand_id"]
        aud = audit_map.get(cid, {"verdict": "missing", "confirmed_money_count": 0, "commercial_money_count": 0})
        rt_p0 = rt_map.get(cid, {}).get("upheld_p0", 0)
        new_state, reason, missing = apply_decision_table_v6(c, aud, rt_p0, beliefs_map)
        revive_if = "" if new_state == "RANKED" else f"Resolve ({', '.join(missing) or reason}) with commercial-spend evidence"
        updates = {"rank_rating": elo.get(cid, 1500.0), "revive_if": revive_if, "next_review_at": next_rev_dt if new_state == "RANKED" else None}
        ledger.transition_candidate(base, cid, new_state, reason, "judge", staged_dir, updates=updates)
        decisions.append({"cand_id": cid, "state": new_state, "reason": reason, "elo": elo.get(cid, 1500.0), "missing": missing})

    report = {"run_id": run_id, "cold_start_mode": cold_start, "order_swap_consistency": swap_consistency, "comparisons": comparisons, "decisions": decisions}
    ledger.atomic_write_json(base / "runs" / run_id / "judge_report.json", report)
    return report
