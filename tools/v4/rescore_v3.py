"""
Rescores v3 Cycles 2-14 using Product Radar v4 Evaluator v2.0.
Outputs summary table to stdout and audits/v3_rescored_v2.tsv.
"""

import sys
from pathlib import Path

TOOLS = Path(r"c:\Users\vk7mm\Grind\startup-research\tools\v4")
BASE = Path(r"c:\Users\vk7mm\Grind\startup-research")
sys.path.insert(0, str(TOOLS))
import evaluate  # noqa: E402


def main() -> int:
    ev_dir = BASE / "discovered-problems" / "evidence"
    out_tsv = BASE / "audits" / "v3_rescored_v2.tsv"
    if out_tsv.exists():
        out_tsv.unlink()

    print(f"{'Cycle':<10} {'N':>4} {'RealPain%':>10} {'Money%':>8} {'PR_Caught':>10} {'PII':>5}")
    print("-" * 55)
    for c in range(2, 15):
        p = ev_dir / f"cycle_{c:02d}_signals.csv"
        if not p.exists():
            continue
        res = evaluate.evaluate_file(p, gold_path=None, write_tsv=out_tsv)
        print(
            f"cycle_{c:02d}   {res['n_signals']:>4} "
            f"{res['real_pain_rate']*100:>9.1f}% "
            f"{res['money_signal_rate']*100:>7.1f}% "
            f"{res['pr_pull_caught']:>10} "
            f"{res['pii_findings']:>5}"
        )
    return 0


if __name__ == "__main__":
    sys.exit(main())
