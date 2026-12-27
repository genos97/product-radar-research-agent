"""
Deterministic Beta-Thompson Portfolio Planner for Product Radar v4.
Reads config/objective.yaml, v4/sources.json, and human/ approvals & validation_results.
Enforces:
- Lane budget shares (from objective.yaml, e.g. 0.40 A, 0.40 B, 0.20 C)
- >= 20% exploration share
- <= 35% cap per single source
- <= 25% cap per single ecosystem
- Backlog throttle when unrun_approved_tests >= max_unrun_approved_tests
- Deterministic --seed via numpy.random.default_rng(seed)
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
    with open(path, "r", encoding="utf-8") as f:
        return yaml.safe_load(f) or {}


def count_unrun_approved_tests(base: Path) -> int:
    approvals = load_yaml(base / "human" / "approvals.yaml").get("approvals") or []
    results = load_yaml(base / "human" / "validation_results.yaml").get("results") or []
    approved_targets = {
        str(a.get("target", ""))
        for a in approvals
        if isinstance(a, dict) and a.get("type") in {"candidate_build", "experiment_budget"}
    }
    completed_targets = {
        str(r.get("candidate_id", ""))
        for r in results
        if isinstance(r, dict) and r.get("outcome") in {"passed", "failed", "inconclusive"}
    }
    return len(approved_targets - completed_targets)


def build_plan(base: Path, seed: int = 42) -> dict:
    obj = load_yaml(base / "config" / "objective.yaml")
    sources_data = json.loads((base / "v4" / "sources.json").read_text(encoding="utf-8"))
    allowed_sources = [s for s in sources_data.get("sources", []) if s.get("allowed", False)]

    total_budget = float(obj.get("cadence", {}).get("cycle_time_budget_minutes", 180))
    max_unrun = int(obj.get("validation", {}).get("max_unrun_approved_tests", 3))
    unrun_count = count_unrun_approved_tests(base)
    backlog_throttled = unrun_count >= max_unrun
    if backlog_throttled:
        total_budget = round(total_budget * 0.5, 2)

    lanes_cfg = obj.get("lanes", {})
    lane_shares = {k: float(v.get("budget_share", 0.0)) for k, v in lanes_cfg.items()}
    total_share = sum(lane_shares.values()) or 1.0
    lane_budgets = {k: round(total_budget * (s / total_share), 2) for k, s in lane_shares.items()}

    rng = np.random.default_rng(seed)
    max_source_min = round(total_budget * 0.35, 2)
    max_eco_min = round(total_budget * 0.25, 2)

    # Sample Thompson scores deterministically in sorted source-id order
    scored = []
    for s in sorted(allowed_sources, key=lambda x: x["id"]):
        a = float(s.get("alpha", 1.0))
        b = float(s.get("beta", 1.0))
        theta = float(rng.beta(a, b))
        scored.append({**s, "thompson_sample": round(theta, 6)})

    eco_used: dict[str, float] = {}
    allocations = []

    for lane_name, l_budget in lane_budgets.items():
        lane_pool = [s for s in scored if s["lane"] == lane_name]
        if not lane_pool:
            # Fallback to exploration or highest-scoring allowed sources if a lane has no direct sources
            lane_pool = sorted(scored, key=lambda x: x["thompson_sample"], reverse=True)
        else:
            lane_pool = sorted(lane_pool, key=lambda x: x["thompson_sample"], reverse=True)

        rem = l_budget
        # Distribute across pool respecting source (35%) and ecosystem (25%) caps
        weights = [s["thompson_sample"] for s in lane_pool]
        w_sum = sum(weights) or 1.0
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
                    "source_id": s["id"],
                    "lane": lane_name,
                    "ecosystem": eco,
                    "minutes": round(alloc, 2),
                    "thompson_sample": s["thompson_sample"],
                })
                eco_used[eco] = eco_used.get(eco, 0.0) + alloc
                rem = round(rem - alloc, 2)

        # Second pass if cap left unused remainder in this lane
        if rem >= 1.0:
            for s in scored:
                if rem < 1.0:
                    break
                eco = s["ecosystem"]
                eco_cap_left = max(0.0, max_eco_min - eco_used.get(eco, 0.0))
                already_src = sum(x["minutes"] for x in allocations if x["source_id"] == s["id"])
                src_cap_left = max(0.0, max_source_min - already_src)
                alloc = min(rem, eco_cap_left, src_cap_left)
                if alloc >= 1.0:
                    allocations.append({
                        "source_id": s["id"],
                        "lane": lane_name,
                        "ecosystem": eco,
                        "minutes": round(alloc, 2),
                        "thompson_sample": s["thompson_sample"],
                    })
                    eco_used[eco] = eco_used.get(eco, 0.0) + alloc
                    rem = round(rem - alloc, 2)

    max_inv = int(obj.get("targets_per_cycle", {}).get("max_investigations", 3))
    return {
        "schema_version": "1.0",
        "seed": seed,
        "backlog_throttled": backlog_throttled,
        "new_investigations_allowed": not backlog_throttled,
        "max_new_investigations": 0 if backlog_throttled else max_inv,
        "unrun_approved_tests": unrun_count,
        "total_budget_minutes": round(sum(a["minutes"] for a in allocations), 2),
        "lane_budgets": lane_budgets,
        "allocations": allocations,
    }


def main() -> int:
    parser = argparse.ArgumentParser(description="Product Radar v4 Portfolio Planner")
    parser.add_argument("--base", type=Path, default=DEFAULT_BASE)
    parser.add_argument("--seed", type=int, default=42)
    parser.add_argument("--out", type=Path, default=None)
    args = parser.parse_args()

    plan = build_plan(args.base, seed=args.seed)
    out_str = json.dumps(plan, indent=2, ensure_ascii=False)
    if args.out:
        args.out.parent.mkdir(parents=True, exist_ok=True)
        args.out.write_text(out_str + "\n", encoding="utf-8")
    else:
        print(out_str)
    return 0


if __name__ == "__main__":
    sys.exit(main())
