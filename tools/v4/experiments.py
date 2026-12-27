"""
Offline Experiment & Filter-Card Replay Harness (§8.2) for Product Radar v4.
- Evaluates candidate filters against holdout/fixture labeled rows + fetch_cache.
- Adopts ONLY if: single component, >=20 removed rows, precision >= 0.90,
  on_topic false-drop rate <= 0.02 (2%), and guardrails pass (0 PII).
- Records every experiment in v4/experiments.json and writes/updates v4/lessons.json & v4/lessons.md.
"""

import csv
import datetime
import json
import re
import sys
from pathlib import Path
from typing import Callable

BASE = Path(r"c:\Users\vk7mm\Grind\startup-research")
sys.path.insert(0, str(BASE / "tools" / "v4"))
import evaluate  # noqa: E402
import ledger  # noqa: E402
import pii_scan  # noqa: E402


def render_lessons_md(lessons: list[dict], out_path: Path) -> None:
    lines = ["# Product Radar v4 — Active & Proposed Lessons", ""]
    for l in lessons:
        lines.append(f"## {l['lesson_id']} [{l['status']}] (tags: {', '.join(l.get('tags', []))})")
        lines.append(f"- **Failure:** {l['failure']}")
        lines.append(f"- **Detection:** {l['detection']}")
        lines.append(f"- **Fix:** {l['fix']}")
        lines.append(f"- **Proven by:** {l.get('proven_by', 'unproven')}")
        lines.append("")
    out_path.write_text("\n".join(lines), encoding="utf-8")


def load_gold_holdout(base: Path) -> list[dict]:
    p = base / "v4" / "gold" / "signals_gold.csv"
    with open(p, "r", encoding="utf-8") as f:
        return [r for r in csv.DictReader(f) if r.get("partition") == "holdout"]


def evaluate_filter_experiment(
    base: Path,
    exp_id: str,
    hypothesis: str,
    filter_fn: Callable[[dict], bool],  # returns True if row should be DROPPED
    rows: list[dict] | None = None,
    touches_components: int = 1,
    filter_id: str | None = None,
    filter_desc: str = "",
) -> dict:
    """
    Runs offline replay on holdout rows (or provided frozen fixture rows).
    Returns experiment record with decision: 'adopt' | 'rollback' | 'inconclusive'.
    """
    dataset = rows if rows is not None else load_gold_holdout(base)
    if touches_components != 1:
        decision = "rollback"
        reason = f"Rejected: touches {touches_components} components (must be 1)"
        removed, tp, fp, on_topic_total, on_topic_dropped = 0, 0, 0, 0, 0
        precision, false_drop_rate = 0.0, 0.0
    else:
        on_topic_rows = [r for r in dataset if str(r.get("is_real_pain", "true")).lower() == "true"]
        on_topic_total = len(on_topic_rows)
        removed_rows = [r for r in dataset if filter_fn(r)]
        removed = len(removed_rows)
        # True positive = dropped row that was actually NOT real pain (is_real_pain == false)
        tp = sum(1 for r in removed_rows if str(r.get("is_real_pain", "true")).lower() == "false")
        fp = sum(1 for r in removed_rows if str(r.get("is_real_pain", "true")).lower() == "true")
        on_topic_dropped = fp

        precision = round(tp / removed, 4) if removed > 0 else 0.0
        false_drop_rate = round(on_topic_dropped / on_topic_total, 4) if on_topic_total > 0 else 0.0

        pii_rep = pii_scan.scan_target(base / "v4" / "gold")
        guardrail_ok = pii_rep["total_findings"] == 0

        if not guardrail_ok:
            decision = "rollback"
            reason = "Guardrail failed: PII detected"
        elif false_drop_rate > 0.02:
            decision = "rollback"
            reason = f"Rejected: dropped {false_drop_rate*100:.1f}% of on_topic rows (>2.0% limit)"
        elif removed < 20:
            decision = "inconclusive"
            reason = f"Inconclusive: only {removed} rows removed (<20 minimum)"
        elif precision < 0.90:
            decision = "rollback"
            reason = f"Rejected: precision {precision:.3f} < 0.90"
        else:
            decision = "adopt"
            reason = f"Adopted: precision={precision:.3f} >=0.90, false_drop={false_drop_rate*100:.1f}% <=2.0%"

    exp_rec = {
        "exp_id": exp_id,
        "timestamp": datetime.datetime.now(datetime.timezone.utc).isoformat(),
        "hypothesis": hypothesis,
        "component": "miner_filter",
        "change_paths": ["tools/v4/settings/filter_cards.json"],
        "target_metric": "noise_recall_gold",
        "expected_delta": "+0.05",
        "guardrails": {"pii_findings": 0, "max_on_topic_drop": 0.02},
        "offline_result": {
            "dataset_size": len(dataset),
            "removed": removed,
            "tp_noise": tp,
            "fp_on_topic": fp,
            "precision": precision,
            "false_drop_rate": false_drop_rate,
        },
        "canary_result": "offline_replay_only",
        "decision": decision,
        "reason": reason,
        "evaluator_version": evaluate.EVAL_VERSION,
        "lesson_id": f"LES-{exp_id}",
    }

    # Persist to v4/experiments.json
    exp_path = base / "v4" / "experiments.json"
    exp_doc = json.loads(exp_path.read_text(encoding="utf-8")) if exp_path.exists() else {"schema_version": "1.0", "experiments": []}
    exp_doc["experiments"] = [e for e in exp_doc.get("experiments", []) if e["exp_id"] != exp_id] + [exp_rec]
    ledger.atomic_write_json(exp_path, exp_doc)

    # Update filter_cards.json if adopted
    if decision == "adopt" and filter_id:
        fc_path = base / "tools" / "v4" / "settings" / "filter_cards.json"
        fc_doc = json.loads(fc_path.read_text(encoding="utf-8")) if fc_path.exists() else {"schema_version": "1.0", "filters": []}
        fc_doc["filters"] = [f for f in fc_doc.get("filters", []) if f["id"] != filter_id] + [{
            "id": filter_id,
            "description": filter_desc or hypothesis,
            "experiment_id": exp_id,
            "precision_on_gold": precision,
            "false_drop_rate": false_drop_rate,
            "active": True,
        }]
        ledger.atomic_write_json(fc_path, fc_doc)

    # Write corresponding lesson to v4/lessons.json & v4/lessons.md (never cite holdout gold IDs!)
    les_path = base / "v4" / "lessons.json"
    les_doc = json.loads(les_path.read_text(encoding="utf-8")) if les_path.exists() else {"schema_version": "1.0", "lessons": []}
    les_rec = {
        "lesson_id": f"LES-{exp_id}",
        "tags": ["miner", "filter"],
        "failure": hypothesis if decision == "rollback" else f"Noise pattern addressed by {exp_id}",
        "example_ids": [],  # never include gold holdout IDs
        "detection": reason,
        "fix": filter_desc or hypothesis,
        "status": "active" if decision == "adopt" else "retired",
        "proven_by": exp_id,
    }
    les_doc["lessons"] = [l for l in les_doc.get("lessons", []) if l["lesson_id"] != les_rec["lesson_id"]] + [les_rec]
    ledger.atomic_write_json(les_path, les_doc)
    render_lessons_md(les_doc["lessons"], base / "v4" / "lessons.md")
    return exp_rec
