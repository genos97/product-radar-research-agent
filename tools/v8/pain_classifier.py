"""
True Pain-Polarity Classifier for Product Radar v5.
Separates genuine user/buyer pain (`on_topic`) from:
- GitHub PRs / release notes (`promo_or_pr`)
- 4-5 star praise (`praise_off_topic`)
- Vendor launch / Show HN / listicle promo (`promo`)
- Macro VC/M&A/valuation news (`news_off_topic`)
- Neutral chatter with no workflow pain (`off_topic`)
Requires positive pain evidence before returning `on_topic`.
"""

import re

PR_OR_RELEASE_URL = re.compile(r"/pull/\d+|/releases/tag/", re.IGNORECASE)
JS_NOISE_PAT = re.compile(r"recordisabovefold|<src:|img element|webkit", re.IGNORECASE)
CHANGELOG_NOISE_PAT = re.compile(
    r"(?:<br\s*/?>|</div>|curated collections|bug fixes|what'?s new|performance improvements|minor fixes|ui enhancements|^\s*\*\s+[A-Z])",
    re.IGNORECASE,
)
PRAISE_PAT = re.compile(
    r"(?:\((?:4|5)\s*stars?\)|(?:4|5)/5\s*stars?|\b(?:great plugin|best plugin|best app|love this|makes .{1,40} much easier|works seamlessly|works great|awesome tool|highly recommend|thank you for this plugin)\b)",
    re.IGNORECASE,
)
PROMO_PAT = re.compile(
    r"\b(?:show hn:\s*(?:i|we)\s+built|we built a|i launched|top 10 tools|best software for|sign up today|free trial now|announcing our new|check out my new)\b",
    re.IGNORECASE,
)
MACRO_NEWS_PAT = re.compile(
    r"\b(?:acquired for|valuation|market cap|ipo filing|series [a-d]\b|goldman sachs values|prosus acquired|burn .{0,25}(?:million|billion|\d+m\b|\d+b\b))\b",
    re.IGNORECASE,
)

PAIN_EVIDENCE_PAT = re.compile(
    r"(?:\b(?:error|bug|broken|breaks|broke|crash(?:es|ed|ing)?|fail(?:s|ed|ing|ure)?|stuck|missing|manual(?:ly)?|workaround|spreadsheet|excel|price (?:hike|increase)|too expensive|can'?t afford|overcharg(?:ed|ing)|overpay(?:ing)?|charged twice|double charged|charge(?:d)? me|didn'?t subscribe|unauthorized charge|bill (?:tripled|doubled|jumped|spiked|skyrocketed)|deducted|no refund|refund (?:not|never|stuck|delay|refused|pending)|refund|refused|locked out|unusable|timeout|timed out|slow|stopped working|doesn'?t work|not working|cannot|can'?t|unable to|frustrat(?:ing|ed)|nightmare|pain|annoying|tedious|hours every|switching from|alternative to|billing (?:issue|error|problem|trap)|trap|hard to cancel|deinstalled|uninstalled|scam|money grab|dispute|chargeback|rejected|suspended|blocked|dropped|mismatch|out of balance|imbalance|leak|penalty|late fine|fined|couldn'?t explain|destroyed my trust|disappointing|pathetic|insane|unexpected charge|auto-?charged|hidden fee|extra charge|double-?billed|never refunded|wasted|still charged|won'?t refund|will not refund)\b|(?:charged|billed)\s+(?:me\s+)?(?:\$|€|£|₹))",
    re.IGNORECASE,
)


def classify_pain(url: str, quote: str) -> dict:
    q = (quote or "").strip()
    u = (url or "").strip()

    if len(q) < 20 or PR_OR_RELEASE_URL.search(u):
        return {"label": "off_topic", "is_real_pain": False, "reason": "pr_or_too_short"}

    if JS_NOISE_PAT.search(q):
        return {"label": "off_topic", "is_real_pain": False, "reason": "js_artifact_noise"}

    if CHANGELOG_NOISE_PAT.search(q):
        return {"label": "off_topic", "is_real_pain": False, "reason": "changelog_html_noise"}

    if PROMO_PAT.search(q):
        return {"label": "promo", "is_real_pain": False, "reason": "vendor_or_show_hn_promo"}

    if MACRO_NEWS_PAT.search(q) and not re.search(r"\b(?:i pay|we pay|my bill|our bill|lost my|refund|invoice)\b", q, re.I):
        return {"label": "news_off_topic", "is_real_pain": False, "reason": "macro_ma_valuation_news"}

    has_pain = bool(PAIN_EVIDENCE_PAT.search(q))
    if PRAISE_PAT.search(q) and not re.search(r"\b(?:broken|error|refund|charged twice|overcharged|deducted|locked out|doesn'?t work|not working|stopped working)\b", q, re.I):
        return {"label": "praise_off_topic", "is_real_pain": False, "reason": "positive_praise_no_pain"}

    if not has_pain:
        return {"label": "off_topic", "is_real_pain": False, "reason": "no_explicit_pain_signal"}

    return {"label": "on_topic", "is_real_pain": True, "reason": "explicit_pain_detected"}
