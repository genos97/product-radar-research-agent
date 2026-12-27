"""
Dynamic lane-aware candidate triage for Product Radar v4.
Reads config/objective.yaml at runtime; never hardcodes lane weights or rules.
"""

import argparse
import json
import sys
from pathlib import Path
import yaml

DEFAULT_BASE = Path(r"c:\Users\vk7mm\Grind\startup-research")


def load_objective(base: Path) -> dict:
    with open(base / "config" / "objective.yaml", "r", encoding="utf-8") as f:
        return yaml.safe_load(f)


def resolve_weights(obj: dict, lane_cfg: dict) -> dict[str, int]:
    w = lane_cfg.get("scorecard_weights", "v3_default")
    if isinstance(w, str):
        return obj["scorecard_presets"][w]
    return w


def detect_lane(cand: dict, obj: dict) -> str:
    explicit = cand.get("lane")
    if explicit and explicit in obj["lanes"]:
        return explicit
    text = f"{cand.get('buyer', '')} {cand.get('billing', '')} {cand.get('region', '')} {cand.get('source_type', '')}".lower()
    if any(k in text for k in ("india", "upi", "razorpay", "kirana", "indian consumer", "bank sms")):
        return "B_india_consumer_smb"
    if any(k in text for k in ("b2b", "developer", "prosumer", "saas", "marketplace", "merchant-of-record", "paddle", "stripe")):
        return "A_indie_b2b"
    return "C_exploration"


def triage_candidate(cand: dict, obj: dict) -> dict:
    reasons = []
    limits = obj["hard_limits"]
    targets = obj["targets_per_cycle"]
    lane_name = detect_lane(cand, obj)
    lane_cfg = obj["lanes"][lane_name]

    # 1. Hard limits
    if cand.get("team_size", 1) > limits["max_team"]:
        reasons.append(f"exceeds_max_team:{cand.get('team_size')}>{limits['max_team']}")
    if cand.get("mvp_weeks", 4) > limits["first_version_weeks"]:
        reasons.append(f"exceeds_mvp_weeks:{cand.get('mvp_weeks')}>{limits['first_version_weeks']}")
    if limits.get("no_regulated_licence_needed") and cand.get("requires_regulated_licence", False):
        reasons.append("requires_regulated_licence")

    # 2. Consumer complaints rule check (Lane B allows it when accepts_consumer_complaints=true)
    if cand.get("is_consumer_complaint", False):
        if not lane_cfg.get("accepts_consumer_complaints", False):
            reasons.append(f"consumer_complaints_not_accepted_in_{lane_name}")

    # 3. Evidence depth thresholds
    n_sig = cand.get("independent_signals", 0)
    n_grp = cand.get("distinct_groups", 0)
    n_src = cand.get("distinct_sources", 0)
    if n_sig < targets["min_independent_signals_per_investigated_candidate"]:
        reasons.append(f"thin_signals:{n_sig}<{targets['min_independent_signals_per_investigated_candidate']}")
    if n_grp < targets["min_groups_per_investigated_candidate"]:
        reasons.append(f"thin_groups:{n_grp}<{targets['min_groups_per_investigated_candidate']}")
    if n_src < targets["min_sources_per_investigated_candidate"]:
        reasons.append(f"thin_sources:{n_src}<{targets['min_sources_per_investigated_candidate']}")

    # 4. Weighted score (0-100) using lane's scorecard_weights
    weights = resolve_weights(obj, lane_cfg)
    raw_scores = cand.get("scores", {})
    total_w = sum(weights.values())
    weighted = 0.0
    for dim, w in weights.items():
        val = float(raw_scores.get(dim, 5.0))  # 0..10 scale
        weighted += (val / 10.0) * w
    score_100 = round((weighted / total_w) * 100.0, 2) if total_w > 0 else 0.0

    verdict = "TRIAGED" if len(reasons) == 0 and score_100 >= 60.0 else "REJECTED"
    if len(reasons) == 0 and score_100 < 60.0:
        reasons.append(f"score_below_60:{score_100}")

    return {
        "candidate_id": cand.get("candidate_id", "UNKNOWN"),
        "lane": lane_name,
        "verdict": verdict,
        "score_100": score_100,
        "reasons": reasons,
    }


def main() -> int:
    parser = argparse.ArgumentParser(description="Product Radar v4 Candidate Triage")
    parser.add_argument("input_json", type=Path, help="JSON file with candidate dict or list of dicts")
    parser.add_argument("--base", type=Path, default=DEFAULT_BASE)
    args = parser.parse_args()

    obj = load_objective(args.base)
    data = json.loads(args.input_json.read_text(encoding="utf-8"))
    items = data if isinstance(data, list) else [data]
    results = [triage_candidate(c, obj) for c in items]
    print(json.dumps(results, indent=2))
    return 0


if __name__ == "__main__":
    sys.exit(main())
