#!/usr/bin/env python3
"""
evaluate_cycle_metrics.py (Product Radar v3 — Karpathy Locked Scalar Evaluator)
Computes deterministic objective cycle quality metrics and logs them to:
  startup-research/audits/autoresearch_results.tsv
Never editable by research agents during a cycle — acts as the locked ratchet benchmark.
"""

import argparse
import csv
import datetime as dt
import json
import os
import sys

BANNED_GIANTS = {
    "gmail", "booking.com", "airbnb", "expedia", "tiktok", "roblox", "instagram",
    "facebook", "whatsapp", "netflix", "spotify", "uber", "imovie", "capcut",
    "inshot", "video lite", "google ads", "youtube studio",
}

SELF_PROMO = ("show hn", "hey hn, i built", "hello hn", "i built ", "i launched ", "i'm building ")


def is_clean_row(row):
    src = (row.get("source_platform") or row.get("source") or "").lower()
    tgt = (row.get("target_product_or_topic") or row.get("target_product") or "").lower()
    quote = (row.get("verbatim_quote") or row.get("snippet") or "").lower()
    url = (row.get("url") or "").lower()
    sig = (row.get("spend_signal") or "").lower()

    if "vertexaisearch.cloud.google.com" in url or not url.startswith("http"):
        return False
    if any(g in tgt for g in BANNED_GIANTS):
        return False
    if any(p in quote for p in SELF_PROMO):
        return False
    if src in ("wordpress_plugins", "vscode_marketplace") and sig in ("low_rating_high_install", "abandoned_high_install"):
        # Marketing blurb without actual user review quote
        return False
    if len(quote.strip()) < 25:
        return False
    return True


def main():
    parser = argparse.ArgumentParser(description="Evaluate cycle metrics & append to autoresearch_results.tsv.")
    parser.add_argument("--cycle", type=int, required=True)
    parser.add_argument("--signals-csv", required=True)
    parser.add_argument("--scorecard-csv", required=True)
    parser.add_argument("--catalog-csv", required=True)
    parser.add_argument("--candidates-screened", type=int, default=12)
    parser.add_argument("--gate-pass-count", type=int, default=4)
    parser.add_argument("--tsv-out", default=r"c:\Users\vk7mm\Grind\startup-research\audits\autoresearch_results.tsv")
    args = parser.parse_args()

    rows = []
    if os.path.exists(args.signals_csv):
        with open(args.signals_csv, "r", encoding="utf-8") as f:
            rows = list(csv.DictReader(f))

    total = len(rows)
    clean_cnt = sum(1 for r in rows if is_clean_row(r))
    clean_pct = round(100.0 * clean_cnt / total, 1) if total else 0.0
    sources = len({(r.get("source_platform") or r.get("source") or "") for r in rows if (r.get("source_platform") or r.get("source"))})

    survivors, top_score = 0, 0.0
    if os.path.exists(args.scorecard_csv):
        with open(args.scorecard_csv, "r", encoding="utf-8") as f:
            for sc in csv.DictReader(f):
                v = (sc.get("verdict") or "").upper()
                s = float(sc.get("score_100") or 0)
                if "REJECT" not in v and s >= 70.0:
                    survivors += 1
                    top_score = max(top_score, s)

    catalog_total = 0
    if os.path.exists(args.catalog_csv):
        with open(args.catalog_csv, "r", encoding="utf-8") as f:
            catalog_total = len(list(csv.DictReader(f)))

    prev_clean, prev_surv = None, None
    os.makedirs(os.path.dirname(os.path.abspath(args.tsv_out)), exist_ok=True)
    existing = []
    if os.path.exists(args.tsv_out):
        with open(args.tsv_out, "r", encoding="utf-8") as f:
            existing = list(csv.DictReader(f, delimiter="\t"))
        if existing:
            prev_clean = float(existing[-1]["clean_buyer_complaint_pct"])
            prev_surv = int(existing[-1]["critic_survivors"])

    if prev_clean is None:
        ratchet = "BASELINE"
    elif sources >= 4 and clean_pct >= prev_clean and (survivors >= prev_surv or clean_pct >= prev_clean + 15.0):
        ratchet = "IMPROVED"
    else:
        ratchet = "REGRESSED"

    ts = dt.datetime.now(dt.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
    new_row = {
        "cycle": args.cycle,
        "timestamp_utc": ts,
        "total_signals": total,
        "clean_buyer_complaint_pct": clean_pct,
        "distinct_sources": sources,
        "candidates_screened": args.candidates_screened,
        "gate_pass_count": args.gate_pass_count,
        "critic_survivors": survivors,
        "top_score_100": top_score,
        "catalog_total": catalog_total,
        "ratchet_status": ratchet,
    }

    # Replace if same cycle already logged, else append
    existing = [r for r in existing if str(r.get("cycle")) != str(args.cycle)]
    existing.append(new_row)
    fields = list(new_row.keys())
    with open(args.tsv_out, "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=fields, delimiter="\t")
        w.writeheader()
        w.writerows(existing)

    print(json.dumps(new_row, indent=2))
    return 0


if __name__ == "__main__":
    sys.exit(main())
