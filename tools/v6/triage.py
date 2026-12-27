"""
Dynamic lane-aware Candidate Triage (F5) for Product Radar v5.
Reads config/v6_objective.yaml.
"""

import json
import sys
from pathlib import Path
import yaml


def load_objective(base: Path) -> dict:
    return yaml.safe_load((base / "config" / "v6_objective.yaml").read_text(encoding="utf-8"))


def resolve_weights(obj: dict, lane_cfg: dict) -> dict[str, int]:
    w = lane_cfg.get("scorecard_weights", "v3_default")
    return obj["scorecard_presets"][w] if isinstance(w, str) else w


def triage_candidate(cand: dict, obj: dict) -> dict:
    reasons = []
    limits = obj["hard_limits"]
    targets = obj["targets_per_cycle"]
    gates = obj.get("v5_quality_gates", {})
    lane_name = cand.get("lane", "A_indie_b2b")
    lane_cfg = obj["lanes"].get(lane_name, obj["lanes"]["A_indie_b2b"])

    if cand.get("team_size", 1) > limits["max_team"]:
        reasons.append(f"exceeds_max_team:{cand.get('team_size')}>{limits['max_team']}")
    if cand.get("mvp_weeks", 4) > limits["first_version_weeks"]:
        reasons.append(f"exceeds_mvp_weeks:{cand.get('mvp_weeks')}>{limits['first_version_weeks']}")
    if limits.get("no_regulated_licence_needed") and cand.get("requires_regulated_licence", False):
        reasons.append("requires_regulated_licence")
    if float(cand.get("cluster_purity", 1.0)) < float(gates.get("lead_min_cluster_purity", 0.70)):
        reasons.append(f"low_cluster_purity:{cand.get('cluster_purity')}")

    if cand.get("independent_signals", 0) < targets["min_independent_signals_per_investigated_candidate"]:
        reasons.append("thin_signals")
    if cand.get("distinct_groups", 0) < targets["min_groups_per_investigated_candidate"]:
        reasons.append("thin_groups")
    if cand.get("distinct_sources", 0) < targets["min_sources_per_investigated_candidate"]:
        reasons.append("thin_sources")

    weights = resolve_weights(obj, lane_cfg)
    raw_scores = cand.get("scores", {})
    total_w = sum(weights.values()) or 1
    score_100 = round(sum((float(raw_scores.get(d, 5.0)) / 10.0) * w for d, w in weights.items()) / total_w * 100.0, 2)
    verdict = "TRIAGED" if len(reasons) == 0 and score_100 >= 60.0 else "REJECTED"
    return {"candidate_id": cand.get("candidate_id", "UNKNOWN"), "lane": lane_name, "verdict": verdict, "score_100": score_100, "reasons": reasons}
