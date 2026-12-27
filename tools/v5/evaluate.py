"""
Product Radar v5 Evaluator (EVAL_VERSION = "3.0").
Measures f1_pain, precision_pain, precision_money, f1_money, praise_caught,
fine_fp_caught, cluster_purity_median, and pii_findings -> audits/v5_metrics.tsv.
"""

import argparse
import csv
import datetime
import json
import re
import sys
from pathlib import Path

EVAL_VERSION = "3.0"

sys.path.insert(0, str(Path(__file__).resolve().parent))
import money_verifier  # noqa: E402
import pain_classifier  # noqa: E402
import pii_scan  # noqa: E402

DEFAULT_BASE = Path(r"c:\Users\vk7mm\Grind\startup-research")


def read_signals(path: Path) -> list[dict]:
    if path.suffix.lower() == ".jsonl":
        return [json.loads(l) for l in path.read_text(encoding="utf-8").splitlines() if l.strip()]
    with open(path, "r", encoding="utf-8", errors="replace") as f:
        rows = list(csv.DictReader(f))
    return [{
        "id": r.get("id") or r.get("signal_id") or f"ROW-{i+1}",
        "url": r.get("url", ""),
        "quote": r.get("quote") or r.get("verbatim_quote") or "",
        "is_real_pain": r.get("is_real_pain"),
        "money_signal": r.get("money_signal") or "none",
    } for i, r in enumerate(rows)]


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
    praise_caught = sum(1 for p in p_preds if p["label"] == "praise_off_topic")
    fine_fp_caught = sum(1 for r, m in zip(rows, m_preds) if "fine" in r.get("quote", "").lower() and m["type"] == "none")

    pii_rep = pii_scan.scan_target(target_path)

    # Cluster purity median from v5/candidates.jsonl if available
    purity_med = None
    c_path = base_dir / "v5" / "candidates.jsonl"
    if c_path.exists():
        c_rows = [json.loads(l) for l in c_path.read_text(encoding="utf-8").splitlines() if l.strip()]
        purities = sorted(float(c["cluster_purity"]) for c in c_rows if "cluster_purity" in c)
        if purities:
            purity_med = round(purities[len(purities) // 2], 4)

    prec_pain = f1_pain = prec_money = f1_money = None
    if gold_path and gold_path.exists():
        g_map = {r["id"]: r for r in read_signals(gold_path)}
        yt_p, yp_p, yt_m, yp_m = [], [], [], []
        for r, pp, mp in zip(rows, p_preds, m_preds):
            g = g_map.get(r["id"])
            if not g:
                continue
            yt_p.append(str(g.get("is_real_pain", "true")).lower() == "true")
            yp_p.append(pp["is_real_pain"])
            yt_m.append(str(g.get("money_signal", "none")) != "none")
            yp_m.append(mp["type"] != "none")
        if yt_p:
            prec_pain, f1_pain = prf1(yt_p, yp_p)
            prec_money, f1_money = prf1(yt_m, yp_m)

    metrics = {
        "eval_version": EVAL_VERSION,
        "target": target_path.name,
        "n_signals": n,
        "real_pain_rate": round(real_pain_cnt / n, 4) if n else 0.0,
        "money_signal_rate": round(money_cnt / n, 4) if n else 0.0,
        "praise_caught": praise_caught,
        "fine_fp_caught": fine_fp_caught,
        "cluster_purity_median": purity_med,
        "pii_findings": pii_rep["total_findings"],
        "precision_pain": prec_pain,
        "f1_pain": f1_pain,
        "precision_money": prec_money,
        "f1_money": f1_money,
    }

    if write_tsv:
        write_tsv.parent.mkdir(parents=True, exist_ok=True)
        need_hdr = not write_tsv.exists()
        with open(write_tsv, "a", encoding="utf-8") as f:
            if need_hdr:
                f.write("timestamp\teval_version\ttarget\tn_signals\treal_pain_rate\tmoney_signal_rate\tpraise_caught\tfine_fp_caught\tcluster_purity_median\tpii_findings\tprecision_pain\tf1_pain\tprecision_money\tf1_money\n")
            ts = datetime.datetime.now(datetime.timezone.utc).isoformat()
            f.write(
                f"{ts}\t{EVAL_VERSION}\t{metrics['target']}\t{n}\t{metrics['real_pain_rate']}\t"
                f"{metrics['money_signal_rate']}\t{praise_caught}\t{fine_fp_caught}\t"
                f"{purity_med if purity_med is not None else 'NA'}\t{metrics['pii_findings']}\t"
                f"{prec_pain if prec_pain is not None else 'NA'}\t{f1_pain if f1_pain is not None else 'NA'}\t"
                f"{prec_money if prec_money is not None else 'NA'}\t{f1_money if f1_money is not None else 'NA'}\n"
            )
    return metrics


def main() -> int:
    parser = argparse.ArgumentParser(description="Product Radar v5 Evaluator v3.0")
    parser.add_argument("target", type=Path)
    parser.add_argument("--gold", type=Path, default=None)
    parser.add_argument("--tsv", type=Path, default=DEFAULT_BASE / "audits" / "v5_metrics.tsv")
    args = parser.parse_args()
    print(json.dumps(evaluate_file(args.target, args.gold, args.tsv), indent=2))
    return 0


if __name__ == "__main__":
    sys.exit(main())
