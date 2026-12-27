"""
Context-Aware Buyer Money Verifier for Product Radar v5.
Eliminates false positives from v4:
- Strips 'works fine' / 'worked fine' / 'is fine' BEFORE checking penalty/fine terms.
- Rejects macro VC/M&A/valuation numbers ($1.8B, $50M, 50M-100M) from buyer spend.
- Requires verbatim basis_quote inside the scrubbed quote.
"""

import re

BENIGN_FINE_PAT = re.compile(
    r"\b(?:works|worked|working|looks|looked|seems|is|was|runs|ran|just|totally|completely|all|everything)\s+fine\b|\bfine\s+(?:for|with|on|in|locally)\b",
    re.IGNORECASE,
)
MACRO_DOLLAR_PAT = re.compile(
    r"\b(?:valuation|acquired|market cap|series [a-d]|goldman|ipo|burn(?:ing)?\s+[^\s]{0,20}(?:m|b|million|billion))\b|\$\s?\d+(?:\.\d+)?\s?(?:m|b|mn|bn|million|billion)\b",
    re.IGNORECASE,
)

BENIGN_SUBSCRIPTION_PAT = re.compile(
    r"\b(?:woocommerce|razorpay|stripe|paypal|shopify)\s+subscriptions?\b|\bsubscriptions?\s+(?:plugin|api|webhook|module|extension|feature|event)\b|\bevent\s+subscription\b",
    re.IGNORECASE,
)

PAYS_TOOL_PAT = re.compile(
    r"(?:\$\s?\d+(?:[.,]\d+)?(?:/(?:mo|month|yr|year|seat|user))?|€\s?\d+(?:[.,]\d+)?|\beur\s?\d+(?:[.,]\d+)?|£\s?\d+(?:[.,]\d+)?|\bgbp\s?\d+(?:[.,]\d+)?|\₹\s?\d+(?:[.,]\d+)?|\brs\.?\s?\d+(?:[.,]\d+)?|\binr\s?\d+(?:[.,]\d+)?|\bpaid\s+(?:\$|€|£|₹|rs\.?)\s?\d+|\bpay(?:ing|s)?\s+(?:\$|€|£|₹|rs\.?)\s?\d+|(?:billed|charged)\s+(?:me\s+)?(?:\$|€|£|₹)\s?\d+|per month|(?:charged|billed|paid|cost|fee|subscription).{0,35}for (?:just )?(?:one|a) month|/mo\b|/yr\b|annual fee|(?:pay|paying|paid|cost|costs|price|pricing|bill|billing|charge|charged|renew|renewal|cancel|expensive|monthly|annual|per\s+month|per\s+year|\$\d+|€\d+|£\d+|₹\d+).{0,25}\bsubscription\b|\bsubscription\b.{0,25}(?:fee|cost|price|pricing|plan|tier|hike|increase|charge|billed|auto-?renew|\$\d+|€\d+|£\d+|₹\d+)|paid plan|pro plan|pricing tier|costs?\s+(?:\$|€|£|₹)\d+|license fee|pricing hike|price increase|auto-?debited|auto-?renewed|charged\s+(?:\$|€|£|₹)\d+)",
    re.IGNORECASE,
)
MICRO_INR_FEE_PAT = re.compile(
    r"(?:additional|service|platform|convenience)\s+(?:charge|fee)\s*(?:of\s*)?(?:₹|rs\.?)\s?[1-9]\d?\b|(?:₹|rs\.?)\s?(?:[1-9]|1\d)\s+(?:service|platform|extra|convenience)\s+(?:charge|fee)",
    re.IGNORECASE,
)
PAYS_PERSON_PAT = re.compile(
    r"\b(?:hire(?:d)?\s+(?:a|an|someone|my)\s*(?:ca|accountant|va|freelancer|agency|developer|bookkeeper)?|pay(?:ing)?\s+(?:a|an|someone|my\s+ca|accountant|va|freelancer|agency|bookkeeper)|outsource[ds]?|hiring\s+(?:[a-z]+\s+){0,3}(?:payroll|bookkeep\w*|billing|accountant|finance|reconcil\w*|revops|compliance|ops|full-time ops))\b",
    re.IGNORECASE,
)
LOSES_MONEY_PAT = re.compile(
    r"\b(?:lost money|lost\s+\$\d+|lost\s+₹\d+|late\s+fine|paid\s+a\s+fine|fined\s+(?:\$|₹)\d+|penalty|penalties|no refund|refund\s+(?:not|never|stuck|delay|refused|pending)|failed\s+refund|chargeback|frozen\s+(?:account|funds)|overcharged|charged twice|double charged|scammed|money\s+(?:debited|deducted|stuck)|amount\s+(?:debited|deducted)|forfeited|billing\s+(?:error|issue))\b",
    re.IGNORECASE,
)
WOULD_PAY_PAT = re.compile(
    r"\b(?:i'?d pay|would pay|willing to pay|happy to pay|take my money|pay for a tool)\b",
    re.IGNORECASE,
)


def verify_money_signal(quote: str, is_real_pain: bool = True) -> dict:
    q = (quote or "").strip()
    if not q or not is_real_pain:
        return {"type": "none", "amount": None, "currency": None, "basis_quote": ""}

    # Neutralize benign 'works fine' & plugin-feature 'Subscription' phrases on a masked copy
    masked = BENIGN_FINE_PAT.sub(" ", q)
    masked = BENIGN_SUBSCRIPTION_PAT.sub(" ", masked)
    if MACRO_DOLLAR_PAT.search(masked) and not re.search(r"\b(?:i pay|we pay|my bill|per month|/mo|subscription|refund|debited|overcharged)\b", masked, re.I):
        return {"type": "none", "amount": None, "currency": None, "basis_quote": ""}

    if MICRO_INR_FEE_PAT.search(masked) and not re.search(r"(?:\$|€|£|subscription|refund|debited|overcharg)", masked, re.I):
        return {"type": "none", "amount": None, "currency": None, "basis_quote": ""}

    for pat, mtype in (
        (PAYS_PERSON_PAT, "pays_person"),
        (LOSES_MONEY_PAT, "loses_money"),
        (WOULD_PAY_PAT, "would_pay"),
        (PAYS_TOOL_PAT, "pays_tool"),
    ):
        m = pat.search(masked)
        if m:
            basis = m.group(0).strip()
            # Ensure basis appears verbatim in original q (case-insensitive check, extract exact slice from q)
            idx = q.lower().find(basis.lower())
            if idx == -1:
                continue
            exact_basis = q[idx : idx + len(basis)]
            ql = q.lower()
            if "₹" in q or "rs." in ql or "inr" in ql:
                currency = "INR"
            elif "€" in q or "eur " in ql:
                currency = "EUR"
            elif "£" in q or "gbp " in ql:
                currency = "GBP"
            elif "$" in q:
                currency = "USD"
            else:
                currency = None
            return {
                "type": mtype,
                "amount": None,
                "currency": currency,
                "basis_quote": exact_basis,
            }

    return {"type": "none", "amount": None, "currency": None, "basis_quote": ""}
