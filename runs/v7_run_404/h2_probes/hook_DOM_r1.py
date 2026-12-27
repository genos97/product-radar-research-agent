"""Editable c8 middleware plugin (v7_run_403): drops promo, hiring, praise, vendor replies, HTML/changelog noise, and short stubs without over-dropping on_topic pain."""

import re

NOISE_SUBSTRINGS = (
    "show hn: i built",
    "show hn: we built",
    "show hn:",
    "who wants to be hired?",
    "who is hiring?",
    "top 10 tools",
    "(5 stars)",
    "(4 stars)",
    "5/5 stars",
    "4/5 stars",
    "merchants say",
    "recordisabovefold",
    "<src:",
    "img element",
    "curated collections",
    "performance improvements",
    "minor fixes",
    "ui enhancements",
    "rating: 1 star title",
    "war room forever log",
    "[ai-debate]",
    "technical seo guide",
)

NOISE_URL_PAT = re.compile(
    r"(?:/pull/\d+|/releases/tag/|wordfence\.com/threat-intel/vulnerabilities/)",
    re.IGNORECASE,
)

HTML_CHANGELOG_PAT = re.compile(
    r"(?:<br\s*/?>|</div>|</p>|</span>|^\s*\*\s+[A-Z]|\bwhat'?s new\s*:|\bbug fixes(?:\s+and\s+improvements)?\b)",
    re.IGNORECASE,
)

VENDOR_REPLY_PAT = re.compile(
    r"(?:^(?:thank you for|thanks for|hi there|dear (?:user|customer|valued)|we apologize|we are sorry|our support team|please reach out|kindly email)|"
    r"\b(?:we appreciate your feedback|sorry to hear about your experience|please (?:contact|email) our support team|we'?d love to help resolve|we take your concern seriously|helps us (?:to )?cover (?:development|maintenance|server|hosting) costs)\b)",
    re.IGNORECASE,
)

HIRING_PROMO_PAT = re.compile(
    r"(?:\|\s*remote\s*\|\s*full-time\s*\||\bis hiring a (?:full-time|senior|staff|remote)\b|"
    r"\bhi hn,\s*i'?m\s+[a-z]+,?\s*i built this\b|\bthrilled to share with you my latest\b|"
    r"\bfree tier with \$\d+ in credits\b|\bhow i built a\b|\bvs\b.{1,30}\bvs\b.{1,30}\bin 20\d\d\b|"
    r"\bsign up today\b|\bfree trial now\b|\bannouncing our new\b|\bcheck out my new\b)",
    re.IGNORECASE,
)

MACRO_CHATTER_PAT = re.compile(
    r"\b(?:burn(?:ing)?\b.{0,30}\b\d+(?:\.\d+)?\s*(?:m|b|million|billion)\b|acquired for\b|valuation\b|market cap\b|ipo filing\b|series [a-d]\b)",
    re.IGNORECASE,
)

PRAISE_PAT = re.compile(
    r"\b(?:great plugin|best plugin|best app|love this|awesome tool|highly recommend|works seamlessly|works great|thank you for this plugin)\b",
    re.IGNORECASE,
)

PAIN_ANCHOR_PAT = re.compile(
    r"\b(?:broken|error|crash|fail(?:s|ed|ing)?|refund|charged twice|double charged|overcharg|deducted|debited|locked out|doesn'?t work|not working|stopped working|unusable|scam|dispute|chargeback|my bill|our bill|i pay|we pay)\b",
    re.IGNORECASE,
)

GH_SCREENSHOT_STUB_PAT = re.compile(r"!\[[^\]]*\]\(https://github\.com/[^)]+/assets/", re.IGNORECASE)
SHORT_PREFIX_STUB_PAT = re.compile(r"^(?:bro|hey|hi|test|ok|bad|good)\s*:\s*", re.IGNORECASE)
ALLOWED_PUNCT = set("\u20b9\u20ac\u00a3\u2014\u2013\u2019\u2018\u201c\u201d\u2026\u2022\u200d\ufe0f")


def _is_non_latin_dominant(text: str) -> bool:
    non_latin = sum(1 for ch in text if ord(ch) > 1000 and ch not in ALLOWED_PUNCT)
    return non_latin > max(12, int(len(text) * 0.25))


def filter_mined_rows(rows: list[dict]) -> list[dict]:
    out = []
    for r in rows:
        if not isinstance(r, dict):
            continue
        q = (r.get("quote") or "").strip()
        u = (r.get("url") or "").strip()
        ql = q.lower()
        if len(q) < 28 or q.count(" ") < 4:
            continue
        if NOISE_URL_PAT.search(u):
            continue
        if any(n in ql for n in NOISE_SUBSTRINGS):
            continue
        if HTML_CHANGELOG_PAT.search(q):
            continue
        if VENDOR_REPLY_PAT.search(q):
            continue
        if HIRING_PROMO_PAT.search(q):
            continue
        if GH_SCREENSHOT_STUB_PAT.search(q):
            continue
        if SHORT_PREFIX_STUB_PAT.search(q) and len(q) < 65:
            continue
        if _is_non_latin_dominant(q):
            continue
        if MACRO_CHATTER_PAT.search(q) and not PAIN_ANCHOR_PAT.search(q):
            continue
        if PRAISE_PAT.search(q) and not PAIN_ANCHOR_PAT.search(q):
            continue
        out.append(r)
    return out
