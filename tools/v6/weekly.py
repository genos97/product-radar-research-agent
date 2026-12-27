"""Weekly Slow Loop (W1-W9) for Product Radar v6."""
import argparse
import json
import sys
import time
from pathlib import Path
import yaml

BASE = Path(r"c:\Users\vk7mm\Grind\startup-research")
sys.path.insert(0, str(BASE / "tools" / "v6"))
import ledger  # noqa: E402
import pii_scan  # noqa: E402
import relock  # noqa: E402
import v6_mandate  # noqa: E402


def run_weekly(base: Path = BASE, week: str = "2026-W52") -> dict:
    t0 = time.monotonic()
    approvals = (yaml.safe_load((base / "human" / "approvals.yaml").read_text(encoding="utf-8")) or {}).get("approvals") or []
    val_results = (yaml.safe_load((base / "human" / "validation_results.yaml").read_text(encoding="utf-8")) or {}).get("results") or []

    cands = list(ledger.read_latest_by_id(base / "v6" / "candidates.jsonl", id_field="cand_id").values())
    ranked = [c for c in cands if c.get("state") == "RANKED"]
    parked = [c for c in cands if c.get("state") == "PARKED"]
    killed = [c for c in cands if c.get("state") == "KILLED"]

    sources = json.loads((base / "v6" / "sources.json").read_text(encoding="utf-8")).get("sources", [])
    allowed_sources = [s["id"] for s in sources if s.get("allowed")]
    locks = relock.load_locks(base).get("files", {})
    lock_lines = "\n".join(f"- `{k}`: `{v[:16]}...`" for k, v in sorted(locks.items()))
    lib_idx = base / "v6" / "harness_library" / "sequential" / "product_discovery" / "INDEX.md"
    h2_lib_lines = lib_idx.read_text(encoding="utf-8") if lib_idx.exists() else "- No Harness² adoptions yet."

    elapsed_min = round((time.monotonic() - t0) / 60.0, 4)
    rep_path = base / "final-reports" / f"v6_weekly_{week}.md"
    rep_path.parent.mkdir(parents=True, exist_ok=True)
    rep_md = f"""# Product Radar v6 — Weekly Report ({week})

{v6_mandate.ANTI_FAILURE_HIGHLIGHT.strip()}

- **Wall-clock duration:** `{elapsed_min} min` (budget: `380 min`)
- **Pool Summary:** `RANKED={len(ranked)}` | `PARKED={len(parked)}` | `KILLED={len(killed)}`
- **Human Approvals:** `{len(approvals)}` | **Validation Outcomes:** `{len(val_results)}`
- **Allowed Sources:** `{len(allowed_sources)}/{len(sources)}`
- **Calibration:** `waiting for >=10 validation outcomes`

## Harness² Experience Library (`v6/harness_library/sequential/`)
{h2_lib_lines}

## Locked File Hashes (`config/v6_locks.json`)
{lock_lines}
"""
    rep_path.write_text(rep_md, encoding="utf-8")
    pii_rep = pii_scan.scan_target(rep_path)
    return {"report_path": str(rep_path), "elapsed_min": elapsed_min, "pii_findings": pii_rep["total_findings"]}


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--base", type=Path, default=BASE)
    parser.add_argument("--week", default="2026-W52")
    args = parser.parse_args()
    res = run_weekly(args.base, week=args.week)
    print(json.dumps(res, indent=2))
    return 0 if res["pii_findings"] == 0 else 2


if __name__ == "__main__":
    sys.exit(main())
