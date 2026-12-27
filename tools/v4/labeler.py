"""
Signal labeler, Cohen's kappa calculator, and adjudication helper for Product Radar v4.
"""

import argparse
import csv
import json
import re
import sys
from pathlib import Path

PR_OR_SPAM_URL = re.compile(r"/pull/\d+|/releases/tag/", re.IGNORECASE)
MARKETING_SPAM = re.compile(r"\b(?:top 10 tools|best software for|sign up today|free trial now|announcing our new|show hn:\s*i built|i launched)\b", re.IGNORECASE)

PAYS_TOOL_PAT = re.compile(
    r"(?:\$\s?\d+(?:[.,]\d+)?(?:/\w+)?|\₹\s?\d+(?:[.,]\d+)?|\brs\.?\s?\d+|\binr\s?\d+|\bpaid\s+\$\d+|\bpaid\s+₹\d+|per month|/mo\b|/yr\b|annual fee|subscription|paid plan|pro plan|paying for|costs?\s+\$\d+|costs?\s+₹\d+|license fee|pricing hike|price increase|auto-?debited|auto-?renewed|charged\s+\$\d+|charged\s+₹\d+)",
    re.IGNORECASE,
)
PAYS_PERSON_PAT = re.compile(
    r"\b(?:hire(?:d)?\s+(?:a|an|someone|my)\s*(?:ca|accountant|va|freelancer|agency|developer|bookkeeper)?|pay(?:ing)?\s+(?:a|an|someone|my\s+ca|accountant|va|freelancer|agency|bookkeeper)|outsource[ds]?)\b",
    re.IGNORECASE,
)
LOSES_MONEY_PAT = re.compile(
    r"\b(?:lost money|lost\s+\$|lost\s+₹|penalty|fine[ds]?|refund(?:ed)?|no refund|chargeback|frozen|overcharged|charged twice|double charged|scammed|deducted|money stuck|amount debited|forfeited|billing error)\b",
    re.IGNORECASE,
)
WOULD_PAY_PAT = re.compile(
    r"\b(?:i'?d pay|would pay|willing to pay|happy to pay|take my money|pay for a tool)\b",
    re.IGNORECASE,
)

INDIA_PAT = re.compile(r"\b(?:india|indian|upi|gst|gstin|aadhaar|pan card|kirana|razorpay|paytm|phonepe|gpay|zomato|swiggy|flipkart|irctc|zerodha|tally|₹|rs\.?|lakh|crore)\b", re.IGNORECASE)
B2B_PLATFORMS = {"atlassian_marketplace", "wordpress_org", "wordpress_reviews_rss", "mozilla_amo", "chrome_web_store", "github_issues", "hacker_news", "hn_algolia", "g2", "capterra"}


def label_row(row: dict) -> dict:
    url = str(row.get("url", ""))
    quote = str(row.get("quote", ""))
    platform = str(row.get("source_platform", "")).lower()

    is_real_pain = "true"
    if PR_OR_SPAM_URL.search(url) or MARKETING_SPAM.search(quote) or len(quote.strip()) < 15:
        is_real_pain = "false"

    money_signal = "none"
    basis_quote = ""
    for pat, label in (
        (PAYS_TOOL_PAT, "pays_tool"),
        (PAYS_PERSON_PAT, "pays_person"),
        (LOSES_MONEY_PAT, "loses_money"),
        (WOULD_PAY_PAT, "would_pay"),
    ):
        m = pat.search(quote)
        if m:
            money_signal = label
            basis_quote = m.group(0)
            break

    if INDIA_PAT.search(quote) or platform in {"google_play_in", "app_store_in", "consumer_complaints_in"}:
        lane = "B_india_consumer_smb"
    elif platform in B2B_PLATFORMS:
        lane = "A_indie_b2b"
    else:
        lane = "A_indie_b2b" if re.search(r"\b(?:api|saas|plugin|jira|shopify|wordpress|invoice|crm|erp|workflow|developer)\b", quote, re.I) else "C_exploration"

    return {
        "id": row["id"],
        "is_real_pain": is_real_pain,
        "money_signal": money_signal,
        "lane": lane,
        "basis_quote": basis_quote,
    }


def cohens_kappa(labels_a: list[str], labels_b: list[str]) -> float:
    assert len(labels_a) == len(labels_b) and len(labels_a) > 0
    n = len(labels_a)
    classes = sorted(set(labels_a) | set(labels_b))
    if len(classes) == 1:
        return 1.0
    p_o = sum(1 for a, b in zip(labels_a, labels_b) if a == b) / n
    p_e = sum(
        (sum(1 for a in labels_a if a == c) / n) * (sum(1 for b in labels_b if b == c) / n)
        for c in classes
    )
    if p_e >= 1.0:
        return 1.0
    return (p_o - p_e) / (1.0 - p_e)


def compute_agreement(csv_a: Path, csv_b: Path) -> dict:
    with open(csv_a, "r", encoding="utf-8") as fa, open(csv_b, "r", encoding="utf-8") as fb:
        ra = {r["id"]: r for r in csv.DictReader(fa)}
        rb = {r["id"]: r for r in csv.DictReader(fb)}
    common = sorted(set(ra.keys()) & set(rb.keys()))
    pain_a = [ra[i]["is_real_pain"] for i in common]
    pain_b = [rb[i]["is_real_pain"] for i in common]
    mon_a = [ra[i]["money_signal"] for i in common]
    mon_b = [rb[i]["money_signal"] for i in common]
    return {
        "n_common": len(common),
        "kappa_is_real_pain": round(cohens_kappa(pain_a, pain_b), 4),
        "kappa_money_signal": round(cohens_kappa(mon_a, mon_b), 4),
        "disagreements": [
            i for i in common
            if ra[i]["is_real_pain"] != rb[i]["is_real_pain"] or ra[i]["money_signal"] != rb[i]["money_signal"]
        ],
    }


def main() -> int:
    parser = argparse.ArgumentParser(description="Product Radar v4 Labeler & Kappa Tool")
    parser.add_argument("--input", type=Path, help="Input CSV to label")
    parser.add_argument("--out", type=Path, help="Output labeled CSV")
    parser.add_argument("--kappa", nargs=2, type=Path, help="Compare two label CSVs")
    args = parser.parse_args()

    if args.kappa:
        res = compute_agreement(args.kappa[0], args.kappa[1])
        print(json.dumps(res, indent=2))
        return 0

    if args.input and args.out:
        with open(args.input, "r", encoding="utf-8") as f:
            rows = list(csv.DictReader(f))
        labeled = [label_row(r) for r in rows]
        args.out.parent.mkdir(parents=True, exist_ok=True)
        with open(args.out, "w", encoding="utf-8", newline="") as f:
            w = csv.DictWriter(f, fieldnames=["id", "is_real_pain", "money_signal", "lane", "basis_quote"])
            w.writeheader()
            w.writerows(labeled)
        print(f"LABELED {len(labeled)} rows -> {args.out}")
        return 0

    parser.print_help()
    return 1


if __name__ == "__main__":
    sys.exit(main())
