"""
Product Radar v4 Evaluator (EVAL_VERSION = "2.0").
Evaluates signal quality, gold-set F1, Cycle-14 regression checks (/pull/ PRs),
and PII cleanliness, appending results to audits/metrics.tsv.
"""

import argparse
import csv
import datetime
import json
import re
import sys
from pathlib import Path

EVAL_VERSION = "2.0"

sys.path.insert(0, str(Path(__file__).resolve().parent))
import labeler  # noqa: E402
import pii_scan  # noqa: E402

DEFAULT_BASE = Path(r"c:\Users\vk7mm\Grind\startup-research")
PR_URL_PAT = re.compile(r"/pull/\d+", re.IGNORECASE)


def read_signals(path: Path) -> list[dict]:
    if path.suffix.lower() == ".jsonl":
        out = []
        with open(path, "r", encoding="utf-8") as f:
            for line in f:
                if line.strip():
                    out.append(json.loads(line))
        return out
    with open(path, "r", encoding="utf-8", errors="replace") as f:
        rows = list(csv.DictReader(f))
    norm = []
    for idx, r in enumerate(rows):
        norm.append({
            "id": r.get("id") or r.get("signal_id") or f"ROW-{idx+1}",
            "url": r.get("url", ""),
            "source_platform": r.get("source_platform") or r.get("platform") or r.get("source_id") or "unknown",
            "date": r.get("date", ""),
            "quote": r.get("quote") or r.get("verbatim_quote") or "",
            "is_real_pain": r.get("is_real_pain"),
            "money_signal": r.get("money_signal") or r.get("spend_signal") or "none",
        })
    return norm


def binary_f1(y_true: list[bool], y_pred: list[bool]) -> float:
    tp = sum(1 for t, p in zip(y_true, y_pred) if t and p)
    fp = sum(1 for t, p in zip(y_true, y_pred) if not t and p)
    fn = sum(1 for t, p in zip(y_true, y_pred) if t and not p)
    if tp == 0:
        return 0.0
    prec = tp / (tp + fp)
    rec = tp / (tp + fn)
    return round(2 * prec * rec / (prec + rec), 4)


def evaluate_file(target_path: Path, gold_path: Path | None = None, write_tsv: Path | None = None) -> dict:
    rows = read_signals(target_path)
    n = len(rows)
    preds = [labeler.label_row(r) for r in rows]

    real_pain_cnt = sum(1 for p in preds if p["is_real_pain"] == "true")
    money_cnt = sum(1 for p in preds if p["money_signal"] != "none")
    pr_pull_caught = sum(1 for r, p in zip(rows, preds) if PR_URL_PAT.search(r["url"]) and p["is_real_pain"] == "false")
    pii_rep = pii_scan.scan_target(target_path)

    f1_pain = None
    f1_money = None
    if gold_path and gold_path.exists():
        gold_rows = {r["id"]: r for r in read_signals(gold_path)}
        yt_pain, yp_pain = [], []
        yt_mon, yp_mon = [], []
        for r, p in zip(rows, preds):
            g = gold_rows.get(r["id"])
            if not g:
                continue
            yt_pain.append(str(g.get("is_real_pain", "true")).lower() == "true")
            yp_pain.append(p["is_real_pain"] == "true")
            yt_mon.append(str(g.get("money_signal", "none")) != "none")
            yp_mon.append(p["money_signal"] != "none")
        if yt_pain:
            f1_pain = binary_f1(yt_pain, yp_pain)
            f1_money = binary_f1(yt_mon, yp_mon)

    metrics = {
        "eval_version": EVAL_VERSION,
        "target": target_path.name,
        "n_signals": n,
        "real_pain_rate": round(real_pain_cnt / n, 4) if n else 0.0,
        "money_signal_rate": round(money_cnt / n, 4) if n else 0.0,
        "pr_pull_caught": pr_pull_caught,
        "pii_findings": pii_rep["total_findings"],
        "f1_pain": f1_pain,
        "f1_money": f1_money,
    }

    if write_tsv:
        write_tsv.parent.mkdir(parents=True, exist_ok=True)
        header = "timestamp\teval_version\ttarget\tn_signals\treal_pain_rate\tmoney_signal_rate\tpr_pull_caught\tpii_findings\tf1_pain\tf1_money\n"
        need_header = not write_tsv.exists()
        with open(write_tsv, "a", encoding="utf-8") as f:
            if need_header:
                f.write(header)
            ts = datetime.datetime.now(datetime.timezone.utc).isoformat()
            f.write(
                f"{ts}\t{EVAL_VERSION}\t{metrics['target']}\t{n}\t{metrics['real_pain_rate']}\t"
                f"{metrics['money_signal_rate']}\t{pr_pull_caught}\t{metrics['pii_findings']}\t"
                f"{f1_pain if f1_pain is not None else 'NA'}\t{f1_money if f1_money is not None else 'NA'}\n"
            )
    return metrics


def main() -> int:
    parser = argparse.ArgumentParser(description="Product Radar v4 Evaluator v2.0")
    parser.add_argument("target", type=Path, help="Signals CSV or JSONL to evaluate")
    parser.add_argument("--gold", type=Path, default=None, help="Optional gold signals CSV")
    parser.add_argument("--tsv", type=Path, default=DEFAULT_BASE / "audits" / "metrics.tsv", help="Output metrics.tsv path")
    args = parser.parse_args()

    res = evaluate_file(args.target, gold_path=args.gold, write_tsv=args.tsv)
    print(json.dumps(res, indent=2))
    return 0


if __name__ == "__main__":
    sys.exit(main())
