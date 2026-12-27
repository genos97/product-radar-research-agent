"""One-page Cycle Report Writer (F13) + Inventory Trigger for Product Radar v5."""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import inventory  # noqa: E402


def run_f13(base: Path, run_id: str) -> dict:
    run_dir = base / "runs" / run_id
    num = run_id.replace("v5_run_", "")
    out_path = base / "final-reports" / f"v5_cycle_{num}_report.md"
    out_path.parent.mkdir(parents=True, exist_ok=True)

    jrep = json.loads((run_dir / "judge_report.json").read_text(encoding="utf-8")) if (run_dir / "judge_report.json").exists() else {}
    plan = json.loads((run_dir / "plan.json").read_text(encoding="utf-8")) if (run_dir / "plan.json").exists() else {}
    metrics = json.loads((run_dir / "metrics.json").read_text(encoding="utf-8")) if (run_dir / "metrics.json").exists() else {}
    pii = json.loads((run_dir / "pii_scan.json").read_text(encoding="utf-8")) if (run_dir / "pii_scan.json").exists() else {}

    dec_lines = "\n".join(f"- `{d['cand_id']}` -> **{d['state']}** ({d['reason']})" for d in jrep.get("decisions", [])) or "- No candidates judged."
    exp_doc = json.loads((base / "v5" / "experiments.json").read_text(encoding="utf-8")) if (base / "v5" / "experiments.json").exists() else {"experiments": []}
    h2_rep = json.loads((run_dir / "h2_report.json").read_text(encoding="utf-8")) if (run_dir / "h2_report.json").exists() else {}

    report_md = f"""# Product Radar v5 — Cycle {num} Report

1. **Decisions (state changes & reasons):**
{dec_lines}

2. **Reversals & Quality:**
- Order-swap consistency: `{jrep.get('order_swap_consistency', 'NA')}` | Priority lane slot: `{plan.get('priority_lane_slot', 'NA')}`

3. **Lane spend vs target (minutes):**
- Planned total: `{plan.get('total_budget_minutes', 0)}m` | Lane budgets: `{json.dumps(plan.get('lane_budgets', {}))}`

4. **Rolling metrics (EVAL_VERSION 3.0):**
- Validated outcomes (north star): `0` (awaiting human test runs)
- Signals evaluated: `{metrics.get('n_signals', 0)}` | Real-pain rate: `{metrics.get('real_pain_rate', 0)}` | Money rate: `{metrics.get('money_signal_rate', 0)}`
- Praise caught: `{metrics.get('praise_caught', 0)}` | Fine FP caught: `{metrics.get('fine_fp_caught', 0)}` | Median Purity: `{metrics.get('cluster_purity_median', 'NA')}`
- PII findings: `{pii.get('total_findings', 0)}`

5. **Experiments:** `{len(exp_doc.get('experiments', []))}` recorded in `v5/experiments.json`.

6. **Harness² Recursive Self-Improvement (`google-research/harness2`):**
- Mode: `{h2_rep.get('mode', 'NA')}` (`k={h2_rep.get('k', 'NA')}`) | Proposer: `{h2_rep.get('proposer_source', 'NA')}`
- Chosen: `{h2_rep.get('chosen', 'NA')}` (adopted=`{h2_rep.get('adopted', False)}`, score `{h2_rep.get('base_score', 0)}` -> `{h2_rep.get('chosen_score', 0)}`, delta `{h2_rep.get('score_delta', 0)}`)
- Modified components: `{h2_rep.get('modified_components', [])}` | Query veins added: `{h2_rep.get('queries_added', 0)}`
"""
    out_path.write_text(report_md, encoding="utf-8")
    inv_res = inventory.update_inventory(base)
    return {"report_path": str(out_path), "inventory": inv_res}
