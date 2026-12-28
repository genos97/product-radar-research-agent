"""
Method-Rewarded Beta-Thompson Portfolio Planner (F1) for Product Radar v8.
- Samples over (mode x source) cells, budgeted by buyer_budget_shares (NOT geography).
- Method-level rewards (+1 STAIR-STEP, +3 RANKED, +5 owner rating 4-5, +10 passing test; row counts = 0).
- Working 14-day reality throttle: pauses new investigations if any RANKED thesis sits >14d untested.
"""

import argparse
import datetime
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


def check_14day_reality_throttle(base: Path, throttle_days: int = 14) -> tuple[bool, list[str]]:
    theses_p = base / "v8" / "theses" / "theses.jsonl"
    if not theses_p.exists():
        return False, []
    results = load_yaml(base / "human" / "validation_results.yaml").get("results") or []
    approvals = load_yaml(base / "human" / "approvals.yaml").get("approvals") or []
    started = {str(r.get("candidate_id", "")) for r in results if isinstance(r, dict)} | {str(a.get("target", "")) for a in approvals if isinstance(a, dict)}

    now = datetime.datetime.now(datetime.timezone.utc)
    overdue = []
    latest = {}
    for line in theses_p.read_text(encoding="utf-8").splitlines():
        if line.strip():
            d = json.loads(line)
            latest[d["thesis_id"]] = d
    for tid, t in latest.items():
        if t.get("state") != "RANKED" or tid in started:
            continue
        ts = t.get("ranked_at") or t.get("created_at")
        if ts:
            try:
                dt = datetime.datetime.fromisoformat(str(ts).replace("Z", "+00:00"))
                if (now - dt).days >= throttle_days:
                    overdue.append(tid)
            except Exception:
                pass
    return len(overdue) > 0, overdue


def build_plan(base: Path, seed: int = 501) -> dict:
    obj = load_yaml(base / "config" / "v8_objective.yaml")
    sources = json.loads((base / "v8" / "sources.json").read_text(encoding="utf-8")).get("sources", [])
    allowed = [s for s in sources if s.get("allowed", False) and s.get("mode") != "M5"]

    total_budget = float(obj.get("cadence", {}).get("cycle_time_budget_minutes", 180))
    throttle_days = int(obj.get("validation", {}).get("reality_throttle_days", 14))
    throttled, overdue_ids = check_14day_reality_throttle(base, throttle_days=throttle_days)
    if throttled:
        total_budget = round(total_budget * 0.5, 2)

    shares = obj.get("buyer_budget_shares") or {"business_smb": 0.35, "prosumer_creator": 0.35, "consumer_viral_freemium": 0.30}
    total_sh = sum(float(v) for v in shares.values()) or 1.0
    buyer_budgets = {k: round(total_budget * (float(v) / total_sh), 2) for k, v in shares.items()}

    rng = np.random.default_rng(seed)
    max_src = round(total_budget * 0.35, 2)
    scored = []
    for s in sorted(allowed, key=lambda x: x["id"]):
        theta = float(rng.beta(float(s.get("alpha", 1.0)), float(s.get("beta", 1.0))))
        scored.append({**s, "thompson_sample": round(theta, 6)})

    allocations = []
    for btype, b_budget in buyer_budgets.items():
        pool = sorted([s for s in scored if s.get("buyer_type") == btype], key=lambda x: x["thompson_sample"], reverse=True)
        if not pool:
            pool = sorted(scored, key=lambda x: x["thompson_sample"], reverse=True)
        rem = b_budget
        w_sum = sum(s["thompson_sample"] for s in pool) or 1.0
        for s in pool:
            if rem <= 0.01:
                break
            already = sum(a["minutes"] for a in allocations if a["source_id"] == s["id"])
            alloc = min(rem, round(b_budget * (s["thompson_sample"] / w_sum), 2), max(0.0, max_src - already))
            if alloc >= 1.0:
                allocations.append({"source_id": s["id"], "mode": s.get("mode"), "buyer_type": btype, "minutes": round(alloc, 2), "thompson_sample": s["thompson_sample"]})
                rem = round(rem - alloc, 2)

    return {
        "schema_version": "4.0",
        "seed": seed,
        "reality_throttled": throttled,
        "overdue_ranked_theses": overdue_ids,
        "new_investigations_allowed": not throttled,
        "total_budget_minutes": round(sum(a["minutes"] for a in allocations), 2),
        "buyer_budgets": buyer_budgets,
        "allocations": allocations,
    }


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--base", type=Path, default=DEFAULT_BASE)
    ap.add_argument("--seed", type=int, default=501)
    args = ap.parse_args()
    print(json.dumps(build_plan(args.base, seed=args.seed), indent=2))
    return 0


if __name__ == "__main__":
    sys.exit(main())
