"""
Step 7 Backfill: Re-attack all 16 v3 catalog items (outside planner caps).
Stage 1: Import all 16 items into IN_REVIEW, run F7a (blind), F7b, F8 (--import-mode), and §6.4.
Stage 2: Move Stage-1 PARKED items to INVESTIGATING, run F6 top-up live evidence,
         then F7a -> F7b -> F8 (strict) -> F9 (§6.4 decision table).
"""

import csv
import json
import sys
from pathlib import Path

BASE = Path(r"c:\Users\vk7mm\Grind\startup-research")
sys.path.insert(0, str(BASE / "tools" / "v4"))
import auditor  # noqa: E402
import investigator  # noqa: E402
import judge  # noqa: E402
import ledger  # noqa: E402
import pii_scan  # noqa: E402
import redteam  # noqa: E402


def run_backfill(base: Path = BASE, run_id: str = "backfill_v3") -> list[dict]:
    cat_path = base / "final-reports" / "master_product_catalog.csv"
    staged_dir = base / "runs" / run_id / "staged"
    staged_dir.mkdir(parents=True, exist_ok=True)

    with open(cat_path, "r", encoding="utf-8", errors="replace") as f:
        items = list(csv.DictReader(f))

    beliefs_doc = ledger.load_beliefs(base)
    bmap = beliefs_doc.setdefault("beliefs", {})
    memo_dir = base / "v4" / "memos"
    memo_dir.mkdir(parents=True, exist_ok=True)

    stage1_results = {}
    summary_rows = []

    # --- STAGE 1: Import Mode ---
    for item in items:
        pid = item["product_id"]
        cand_id = f"V3-{pid}"
        name = item["name"]
        memo_path = memo_dir / f"{cand_id}_r1.md"
        memo_path.write_text(
            f"# {cand_id} {name}, memo rev 1 (v3 Import)\n"
            f"Lane: A_indie_b2b | Imported from: {item.get('report_path', '')}\n\n"
            f"1. Problem Overview: {item.get('problem_overview', '')}\n"
            f"2. Solution Wedge: {item.get('solution', '')}\n"
            f"3. Overall Description: {item.get('overall_description', '')}\n"
            f"4. Pricing/MoR: {item.get('day1_mor_stack', '')} | v3 Score: {item.get('score_100', '')}\n"
            f"5. Snapshot status: UNKNOWN (v3 dossier has no v4 scrubbed snapshots)\n",
            encoding="utf-8",
        )

        b1, b2, b3 = f"{cand_id}-B1", f"{cand_id}-B2", f"{cand_id}-B3"
        bmap[b1] = {"belief_id": b1, "cand_id": cand_id, "statement": f"Users suffer pain: {name}", "p": 0.6, "falsifiers": ["Built-in default"], "support_ids": [], "against_ids": [], "test_status": "untested", "last_tested_at": None, "history": []}
        bmap[b2] = {"belief_id": b2, "cand_id": cand_id, "statement": f"Buyers pay: {item.get('day1_mor_stack', '')}", "p": 0.5, "falsifiers": ["No paid demand"], "support_ids": [], "against_ids": [], "test_status": "untested", "last_tested_at": None, "history": []}
        bmap[b3] = {"belief_id": b3, "cand_id": cand_id, "statement": f"Reachable: {item.get('target_buyer', '')}", "p": 0.5, "falsifiers": ["Enterprise only"], "support_ids": [], "against_ids": [], "test_status": "untested", "last_tested_at": None, "history": []}

        cand = ledger.transition_candidate(
            base=base,
            cand_id=cand_id,
            to_state="IN_REVIEW",
            reason="Step 7 Stage 1 v3 catalog import",
            actor="backfill_v3",
            staged_dir=staged_dir,
            updates={
                "lane": "A_indie_b2b",
                "title": name,
                "problem_statement": item.get("problem_overview", "")[:220],
                "who_pays": item.get("target_buyer", "Small businesses"),
                "impact": 4,
                "hard_limit_check": {"limit": "none", "verdict": "pass", "evidence_ids": []},
                "investigation_cycles": 1,
                "imported_v3": True,
                "evidence_ids": [],
                "independent_signals": 0,
                "distinct_groups": 0,
                "distinct_sources": 0,
                "claim_ids": [],
                "belief_ids": [b1, b2, b3],
                "memo_path": str(memo_path),
                "scores": {},
                "rank_rating": 1500.0,
                "revive_if": "",
                "next_review_at": None,
            },
        )
        ledger.save_beliefs(base, beliefs_doc)

        rt = redteam.run_f7a_blind(base, run_id, cand, staged_dir)
        redteam.run_f7b_unblinded(base, cand)
        aud = auditor.audit_candidate(base, cand, import_mode=True)
        s1_state, s1_reason, s1_missing = judge.apply_decision_table_6_4(cand, aud, rt["upheld_p0"], bmap)
        assert s1_state != "RANKED", f"Stage 1 violation: {cand_id} reached RANKED without snapshots!"
        ledger.transition_candidate(base, cand_id, s1_state, f"Stage 1: {s1_reason}", "backfill_judge", staged_dir, updates={"revive_if": f"Top-up snapshots: {', '.join(s1_missing)}"})
        stage1_results[cand_id] = (s1_state, s1_reason)

    # --- STAGE 2: Top-Up Investigation on Surviving PARKED Items ---
    cands_latest = ledger.read_latest_by_id(base / "v4" / "candidates.jsonl", id_field="cand_id")
    for item in items:
        pid = item["product_id"]
        cand_id = f"V3-{pid}"
        name = item["name"]
        s1_state, s1_reason = stage1_results[cand_id]
        c = cands_latest[cand_id]

        if s1_state == "PARKED":
            c = ledger.transition_candidate(base, cand_id, "INVESTIGATING", "Step 7 Stage 2 top-up investigation", "backfill_v3", staged_dir)
            inv_res = investigator.run_investigation(base, run_id, c, staged_dir)
            c = ledger.read_latest_by_id(base / "v4" / "candidates.jsonl", id_field="cand_id")[cand_id]
            rt = redteam.run_f7a_blind(base, run_id, c, staged_dir)
            redteam.run_f7b_unblinded(base, c)
            aud = auditor.audit_candidate(base, c, import_mode=False)
            bmap = ledger.load_beliefs(base).get("beliefs", {})
            s2_state, s2_reason, _ = judge.apply_decision_table_6_4(c, aud, rt["upheld_p0"], bmap)
            ledger.transition_candidate(base, cand_id, s2_state, f"Stage 2: {s2_reason}", "backfill_judge", staged_dir, updates={"revive_if": "" if s2_state == "RANKED" else s2_reason})
            summary_rows.append({
                "product_id": pid,
                "name": name,
                "stage1_state": s1_state,
                "stage2_state": s2_state,
                "verified_signals": inv_res["on_topic_total"],
                "groups": inv_res["groups"],
                "sources": inv_res["sources"],
                "confirmed_money": aud["confirmed_money_count"],
                "upheld_p0": rt["upheld_p0"],
                "reason": s2_reason,
            })
        else:
            summary_rows.append({
                "product_id": pid,
                "name": name,
                "stage1_state": s1_state,
                "stage2_state": s1_state,
                "verified_signals": 0,
                "groups": 0,
                "sources": 0,
                "confirmed_money": 0,
                "upheld_p0": 1,
                "reason": s1_reason,
            })

    ledger.atomic_write_json(base / "runs" / run_id / "backfill_summary.json", summary_rows)
    return summary_rows


if __name__ == "__main__":
    rows = run_backfill()
    print(f"BACKFILL_COMPLETE: {len(rows)} items")
    for r in rows:
        print(f"{r['product_id']:<10} S1={r['stage1_state']:<6} S2={r['stage2_state']:<6} sig={r['verified_signals']:>2} grp={r['groups']:>2} src={r['sources']} mon={r['confirmed_money']} | {r['reason']}")
