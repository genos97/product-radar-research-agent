"""
Thesis-Level Evaluator (EVAL_VERSION 5.0) for Product Radar v8 (LOCKED).
Measures thesis & discovery quality (owner_agreement, novelty_mean, archive_coverage,
unmatched_share, ceiling_mix, multi_mode_lead_rate) while keeping row hygiene as guardrails.
"""

import argparse
import csv
import datetime
import json
import sys
from collections import Counter
from pathlib import Path
import yaml

EVAL_VERSION = "5.0"
DEFAULT_BASE = Path(r"c:\Users\vk7mm\Grind\startup-research")


def compute_owner_agreement(theses: list[dict], taste_files: list[Path]) -> float | None:
    ratings: dict[str, int] = {}
    for tf in taste_files:
        if tf.exists():
            doc = yaml.safe_load(tf.read_text(encoding="utf-8")) or {}
            for item in (doc.get("ratings") or []):
                if isinstance(item, dict) and item.get("id") and item.get("rating") is not None:
                    ratings[str(item["id"])] = int(item["rating"])
    if not ratings:
        return None
    pairs = []
    for t in theses:
        tid = t.get("thesis_id")
        if tid in ratings:
            pairs.append((float(t.get("multiplicative_score", 0.0)), float(ratings[tid])))
    if len(pairs) < 2:
        return None
    # Pairwise rank concordance (Kendall-tau-like agreement in [0, 1])
    concordant = total = 0
    for i in range(len(pairs)):
        for j in range(i + 1, len(pairs)):
            s1, r1 = pairs[i]
            s2, r2 = pairs[j]
            if r1 == r2:
                continue
            total += 1
            if (s1 > s2 and r1 > r2) or (s1 < s2 and r1 < r2):
                concordant += 1
    return round(concordant / total, 4) if total else 1.0


def evaluate_v8(base: Path, write_tsv: Path | None = None) -> dict:
    theses_p = base / "v8" / "theses" / "theses.jsonl"
    clusters_p = base / "v8" / "clusters" / "clusters.jsonl"
    archive_p = base / "v8" / "archive" / "map_elites.json"
    ev_p = base / "v8" / "evidence.jsonl"

    theses = []
    if theses_p.exists():
        m = {}
        for l in theses_p.read_text(encoding="utf-8").splitlines():
            if l.strip():
                d = json.loads(l)
                m[d["thesis_id"]] = d
        theses = list(m.values())

    clusters = []
    if clusters_p.exists():
        cm = {}
        for l in clusters_p.read_text(encoding="utf-8").splitlines():
            if l.strip():
                d = json.loads(l)
                cm[d["cluster_id"]] = d
        clusters = list(cm.values())

    archive_cells = 0
    if archive_p.exists():
        archive_cells = int(json.loads(archive_p.read_text(encoding="utf-8")).get("cells_filled", 0))

    n_evs = 0
    if ev_p.exists():
        n_evs = sum(1 for l in ev_p.read_text(encoding="utf-8").splitlines() if l.strip())

    leads = [c for c in clusters if c.get("state") == "LEAD"]
    novelty_mean = round(sum(float(c.get("novelty_score", 0.0)) for c in clusters) / max(1, len(clusters)), 4) if clusters else 0.0
    multi_mode_rate = round(len(leads) / max(1, len(clusters)), 4) if clusters else 0.0

    attached = set()
    for c in clusters:
        attached.update(c.get("evidence_ids") or [])
    unmatched_share = round(1.0 - (len(attached) / max(1, n_evs)), 4) if n_evs else 1.0

    ceil_counts = Counter(t.get("ceiling_class", "unknown") for t in theses)
    taste_files = sorted((base / "human").glob("taste_*.yaml"))
    owner_agr = compute_owner_agreement(theses, taste_files)

    metrics = {
        "eval_version": EVAL_VERSION,
        "n_evidence": n_evs,
        "n_clusters": len(clusters),
        "n_leads": len(leads),
        "n_theses": len(theses),
        "ranked": sum(1 for t in theses if t.get("state") == "RANKED"),
        "stair_step": sum(1 for t in theses if t.get("state") == "STAIR-STEP"),
        "parked": sum(1 for t in theses if t.get("state") == "PARKED"),
        "killed": sum(1 for t in theses if t.get("state") == "KILLED"),
        "novelty_mean": novelty_mean,
        "multi_mode_lead_rate": multi_mode_rate,
        "archive_cells": archive_cells,
        "unmatched_share": unmatched_share,
        "ceiling_mix": dict(ceil_counts),
        "owner_agreement": owner_agr,
    }

    if write_tsv:
        write_tsv.parent.mkdir(parents=True, exist_ok=True)
        exists = write_tsv.exists()
        with open(write_tsv, "a", encoding="utf-8", newline="") as f:
            cols = ["timestamp", "eval_version", "n_evidence", "n_clusters", "n_theses", "ranked", "stair_step", "novelty_mean", "archive_cells", "unmatched_share", "owner_agreement"]
            w = csv.DictWriter(f, fieldnames=cols, delimiter="\t")
            if not exists:
                w.writeheader()
            w.writerow({
                "timestamp": datetime.datetime.now(datetime.timezone.utc).isoformat(),
                "eval_version": EVAL_VERSION,
                "n_evidence": n_evs, "n_clusters": len(clusters), "n_theses": len(theses),
                "ranked": metrics["ranked"], "stair_step": metrics["stair_step"],
                "novelty_mean": novelty_mean, "archive_cells": archive_cells,
                "unmatched_share": unmatched_share, "owner_agreement": owner_agr if owner_agr is not None else "NA",
            })
    return metrics


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--base", type=Path, default=DEFAULT_BASE)
    args = ap.parse_args()
    print(json.dumps(evaluate_v8(args.base), indent=2))
