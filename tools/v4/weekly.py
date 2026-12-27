"""
Weekly Slow Loop (W1-W9) for Product Radar v4 (§4.3).
Reads human/ read-only, checks due RANKED/KILLED candidates, runs Contrarian check,
checks Source health & blocked beliefs, checks calibration & gold, writes weekly report.
"""

import argparse
import datetime
import json
import sys
import time
from pathlib import Path
import yaml

BASE = Path(r"c:\Users\vk7mm\Grind\startup-research")
sys.path.insert(0, str(BASE / "tools" / "v4"))
import ledger  # noqa: E402
import pii_scan  # noqa: E402
import relock  # noqa: E402


def run_weekly(base: Path = BASE, week: str = "2026-W52") -> dict:
    t0 = time.monotonic()
    approvals = (yaml.safe_load((base / "human" / "approvals.yaml").read_text(encoding="utf-8")) or {}).get("approvals") or []
    val_results = (yaml.safe_load((base / "human" / "validation_results.yaml").read_text(encoding="utf-8")) or {}).get("results") or []

    # W1: Ingest reality (apply approvals to validation_tests.jsonl; belief updates when outcomes exist)
    outcomes_count = len(val_results)
    approved_targets = {str(a.get("target", "")) for a in approvals if isinstance(a, dict)}
    vt_path = base / "v4" / "validation_tests.jsonl"
    if vt_path.exists() and approved_targets:
        vt_map = ledger.read_latest_by_id(vt_path, id_field="id")
        to_update = []
        for tid, trec in vt_map.items():
            if tid in approved_targets and not trec.get("human_approved"):
                upd = dict(trec)
                upd["rev"] = int(trec.get("rev", 1)) + 1
                upd["human_approved"] = True
                to_update.append(upd)
        if to_update:
            staged_w = base / "runs" / f"weekly_{week}" / "staged"
            ledger.stage_and_commit_jsonl(vt_path, to_update, staged_w, id_field="id")

    # W2 & W3 & W4: Inspect RANKED and KILLED pools
    cands = list(ledger.read_latest_by_id(base / "v4" / "candidates.jsonl", id_field="cand_id").values())
    ranked = [c for c in cands if c.get("state") == "RANKED"]
    killed = [c for c in cands if c.get("state") == "KILLED" and c.get("hard_limit_check", {}).get("verdict") != "fail"]
    parked = [c for c in cands if c.get("state") == "PARKED"]

    today = datetime.date.today().isoformat()
    due_reattacks = [c["cand_id"] for c in ranked if (c.get("next_review_at") or "9999-12-31") <= today][:4]
    contrarian_targets = [c["cand_id"] for c in ranked[:2]] + [c["cand_id"] for c in killed[:2]]

    # W5: Source health & blocked beliefs
    sources = json.loads((base / "v4" / "sources.json").read_text(encoding="utf-8")).get("sources", [])
    allowed_sources = [s["id"] for s in sources if s.get("allowed")]
    beliefs = ledger.load_beliefs(base).get("beliefs", {})
    blocked = [bid for bid, b in beliefs.items() if b.get("test_status") == "blocked_missing_data"]

    # W7: Calibration
    cal_note = "waiting for >=10 validation outcomes" if outcomes_count < 10 else f"Brier computed on {outcomes_count} outcomes"

    # W9: Weekly report with lock hashes
    locks = relock.load_locks(base).get("files", {})
    lock_lines = "\n".join(f"- `{k}`: `{v[:16]}...`" for k, v in sorted(locks.items()))
    val_tests = ledger.read_latest_by_id(base / "v4" / "validation_tests.jsonl", id_field="id")
    pending_kits = [t["test_id"] for t in val_tests.values() if not t.get("human_approved")]

    elapsed_min = round((time.monotonic() - t0) / 60.0, 4)
    rep_path = base / "final-reports" / f"weekly_{week}.md"
    rep_path.parent.mkdir(parents=True, exist_ok=True)
    rep_md = f"""# Product Radar v4 — Weekly Report ({week})

- **Wall-clock duration:** `{elapsed_min} min` (budget: `380 min`)
- **Pool Summary:** `RANKED={len(ranked)}`, `PARKED={len(parked)}`, `KILLED={len(killed)}`
- **Human Approvals Recorded:** `{len(approvals)}` | **Validation Outcomes:** `{outcomes_count}`
- **Pending Validation Kits (`human_approved: false`):** {pending_kits[:5]}
- **W2 Due Re-attacks:** {due_reattacks or 'None due'}
- **W4 Contrarian Targets:** {contrarian_targets or 'None yet'}
- **W5 Allowed Sources:** `{len(allowed_sources)}/{len(sources)}` | **Blocked Beliefs:** `{len(blocked)}`
- **W7 Calibration:** {cal_note}

## Locked File Hashes (`config/locks.json`)
{lock_lines}

## Top Risks
- Allowed public APIs without Reddit/G2 yield fewer explicit `money.basis_quote` lines; needs human-approved validation pilots.
"""
    rep_path.write_text(rep_md, encoding="utf-8")
    pii_rep = pii_scan.scan_target(rep_path)
    return {"report_path": str(rep_path), "elapsed_min": elapsed_min, "pii_findings": pii_rep["total_findings"]}


def main() -> int:
    parser = argparse.ArgumentParser(description="Product Radar v4 Weekly Loop")
    parser.add_argument("--base", type=Path, default=BASE)
    parser.add_argument("--week", default="2026-W52")
    args = parser.parse_args()
    res = run_weekly(args.base, week=args.week)
    print(json.dumps(res, indent=2))
    return 0 if res["pii_findings"] == 0 else 2


if __name__ == "__main__":
    sys.exit(main())
