"""
Checklist Orchestrator for Product Radar v9.
Records each step's validator output in runs/<run_id>/manifest.json (max 3 retries).
"""

import argparse
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import ledger  # noqa: E402
import planner  # noqa: E402


def init_manifest(base: Path, run_id: str) -> dict:
    mpath = base / "runs" / run_id / "manifest.json"
    if mpath.exists():
        return json.loads(mpath.read_text(encoding="utf-8"))
    th = planner.check_throttle(base)
    manifest = {
        "run_id": run_id,
        "created_at": ledger.utc_now(),
        "throttle": th,
        "steps": {
            "intake": {"status": "pending", "attempts": 0},
            "extract": {"status": "pending", "attempts": 0},
            "wave_card": {"status": "pending", "attempts": 0},
            "thesis": {"status": "pending", "attempts": 0},
            "redteam": {"status": "pending", "attempts": 0},
            "pairwise_compare": {"status": "pending", "attempts": 0},
            "build_kit": {"status": "pending", "attempts": 0},
            "test_kit": {"status": "pending", "attempts": 0},
            "report": {"status": "pending", "attempts": 0},
        },
    }
    ledger.atomic_write_json(mpath, manifest)
    return manifest


def record_step(base: Path, run_id: str, step: str, ok: bool, detail: dict | None = None) -> dict:
    mpath = base / "runs" / run_id / "manifest.json"
    manifest = init_manifest(base, run_id)
    st = manifest["steps"].get(step, {"status": "pending", "attempts": 0})
    st["attempts"] = int(st.get("attempts", 0)) + 1
    st["status"] = "passed" if ok else ("failed_max_retries" if st["attempts"] >= 3 else "failed_retryable")
    st["updated_at"] = ledger.utc_now()
    if detail is not None:
        st["detail"] = detail
    manifest["steps"][step] = st
    ledger.atomic_write_json(mpath, manifest)
    return manifest


def main() -> int:
    ap = argparse.ArgumentParser(description="Product Radar v9 Checklist Orchestrator")
    ap.add_argument("--base", type=Path, default=Path("."))
    ap.add_argument("--run-id", required=True)
    ap.add_argument("--record-step", default=None)
    ap.add_argument("--ok", action="store_true")
    args = ap.parse_args()
    if args.record_step:
        m = record_step(args.base, args.run_id, args.record_step, args.ok)
    else:
        m = init_manifest(args.base, args.run_id)
    print(json.dumps(m, indent=2))
    return 0


if __name__ == "__main__":
    sys.exit(main())
