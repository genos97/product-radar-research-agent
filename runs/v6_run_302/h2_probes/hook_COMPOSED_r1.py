"""Editable c8 middleware plugin: drops clear noise, 4-5 star praise, short stubs, and vendor replies."""
import re

PROMO_AND_NOISE = (
    "show hn: i built",
    "show hn: we built",
    "we built a",
    "i launched",
    "how i built a",
    "top 10 tools",
    "best software for",
    "sign up today",
    "free trial now",
    "announcing our new",
    "check out my new",
    "merchants say",
    "wordfence.com/threat-intel",
    "preventdefault()",
    "this.state.",
    "<td style=",
    "border-right:",
    "recordisabovefold",
)

VENDOR_PROMO_PAT = re.compile(
    r"\bwe (?:make|offer|sell) (?:a|an) (?:saas|tool|app|platform|monitor|service)\b",
    re.IGNORECASE,
)

PRAISE_SUBSTRINGS = (
    "(5 stars)",
    "(4 stars)",
    "5/5 stars",
    "4/5 stars",
    "great plugin",
    "best plugin",
    "best app",
    "love this",
    "works seamlessly",
    "works great",
    "awesome tool",
    "highly recommend",
    "thank you for this plugin",
)

HARD_PAIN_GUARD = (
    "broken",
    "error",
    "refund",
    "charged twice",
    "double charged",
    "overcharged",
    "overpaying",
    "deducted",
    "locked out",
    "doesn't work",
    "not working",
    "stopped working",
    "chargeback",
    "dispute",
    "late fee",
    "late payment fee",
)

VENDOR_REPLY_PREFIXES = (
    "thank you for",
    "thanks for",
    "hi there",
    "we apologize",
    "we are sorry",
    "our support team",
    "please reach out",
    "we appreciate your feedback",
    "glad to hear",
)

LISTICLE_VS_PAT = re.compile(r"\bvs\.?\s+.{1,60}\bin\s+202\d\b", re.IGNORECASE)
PR_OR_RELEASE_PAT = re.compile(r"/pull/\d+|/releases/tag/", re.IGNORECASE)


def filter_mined_rows(rows: list[dict]) -> list[dict]:
    out = []
    for r in rows:
        if not isinstance(r, dict):
            continue
        q = (r.get("quote") or "").strip()
        u = (r.get("url") or "").strip()
        if len(q) < 40:
            continue
        if u and PR_OR_RELEASE_PAT.search(u):
            continue
        ql = q.lower()
        if ql.startswith(VENDOR_REPLY_PREFIXES):
            continue
        if any(tok in ql for tok in PROMO_AND_NOISE):
            continue
        if VENDOR_PROMO_PAT.search(q) or LISTICLE_VS_PAT.search(q):
            continue
        if any(p in ql for p in PRAISE_SUBSTRINGS) and not any(h in ql for h in HARD_PAIN_GUARD):
            continue
        out.append(r)
    return out
