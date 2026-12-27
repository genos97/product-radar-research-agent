"""Editable c8 middleware plugin: filters low-signal, promo, drama, and off-topic rows before clustering."""

import re

PR_OR_RELEASE_URL = re.compile(r"/pull/\d+|/releases/tag/", re.IGNORECASE)

NOISE_SUBSTRINGS = (
    "show hn: i built",
    "show hn: we built",
    "top 10 tools",
    "best software for",
    "sign up today",
    "free trial now",
    "announcing our new",
    "check out my new",
    "i launched",
    "who wants to be hired",
    "who is hiring",
    "freelancer? seeking freelancer",
    "seeking work |",
    "compatibility check report",
    "handoff brief",
    "ai-debate",
    "bounded live-run inputs",
)

PLANNING_SPEC_PAT = re.compile(
    r"\b(?:part of #\d+\.\s*plan features?|plan feature \d+|release-case research)\b",
    re.IGNORECASE,
)

REACT_HOMEWORK_PAT = re.compile(
    r"\b(?:textboxes|radio button click|preventdefault\(\)|document\.getelementbyid)\b",
    re.IGNORECASE,
)

WP_DRAMA_PAT = re.compile(
    r"\b(?:wp ?engine|automattic|mullenweg|cease and desist|world war wordpress)\b",
    re.IGNORECASE,
)

MACRO_NEWS_PAT = re.compile(
    r"\b(?:acquired for|valuation|market cap|ipo filing|series [a-d]\b|goldman sachs values|prosus acquired)\b",
    re.IGNORECASE,
)

PRAISE_PAT = re.compile(
    r"(?:\((?:4|5)\s*stars?\)|(?:4|5)/5\s*stars?|\b(?:great plugin|best plugin|best app|love this|works seamlessly|works great|awesome tool|highly recommend|thank you for this plugin)\b)",
    re.IGNORECASE,
)

AD_BLOAT_PAT = re.compile(
    r"\b(?:too many ads|too many adds|advertisement hub|everytime to rate|rate you it.?s irritating|promotional popup)\b",
    re.IGNORECASE,
)

MONEY_OR_LOSS_PAT = re.compile(
    r"(?:\$\s?\d+(?:[.,]\d+)?(?:/(?:mo|month|yr|year|seat|user))?|₹\s?\d+|\brs\.?\s?\d+|\binr\s?\d+|per month|/mo\b|/yr\b|price (?:hike|increase)|overcharg(?:ed|ing)|charged twice|double charged|auto-?debit(?:ed)?|auto-?renew(?:ed)?|chargeback|no refund|refund (?:stuck|delay|refused|pending|not|never)|failed refund|money (?:debited|deducted|stuck)|amount (?:debited|deducted)|billing (?:error|issue|problem)|late fine|penalt(?:y|ies)|would pay|willing to pay|happy to pay|i'?d pay|hired? (?:a|an|my) (?:ca|accountant|va|freelancer|bookkeeper))",
    re.IGNORECASE,
)

HARD_PAIN_PAT = re.compile(
    r"\b(?:error|bug|broken|crash(?:es|ed|ing)?|fail(?:s|ed|ing|ure)?|fatal|stuck|locked out|not working|doesn'?t work|stopped working|unable to|timeout|refund|debited|deducted|overcharged|double charged|charged twice|billing issue|chargeback|blocked|suspended|mismatch|penalty|late fine)\b",
    re.IGNORECASE,
)

ASCII_WORD_PAT = re.compile(r"[a-zA-Z]{3,}")


def _is_non_english_dominant(text: str) -> bool:
    letters = [ch for ch in text if ch.isalpha()]
    if len(letters) < 12:
        return False
    non_ascii_letters = sum(1 for ch in letters if ord(ch) > 127)
    return (non_ascii_letters / len(letters)) > 0.35


def _is_duplicate_stub(text: str) -> bool:
    if ":" not in text or len(text) > 70:
        return False
    left, right = text.split(":", 1)
    l_norm = re.sub(r"\W+", " ", left).strip().lower()
    r_norm = re.sub(r"\W+", " ", right).strip().lower()
    return bool(l_norm) and l_norm == r_norm and not HARD_PAIN_PAT.search(text)


def _is_short_low_info_review(source_id: str, text: str) -> bool:
    if source_id != "app_store_in_rss":
        return False
    return len(text) < 42 and not HARD_PAIN_PAT.search(text) and not MONEY_OR_LOSS_PAT.search(text)


def filter_mined_rows(rows: list[dict]) -> list[dict]:
    kept = []
    for r in rows:
        if not isinstance(r, dict):
            continue
        q = (r.get("quote") or "").strip()
        u = (r.get("url") or "").strip()
        src = (r.get("source_id") or "").strip().lower()
        ql = q.lower()

        # Hard structural filters (never overridden)
        if len(q) < 25:
            continue
        if PR_OR_RELEASE_URL.search(u):
            continue
        if len(ASCII_WORD_PAT.findall(q)) < 4:
            continue
        if _is_non_english_dominant(q):
            continue
        if any(ns in ql for ns in NOISE_SUBSTRINGS):
            continue
        if PLANNING_SPEC_PAT.search(q) or REACT_HOMEWORK_PAT.search(q):
            continue
        if _is_duplicate_stub(q) or _is_short_low_info_review(src, q):
            continue

        has_money = bool(MONEY_OR_LOSS_PAT.search(q))
        has_hard_pain = bool(HARD_PAIN_PAT.search(q))

        # Short fragments lacking explicit pain or money terms
        if len(q) < 35 and not has_hard_pain and not has_money:
            continue

        # Macro M&A / valuation news (keep only if explicit buyer spend/bill/refund pain)
        if MACRO_NEWS_PAT.search(q) and not has_money and not re.search(r"\b(?:i pay|we pay|my bill|our bill|invoice|refund)\b", q, re.I):
            continue

        # WP Engine / Automattic corporate legal drama (keep only if direct billing/migration/outage pain)
        if WP_DRAMA_PAT.search(q) and not has_money and not re.search(r"\b(?:fatal error|checkout|switched from|migrating off|broken site)\b", q, re.I):
            continue

        # Pure praise without explicit pain or money signal
        if PRAISE_PAT.search(q) and not has_hard_pain and not has_money:
            continue

        # Consumer ad-bloat / rate-us prompt annoyance without payment/refund/crash failure
        if AD_BLOAT_PAT.search(q) and not has_hard_pain and not has_money:
            continue

        kept.append(r)
    return kept
