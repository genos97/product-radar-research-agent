"""
One-page Cycle Report Writer (F13) for Product Radar v4 (§10.4).
Writes final-reports/cycle_<num>_report.md.
"""

import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import inventory  # noqa: E402
import ledger  # noqa: E402


def run_f13(base: Path, run_id: str) -> dict:
    run_dir = base / "runs" / run_id
    num = run_id.replace("run_", "")
    out_path = base / "final-reports" / f"cycle_{num}_report.md"
    out_path.parent.mkdir(parents=True, exist_ok=True)

    jrep = json.loads((run_dir / "judge_report.json").read_text(encoding="utf-8")) if (run_dir / "judge_report.json").exists() else {}
    plan = json.loads((run_dir / "plan.json").read_text(encoding="utf-8")) if (run_dir / "plan.json").exists() else {}
    metrics = json.loads((run_dir / "metrics.json").read_text(encoding="utf-8")) if (run_dir / "metrics.json").exists() else {}
    pii = json.loads((run_dir / "pii_scan.json").read_text(encoding="utf-8")) if (run_dir / "pii_scan.json").exists() else {}

    decisions = jrep.get("decisions", [])
    dec_lines = "\n".join(f"- `{d['cand_id']}` -> **{d['state']}** ({d['reason']})" for d in decisions) or "- No candidates reached Judge in this cycle."
    lane_budgets = plan.get("lane_budgets", {})
    exp_doc = json.loads((base / "v4" / "experiments.json").read_text(encoding="utf-8")) if (base / "v4" / "experiments.json").exists() else {"experiments": []}

    report_md = f"""# Product Radar v4 — Cycle {num} Report

1. **Decisions (state changes & reasons):**
{dec_lines}

2. **Reversals & what was missed:**
- Order-swap consistency: `{jrep.get('order_swap_consistency', 'NA')}` | Cold-start mode: `{jrep.get('cold_start_mode', 'NA')}`.

3. **Lane spend vs target (minutes):**
- Planned total: `{plan.get('total_budget_minutes', 0)}m` | Lane budgets: `{json.dumps(lane_budgets)}` | Backlog throttled: `{plan.get('backlog_throttled', False)}`.

4. **Rolling metrics (north star first):**
- Validated outcomes (north star): `0` (awaiting human-approved validation tests)
- Signals evaluated: `{metrics.get('n_signals', 0)}` | Real-pain rate: `{metrics.get('real_pain_rate', 0)}` | Money-signal rate: `{metrics.get('money_signal_rate', 0)}`
- PII findings: `{pii.get('total_findings', 0)}` | Evaluator version: `{metrics.get('eval_version', '2.0')}`

5. **Experiments:**
- Total recorded experiments: `{len(exp_doc.get('experiments', []))}`

6. **What needs the human:**
- Review pending validation kits in `v4/validation_tests.jsonl` and approve in `human/approvals.yaml` if ready to test.

7. **What I'm least sure about:**
- Whether current allowed public APIs provide sufficient explicit `money.basis_quote` evidence without Reddit/G2.
"""
    out_path.write_text(report_md, encoding="utf-8")
    inv_res = inventory.update_inventory(base)
    return {"report_path": str(out_path), "inventory": inv_res}
