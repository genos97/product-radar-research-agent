"""
Offline Experiment & Filter/Money Replay Harness for Product Radar v5.
Evaluates against v7/gold/signals_gold_v7.csv holdout (~250 rows).
"""

import csv
import datetime
import json
import sys
from pathlib import Path
from typing import Callable

sys.path.insert(0, str(Path(__file__).resolve().parent))
import evaluate  # noqa: E402
import ledger  # noqa: E402
import pii_scan  # noqa: E402


def render_lessons_md(lessons: list[dict], out_path: Path) -> None:
    lines = ["# Product Radar v5 — Active & Proposed Lessons", ""]
    for l in lessons:
        lines.append(f"## {l['lesson_id']} [{l['status']}] (tags: {', '.join(l.get('tags', []))})")
        lines.append(f"- **Failure:** {l['failure']}")
        lines.append(f"- **Detection:** {l['detection']}")
        lines.append(f"- **Fix:** {l['fix']}")
        lines.append(f"- **Proven by:** {l.get('proven_by', 'unproven')}")
        lines.append("")
    out_path.write_text("\n".join(lines), encoding="utf-8")


def load_gold_holdout(base: Path) -> list[dict]:
    p = base / "v7" / "gold" / "signals_gold_v7.csv"
    with open(p, "r", encoding="utf-8") as f:
        return [r for r in csv.DictReader(f) if r.get("partition") == "holdout"]


def evaluate_filter_experiment(
    base: Path,
    exp_id: str,
    hypothesis: str,
    filter_fn: Callable[[dict], bool],
    rows: list[dict] | None = None,
    touches_components: int = 1,
    filter_id: str | None = None,
    filter_desc: str = "",
) -> dict:
    dataset = rows if rows is not None else load_gold_holdout(base)
    if touches_components != 1:
        decision, reason = "rollback", f"Rejected: touches {touches_components} components"
        removed = tp = fp = 0
        precision = false_drop_rate = 0.0
    else:
        on_topic_rows = [r for r in dataset if str(r.get("is_real_pain", "true")).lower() == "true"]
        on_topic_total = len(on_topic_rows)
        removed_rows = [r for r in dataset if filter_fn(r)]
        removed = len(removed_rows)
        tp = sum(1 for r in removed_rows if str(r.get("is_real_pain", "true")).lower() == "false")
        fp = sum(1 for r in removed_rows if str(r.get("is_real_pain", "true")).lower() == "true")
        precision = round(tp / removed, 4) if removed > 0 else 0.0
        false_drop_rate = round(fp / on_topic_total, 4) if on_topic_total > 0 else 0.0

        pii_rep = pii_scan.scan_target(base / "v7" / "gold")
        if pii_rep["total_findings"] > 0:
            decision, reason = "rollback", "Guardrail failed: PII detected"
        elif false_drop_rate > 0.02:
            decision, reason = "rollback", f"Rejected: dropped {false_drop_rate*100:.1f}% of on_topic rows (>2.0%)"
        elif removed < 10:
            decision, reason = "inconclusive", f"Inconclusive: only {removed} rows removed (<10 min)"
        elif precision < 0.85:
            decision, reason = "rollback", f"Rejected: precision {precision:.3f} < 0.85"
        else:
            decision, reason = "adopt", f"Adopted: precision={precision:.3f}, false_drop={false_drop_rate*100:.1f}%"

    exp_rec = {
        "exp_id": exp_id,
        "timestamp": datetime.datetime.now(datetime.timezone.utc).isoformat(),
        "hypothesis": hypothesis,
        "component": "v5_filter",
        "target_metric": "precision_pain",
        "offline_result": {"dataset_size": len(dataset), "removed": removed, "tp_noise": tp, "fp_on_topic": fp, "precision": precision, "false_drop_rate": false_drop_rate},
        "decision": decision,
        "reason": reason,
        "evaluator_version": evaluate.EVAL_VERSION,
        "lesson_id": f"LES-{exp_id}",
    }

    exp_path = base / "v7" / "experiments.json"
    exp_doc = json.loads(exp_path.read_text(encoding="utf-8")) if exp_path.exists() else {"schema_version": "2.0", "experiments": []}
    exp_doc["experiments"] = [e for e in exp_doc.get("experiments", []) if e["exp_id"] != exp_id] + [exp_rec]
    ledger.atomic_write_json(exp_path, exp_doc)

    if decision == "adopt" and filter_id:
        fc_path = base / "tools" / "v7" / "settings" / "filter_cards.json"
        fc_doc = json.loads(fc_path.read_text(encoding="utf-8")) if fc_path.exists() else {"schema_version": "2.0", "filters": []}
        fc_doc["filters"] = [f for f in fc_doc.get("filters", []) if f["id"] != filter_id] + [{
            "id": filter_id, "description": filter_desc or hypothesis, "experiment_id": exp_id,
            "precision_on_gold": precision, "false_drop_rate": false_drop_rate, "active": True,
        }]
        ledger.atomic_write_json(fc_path, fc_doc)

    les_path = base / "v7" / "lessons.json"
    les_doc = json.loads(les_path.read_text(encoding="utf-8")) if les_path.exists() else {"schema_version": "2.0", "lessons": []}
    les_rec = {
        "lesson_id": f"LES-{exp_id}", "tags": ["v7", "miner", "filter"],
        "failure": hypothesis if decision == "rollback" else f"Noise pattern filtered by {exp_id}",
        "example_ids": [], "detection": reason, "fix": filter_desc or hypothesis,
        "status": "active" if decision == "adopt" else "retired", "proven_by": exp_id,
    }
    les_doc["lessons"] = [l for l in les_doc.get("lessons", []) if l["lesson_id"] != les_rec["lesson_id"]] + [les_rec]
    ledger.atomic_write_json(les_path, les_doc)
    render_lessons_md(les_doc["lessons"], base / "v7" / "lessons.md")
    return exp_rec
