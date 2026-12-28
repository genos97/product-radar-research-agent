"""
Funnel Learner (Part 4.5) for Product Radar v9.
Reads human/funnel/*.json (visits -> uploads -> exports -> payments).
After >= 5 tests, reports how gate evidence predicted payment (never views alone)
and proposes weight adjustments for owner approval.
"""

import argparse
import json
import sys
from pathlib import Path
import yaml

sys.path.insert(0, str(Path(__file__).resolve().parent))
import ledger  # noqa: E402


def analyze_funnels(base: Path) -> dict:
    settings = yaml.safe_load((base / "config" / "v9_settings.yaml").read_text(encoding="utf-8")) or {}
    ft = settings.get("funnel_targets", {})
    min_tests = int(ft.get("min_tests_for_weight_proposal", 5))
    fdir = base / "human" / "funnel"
    tests = []
    if fdir.exists():
        for p in sorted(fdir.glob("*.json")):
            try:
                d = json.loads(p.read_text(encoding="utf-8"))
                v = max(1, int(d.get("visits", 0)))
                u = int(d.get("uploads", 0))
                e = int(d.get("exports", 0))
                pay = int(d.get("payments", 0))
                tests.append({
                    "test_id": d.get("test_id", p.stem),
                    "card_id": d.get("card_id"),
                    "visits": int(d.get("visits", 0)),
                    "uploads": u,
                    "exports": e,
                    "payments": pay,
                    "v_to_u": round(u / v, 4),
                    "u_to_e": round(e / max(1, u), 4),
                    "e_to_p": round(pay / max(1, e), 4),
                    "passed_targets": (u / v >= float(ft.get("visits_to_uploads_min", 0.03)))
                    and (e / max(1, u) >= float(ft.get("uploads_to_exports_min", 0.20)))
                    and (pay / max(1, e) >= float(ft.get("exports_to_payments_min", 0.02))),
                })
            except Exception:
                pass
    return {
        "completed_tests": len(tests),
        "ready_for_weight_proposal": len(tests) >= min_tests,
        "tests": tests,
        "proposal": "Awaiting >= 5 measured funnel tests before proposing score weight updates." if len(tests) < min_tests else "Ready for owner review.",
    }


def main() -> int:
    ap = argparse.ArgumentParser(description="Product Radar v9 Funnel Learner")
    ap.add_argument("--base", type=Path, default=Path("."))
    args = ap.parse_args()
    print(json.dumps(analyze_funnels(args.base), indent=2))
    return 0


if __name__ == "__main__":
    sys.exit(main())
