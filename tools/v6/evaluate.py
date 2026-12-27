"""
Product Radar v6 Evaluator (EVAL_VERSION = "4.0").
Measures commercial_money_rate, real_pain_rate, praise_caught, fine_fp_caught,
cluster_purity_median, and pii_findings -> audits/v6_metrics.tsv.
"""

import argparse
import csv
import datetime
import json
import sys
from pathlib import Path

EVAL_VERSION = "4.0"

sys.path.insert(0, str(Path(__file__).resolve().parent))
import money_verifier  # noqa: E402
import pain_classifier  # noqa: E402
import pii_scan  # noqa: E402
import v6_mandate  # noqa: E402

DEFAULT_BASE = Path(r"c:\Users\vk7mm\Grind\startup-research")


def read_signals(path: Path) -> list[dict]:
    if path.suffix.lower() == ".jsonl":
        return [json.loads(l) for l in path.read_text(encoding="utf-8").splitlines() if l.strip()]
    with open(path, "r", encoding="utf-8", errors="replace") as f:
        return list(csv.DictReader(f))


def prf1(y_true: list[bool], y_pred: list[bool]) -> tuple[float, float]:
    tp = sum(1 for t, p in zip(y_true, y_pred) if t and p)
    fp = sum(1 for t, p in zip(y_true, y_pred) if not t and p)
    fn = sum(1 for t, p in zip(y_true, y_pred) if t and not p)
    prec = round(tp / (tp + fp), 4) if (tp + fp) else 0.0
    rec = round(tp / (tp + fn), 4) if (tp + fn) else 0.0
    f1 = round(2 * prec * rec / (prec + rec), 4) if (prec + rec) else 0.0
    return prec, f1


def evaluate_file(target_path: Path, gold_path: Path | None = None, write_tsv: Path | None = None, base_dir: Path = DEFAULT_BASE) -> dict:
    rows = read_signals(target_path)
    n = len(rows)
    p_preds = [pain_classifier.classify_pain(r.get("url", ""), r.get("quote", "")) for r in rows]
    m_preds = [money_verifier.verify_money_signal(r.get("quote", ""), p["is_real_pain"]) for r, p in zip(rows, p_preds)]

    real_pain_cnt = sum(1 for p in p_preds if p["is_real_pain"])
    money_cnt = sum(1 for m in m_preds if m["type"] != "none")
    comm_money_cnt = sum(1 for r, m in zip(rows, m_preds) if m["type"] != "none" and r.get("source_id") in v6_mandate.COMMERCIAL_MONEY_SOURCES)
    praise_caught = sum(1 for p in p_preds if p["label"] == "praise_off_topic")
    fine_fp_caught = sum(1 for r, m in zip(rows, m_preds) if "fine" in r.get("quote", "").lower() and m["type"] == "none")

    pii_rep = pii_scan.scan_target(target_path)

    purity_med = None
    c_path = base_dir / "v6" / "candidates.jsonl"
    if c_path.exists():
        c_rows = [json.loads(l) for l in c_path.read_text(encoding="utf-8").splitlines() if l.strip()]
        purities = sorted(float(c["cluster_purity"]) for c in c_rows if "cluster_purity" in c)
        if purities:
            purity_med = round(purities[len(purities) // 2], 4)

    metrics = {
        "eval_version": EVAL_VERSION,
        "target": target_path.name,
        "n_signals": n,
        "real_pain_rate": round(real_pain_cnt / n, 4) if n else 0.0,
        "money_signal_rate": round(money_cnt / n, 4) if n else 0.0,
        "commercial_money_rate": round(comm_money_cnt / n, 4) if n else 0.0,
        "praise_caught": praise_caught,
        "fine_fp_caught": fine_fp_caught,
        "cluster_purity_median": purity_med,
        "pii_findings": pii_rep["total_findings"],
    }

    if write_tsv:
        write_tsv.parent.mkdir(parents=True, exist_ok=True)
        need_hdr = not write_tsv.exists()
        with open(write_tsv, "a", encoding="utf-8") as f:
            if need_hdr:
                f.write("timestamp\teval_version\ttarget\tn_signals\treal_pain_rate\tmoney_signal_rate\tcommercial_money_rate\tpraise_caught\tfine_fp_caught\tcluster_purity_median\tpii_findings\n")
            ts = datetime.datetime.now(datetime.timezone.utc).isoformat()
            f.write(
                f"{ts}\t{EVAL_VERSION}\t{metrics['target']}\t{n}\t{metrics['real_pain_rate']}\t"
                f"{metrics['money_signal_rate']}\t{metrics['commercial_money_rate']}\t{praise_caught}\t{fine_fp_caught}\t"
                f"{purity_med if purity_med is not None else 'NA'}\t{metrics['pii_findings']}\n"
            )
    return metrics


def main() -> int:
    parser = argparse.ArgumentParser(description="Product Radar v6 Evaluator v4.0")
    parser.add_argument("target", type=Path)
    parser.add_argument("--gold", type=Path, default=None)
    parser.add_argument("--tsv", type=Path, default=DEFAULT_BASE / "audits" / "v6_metrics.tsv")
    args = parser.parse_args()
    print(json.dumps(evaluate_file(args.target, args.gold, args.tsv), indent=2))
    return 0


if __name__ == "__main__":
    sys.exit(main())
