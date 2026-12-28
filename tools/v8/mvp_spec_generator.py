"""
Post-RANKED MVP Spec Generator (F10b) for Product Radar v8.
Generates scoped 2-week 1-feature MVP specs ONLY for RANKED candidates,
with mandatory BUILD_GATE requiring a passing north_star validation outcome.
"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import ledger  # noqa: E402
import v8_mandate  # noqa: E402


def generate_mvp_specs(base: Path, run_id: str) -> dict:
    cands = list(ledger.read_latest_by_id(base / "v8" / "candidates.jsonl", id_field="cand_id").values())
    ranked = sorted([c for c in cands if c.get("state") == "RANKED"], key=lambda x: float(x.get("rank_rating", 1500)), reverse=True)
    ev_map = ledger.read_latest_by_id(base / "v8" / "evidence.jsonl", id_field="id")

    specs_dir = base / "experiments" / "v8_mvp_specs"
    specs_dir.mkdir(parents=True, exist_ok=True)
    generated = []

    for c in ranked:
        cid = c["cand_id"]
        evs = [ev_map[eid] for eid in (c.get("evidence_ids") or []) if eid in ev_map]
        comm_evs = [e for e in evs if e.get("money", {}).get("type", "none") != "none" and e.get("source_id") in v8_mandate.COMMERCIAL_MONEY_SOURCES]
        quotes_md = "\n".join(f"- `{e['source_id']}` (`{e['money']['type']}`): \"{e['quote'][:180]}\" ([{e['id']}]({e['url']}))" for e in comm_evs[:5])
        billing = "UPI AutoPay / Razorpay (₹199–₹999/mo)" if c.get("lane") == "B_india_consumer_smb" else "Paddle / Polar.sh ($29–$79/mo)"

        spec_path = specs_dir / f"{cid}_mvp_spec.md"
        spec_md = f"""# V6 Post-RANKED MVP Spec: {cid} — {c.get('title', cid)}

{v8_mandate.ANTI_FAILURE_HIGHLIGHT}

## BUILD_GATE (Mandatory)
- **Status:** `LOCKED_PENDING_VALIDATION` — Do NOT write production application code until a `north_star: true` test (`paid_pilot` / `paid_preorder`) records `outcome: passed` in `human/validation_results.yaml`.

## 1. ICP & Verified Commercial Spend Evidence
- **Lane:** `{c.get('lane')}` | **Elo:** `{c.get('rank_rating')}` | **Purity:** `{c.get('cluster_purity')}`
- **Target Buyer:** {c.get('who_pays')}
{quotes_md}

## 2. 2-Week, 1-Feature MVP Scope
- **Core Wedge:** Automated read-only audit + discrepancy/cost-leak alert for `{c.get('title', cid)}` (no bloated dashboard; single actionable report + webhook/CSV export).
- **Tech Stack:** Next.js / FastAPI lightweight worker + {billing}.

## 3. Pre-Launch Validation Landing Copy
- **Headline:** Stop losing money on `{c.get('title', cid)}` — 5-minute automated check.
- **Offer:** 14-day paid concierge pilot (100% refundable if it doesn't save more than its fee).
"""
        spec_path.write_text(spec_md, encoding="utf-8")
        generated.append(str(spec_path))

    return {"mvp_specs_generated": len(generated), "paths": generated}
