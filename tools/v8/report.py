"""One-page Cycle Report Writer (F13) + Inventory Trigger for Product Radar v8."""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import inventory  # noqa: E402
import v8_mandate  # noqa: E402


def run_f13(base: Path, run_id: str) -> dict:
    run_dir = base / "runs" / run_id
    num = run_id.replace("v8_run_", "")
    out_path = base / "final-reports" / f"v8_cycle_{num}_report.md"
    out_path.parent.mkdir(parents=True, exist_ok=True)

    jrep = json.loads((run_dir / "judge_report.json").read_text(encoding="utf-8")) if (run_dir / "judge_report.json").exists() else {}
    plan = json.loads((run_dir / "plan.json").read_text(encoding="utf-8")) if (run_dir / "plan.json").exists() else {}
    metrics = json.loads((run_dir / "metrics.json").read_text(encoding="utf-8")) if (run_dir / "metrics.json").exists() else {}
    oc = json.loads((run_dir / "open_cluster_summary.json").read_text(encoding="utf-8")) if (run_dir / "open_cluster_summary.json").exists() else {}
    h2 = json.loads((run_dir / "h2_report.json").read_text(encoding="utf-8")) if (run_dir / "h2_report.json").exists() else {}

    dec_lines = "\n".join(f"- `{d['thesis_id']}` -> **{d['state']}** (score `{d['score_100']}`: {d['reason']})" for d in jrep.get("decisions", [])[:10]) or "- No theses judged."
    report_md = f"""# Product Radar v8 — Cycle {num} Report

{v8_mandate.ANTI_FAILURE_HIGHLIGHT.strip()}

1. **Decisions & Ceiling Mix:**
{dec_lines}

2. **Open Clustering & Novelty (`F4`):**
- Clusters: `{oc.get('clusters_total', 0)}` | Multi-mode LEADS: `{oc.get('leads_created', 0)}` | Novel outside old 16: `{oc.get('novel_clusters_outside_16', 0)}`
- Money attached share: `{oc.get('money_attached_share', 0)}` | Unmatched share: `{oc.get('unmatched_share', 1.0)}`

3. **Tournament & Evaluation (`EVAL_VERSION 5.0`):**
- Order-swap consistency: `{jrep.get('order_swap_consistency', 'NA')}` | Evolved children: `{jrep.get('evolved_children', [])}`
- Archive cells: `{metrics.get('archive_cells', 0)}` | Ceiling mix: `{metrics.get('ceiling_mix', {})}` | Owner agreement: `{metrics.get('owner_agreement', 'NA')}`
- Planned budget: `{plan.get('total_budget_minutes', 0)}m` | Reality throttled: `{plan.get('reality_throttled', False)}`

4. **Harness² (`{h2.get('selection_mode', 'answer_free')}`, `k={h2.get('k', 2)}`):**
- Chosen: `{h2.get('chosen', 'BASE')}` (adopted=`{h2.get('adopted', False)}`, `R={h2.get('budget_rollouts', 8)}`, `P={h2.get('budget_stages', 6)}`)
"""
    out_path.write_text(report_md, encoding="utf-8")
    inv_res = inventory.update_inventory(base)
    return {"report_path": str(out_path), "inventory": inv_res}
