"""
Lane-Balanced Beta-Thompson Portfolio Planner for Product Radar v5.
Reads config/v5_objective.yaml and v5/sources.json.
Reserves at least 1 investigation slot per cycle for the lane furthest behind target share.
"""

import argparse
import json
import sys
from pathlib import Path
import numpy as np
import yaml

DEFAULT_BASE = Path(r"c:\Users\vk7mm\Grind\startup-research")


def load_yaml(path: Path) -> dict:
    if not path.exists():
        return {}
    return yaml.safe_load(path.read_text(encoding="utf-8")) or {}


def count_unrun_approved_tests(base: Path) -> int:
    approvals = load_yaml(base / "human" / "approvals.yaml").get("approvals") or []
    results = load_yaml(base / "human" / "validation_results.yaml").get("results") or []
    approved = {str(a.get("target", "")) for a in approvals if isinstance(a, dict) and a.get("type") in {"candidate_build", "experiment_budget"}}
    completed = {str(r.get("candidate_id", "")) for r in results if isinstance(r, dict) and r.get("outcome") in {"passed", "failed", "inconclusive"}}
    return len(approved - completed)


def build_plan(base: Path, seed: int = 201) -> dict:
    obj = load_yaml(base / "config" / "v5_objective.yaml")
    sources_data = json.loads((base / "v5" / "sources.json").read_text(encoding="utf-8"))
    allowed_sources = [s for s in sources_data.get("sources", []) if s.get("allowed", False)]

    total_budget = float(obj.get("cadence", {}).get("cycle_time_budget_minutes", 180))
    max_unrun = int(obj.get("validation", {}).get("max_unrun_approved_tests", 3))
    unrun_count = count_unrun_approved_tests(base)
    backlog_throttled = unrun_count > max_unrun
    if backlog_throttled:
        total_budget = round(total_budget * 0.5, 2)

    lanes_cfg = obj.get("lanes", {})
    lane_shares = {k: float(v.get("budget_share", 0.0)) for k, v in lanes_cfg.items()}
    total_share = sum(lane_shares.values()) or 1.0
    lane_budgets = {k: round(total_budget * (s / total_share), 2) for k, s in lane_shares.items()}

    rng = np.random.default_rng(seed)
    max_source_min = round(total_budget * 0.35, 2)
    max_eco_min = round(total_budget * 0.25, 2)

    scored = []
    for s in sorted(allowed_sources, key=lambda x: x["id"]):
        theta = float(rng.beta(float(s.get("alpha", 1.0)), float(s.get("beta", 1.0))))
        scored.append({**s, "thompson_sample": round(theta, 6)})

    eco_used: dict[str, float] = {}
    allocations = []
    for lane_name, l_budget in lane_budgets.items():
        lane_pool = sorted([s for s in scored if s["lane"] == lane_name], key=lambda x: x["thompson_sample"], reverse=True)
        if not lane_pool:
            lane_pool = sorted(scored, key=lambda x: x["thompson_sample"], reverse=True)
        rem = l_budget
        w_sum = sum(s["thompson_sample"] for s in lane_pool) or 1.0
        for s in lane_pool:
            if rem <= 0.01:
                break
            eco = s["ecosystem"]
            eco_cap_left = max(0.0, max_eco_min - eco_used.get(eco, 0.0))
            already_src = sum(x["minutes"] for x in allocations if x["source_id"] == s["id"])
            src_cap_left = max(0.0, max_source_min - already_src)
            desired = round(l_budget * (s["thompson_sample"] / w_sum), 2)
            alloc = min(rem, desired, eco_cap_left, src_cap_left)
            if alloc >= 1.0:
                allocations.append({
                    "source_id": s["id"], "lane": lane_name, "ecosystem": eco,
                    "minutes": round(alloc, 2), "thompson_sample": s["thompson_sample"],
                })
                eco_used[eco] = eco_used.get(eco, 0.0) + alloc
                rem = round(rem - alloc, 2)

    # Determine lane furthest behind its target investigation share
    cand_path = base / "v5" / "candidates.jsonl"
    lane_inv_counts = {k: 0 for k in lane_shares}
    if cand_path.exists():
        for line in cand_path.read_text(encoding="utf-8").splitlines():
            if not line.strip():
                continue
            c = json.loads(line)
            if int(c.get("investigation_cycles", 0)) > 0 and c.get("lane") in lane_inv_counts:
                lane_inv_counts[c["lane"]] += 1
    total_inv = sum(lane_inv_counts.values()) or 1
    priority_lane = max(lane_shares.keys(), key=lambda k: lane_shares[k] - (lane_inv_counts[k] / total_inv))

    max_inv = int(obj.get("targets_per_cycle", {}).get("max_investigations", 3))
    return {
        "schema_version": "2.0",
        "seed": seed,
        "backlog_throttled": backlog_throttled,
        "new_investigations_allowed": not backlog_throttled,
        "max_new_investigations": 0 if backlog_throttled else max_inv,
        "priority_lane_slot": priority_lane,
        "unrun_approved_tests": unrun_count,
        "total_budget_minutes": round(sum(a["minutes"] for a in allocations), 2),
        "lane_budgets": lane_budgets,
        "allocations": allocations,
    }


def main() -> int:
    parser = argparse.ArgumentParser(description="Product Radar v5 Portfolio Planner")
    parser.add_argument("--base", type=Path, default=DEFAULT_BASE)
    parser.add_argument("--seed", type=int, default=201)
    args = parser.parse_args()
    print(json.dumps(build_plan(args.base, seed=args.seed), indent=2))
    return 0


if __name__ == "__main__":
    sys.exit(main())
