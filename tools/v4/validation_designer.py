"""
Validation Designer (F10) for Product Radar v4 (§5.6).
Designs cheapest honest real-world validation kits for top RANKED candidates
(or draft_pending_rank kits for top PARKED candidates if <3 RANKED).
Never writes to human/approvals.yaml or human/validation_results.yaml.
"""

import json
import sys
from pathlib import Path
import yaml

sys.path.insert(0, str(Path(__file__).resolve().parent))
import ledger  # noqa: E402


def run_f10(base: Path, run_id: str, staged_dir: Path) -> dict:
    obj = yaml.safe_load((base / "config" / "objective.yaml").read_text(encoding="utf-8"))
    val_cfg = obj["validation"]
    test_types = val_cfg["test_types"]
    max_hours = float(val_cfg.get("human_test_hours_per_week", 2))

    cands = list(ledger.read_latest_by_id(base / "v4" / "candidates.jsonl", id_field="cand_id").values())
    ranked = sorted([c for c in cands if c.get("state") == "RANKED"], key=lambda x: float(x.get("rank_rating", 1500)), reverse=True)
    parked = sorted([c for c in cands if c.get("state") == "PARKED"], key=lambda x: int(x.get("independent_signals", 0)), reverse=True)

    targets = [(c, False) for c in ranked[:3]]
    if len(targets) < 3:
        for c in parked[: 3 - len(targets)]:
            targets.append((c, True))

    kits_dir = base / "experiments" / "validation_kits"
    kits_dir.mkdir(parents=True, exist_ok=True)
    tests_out = []

    for idx, (c, is_draft) in enumerate(targets, start=1):
        cid = c["cand_id"]
        # Pick north-star paid_pilot for B2B or paid_preorder for consumer/SMB
        t_type = "paid_preorder" if c.get("lane") == "B_india_consumer_smb" else "paid_pilot"
        spec = test_types[t_type]
        test_id = f"TEST-{run_id.replace('run_', '')}-{idx:02d}"
        rec = {
            "id": test_id,
            "rev": 1,
            "test_id": test_id,
            "cand_id": cid,
            "title": c.get("title", cid),
            "type": t_type,
            "north_star": bool(spec["north_star"]),
            "threshold": spec["min"],
            "sample_size": 20,
            "cost_cap_inr": 2500,
            "human_hours": min(1.5, max_hours),
            "on_fail": "PARKED" if is_draft else "KILLED",
            "belief_update_rule": f"pass: {cid}-B2 p -> >=0.80; fail: {cid}-B2 p -> <=0.20",
            "human_approved": False,
            "draft_pending_rank": is_draft,
            "created_at": ledger.utc_now(),
        }
        tests_out.append(rec)

        kit_md = f"""# Validation Kit: {test_id} — {c.get('title', cid)}
- **Candidate:** `{cid}` (`{c.get('state')}`, draft_pending_rank={is_draft})
- **Test Type:** `{t_type}` (`north_star={spec['north_star']}`)
- **Pre-registered Pass Threshold:** {spec['min']}
- **Cost Cap:** ₹2,500 (<= ₹5,000 limit) | **Human Time:** {rec['human_hours']}h (<= {max_hours}h/week)
- **On Fail:** `{rec['on_fail']}` | **Belief Update:** `{rec['belief_update_rule']}`
- **Approval Status:** `human_approved: false` (awaiting human entry in `human/approvals.yaml`)

## Honesty Rules (§5.6)
- State plainly on the landing/outreach page that the product is pre-launch.
- Never keep money without delivering or refunding.
- Record only aggregate counts and revenue in `human/validation_results.yaml` (zero PII).

## Outreach / Landing Outline
1. **Headline:** Solve `{c.get('title', cid)}` for {c.get('who_pays', 'target buyers')} without manual spreadsheets.
2. **Offer:** 14-day concierge/paid pilot at stated price, 100% refundable if it does not save time/money.
3. **Metrics to record:** `contacts_reached`, `conversions`, `revenue_inr_or_usd`, `outcome`.
"""
        (kits_dir / f"{test_id}.md").write_text(kit_md, encoding="utf-8")

    if tests_out:
        ledger.stage_and_commit_jsonl(base / "v4" / "validation_tests.jsonl", tests_out, staged_dir, id_field="id")
    return {"kits_generated": len(tests_out), "test_ids": [t["test_id"] for t in tests_out]}
