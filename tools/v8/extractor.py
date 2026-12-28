"""
Problem-Atom Extractor & Weighted Money Evidence (F3) for Product Radar v8.
Extracts:
- problem_atom: buyer_role, task_verb, object_noun, jurisdiction_or_platform, failure_mode, consequence, current_workaround, current_spend
- workflow_key: normalized tuple string for cross-mode joins
- money_weight (Part 5.3): self_built_workaround=5.0, pays_person=5.0, quantified_loss=4.0,
  switched_tools=3.0, feature_request=2.0, generic_complaint=1.0, price_only_complaint=0.5
- costs_time & payer_present flags
"""

import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import money_verifier  # noqa: E402
import pain_classifier  # noqa: E402

BUYER_PATTERNS = [
    (re.compile(r"\b(?:shopify|woocommerce|d2c|e-?commerce|store owner|merchant|seller)\b", re.I), "ecommerce_merchant"),
    (re.compile(r"\b(?:accountant|bookkeeper|ca firm|cpa|payroll|finance ops|revops|gst|gstr|tax)\b", re.I), "finance_ops_smb"),
    (re.compile(r"\b(?:creator|editor|youtuber|instagram|reels|shorts|tiktok|capcut|video)\b", re.I), "creator_prosumer"),
    (re.compile(r"\b(?:developer|engineer|devops|llm|openai|api|github|npm|mcp)\b", re.I), "software_builder"),
    (re.compile(r"\b(?:traveler|flight|hotel|makemytrip|goibibo|cleartrip|airline|dgca|irctc)\b", re.I), "traveler_consumer"),
    (re.compile(r"\b(?:courier|shiprocket|rto|cod|weight dispute|delivery|awb)\b", re.I), "d2c_logistics_ops"),
    (re.compile(r"\b(?:indiamart|justdial|buylead|b2b supplier|wholesaler)\b", re.I), "india_b2b_seller"),
    (re.compile(r"\b(?:upi|autopay|mandate|phonepe|paytm|razorpay|bharatpe|bank|chargeback|payout)\b", re.I), "payments_operator"),
]

TASK_VERBS = [
    (re.compile(r"\b(?:reconcil|match|audit|verify|check)\b", re.I), "reconcile"),
    (re.compile(r"\b(?:convert|export|parse|extract|generate|render|animate|visualiz)\b", re.I), "convert_generate"),
    (re.compile(r"\b(?:refund|dispute|appeal|claim|recover|chargeback)\b", re.I), "recover_dispute"),
    (re.compile(r"\b(?:automate|sync|integrate|webhook|migrate|backup)\b", re.I), "automate_sync"),
    (re.compile(r"\b(?:cancel|downgrade|suppress|clean|monitor|alert|track)\b", re.I), "monitor_control"),
    (re.compile(r"\b(?:file|comply|invoice|gst|tax|payroll|onboard|kyc)\b", re.I), "comply_file"),
]

OBJECT_PATTERNS = [
    (re.compile(r"\b(?:invoice|e-?invoice|ksef|xrechnung|peppol|gstr|gst|receipt|pdf)\b", re.I), "invoices_tax"),
    (re.compile(r"\b(?:reel|short|video|animation|subtitle|caption|template|audio|thumbnail)\b", re.I), "video_visuals"),
    (re.compile(r"\b(?:refund|cancellation|chargeback|payout|settlement|mandate|autopay)\b", re.I), "refunds_payouts"),
    (re.compile(r"\b(?:weight|courier|awb|rto|cod|shipment|tracking)\b", re.I), "shipping_disputes"),
    (re.compile(r"\b(?:billing|subscription|tier|profile|seat|pricing|renewal)\b", re.I), "saas_billing"),
    (re.compile(r"\b(?:payroll|bookkeep|spreadsheet|excel|bank statement|ledger)\b", re.I), "ledger_payroll"),
    (re.compile(r"\b(?:lead|inquiry|buylead|spam|crm|email|deliverability)\b", re.I), "leads_crm"),
    (re.compile(r"\b(?:login|2fa|oauth|kyc|account|api|mcp|webhook)\b", re.I), "auth_api_ops"),
]

SELF_BUILT_PAT = re.compile(
    r"\b(?:built a script|wrote a script|python script|ffmpeg|excel macro|google sheets|workaround|github repo|npm package|self-?hosted|cron job|open source tool|diy|custom script|template)\b",
    re.I,
)
SWITCHED_PAT = re.compile(r"\b(?:switched from|migrated from|moved to|alternative to|replaced .* with|left .* for)\b", re.I)
FEATURE_REQ_PAT = re.compile(r"\b(?:i wish there was|why is there no|please add|feature request|should support|missing feature|need an option)\b", re.I)
PRICE_ONLY_PAT = re.compile(r"\b(?:too expensive|overpriced|price hike|price increase|cost too much|greedy|money grab)\b", re.I)
COSTS_TIME_PAT = re.compile(r"\b(?:\d+\s*(?:hours?|hrs?|days?|weeks?|months?)|every (?:single )?(?:day|week|month)|takes me hours|manually|tedious|wasting time)\b", re.I)


def detect_jurisdiction(ev: dict, text: str) -> str:
    tl = text.lower()
    if ev.get("country") == "IN" or any(k in tl for k in ("india", "upi", "gst", "rbi", "sebi", "inr", "₹", "shiprocket", "indiamart", "dgca")):
        return "IN"
    if any(k in tl for k in ("eu ", "europe", "ksef", "xrechnung", "peppol", "lucid", "gdpr", "eur", "€")):
        return "EU"
    if any(k in tl for k in ("shopify", "quickbooks", "klaviyo", "stripe", "us ", "federal register", "$")):
        return "US_GLOBAL"
    return "GLOBAL"


def score_money_weight(ev: dict, text: str, money_res: dict) -> dict:
    mode = ev.get("mode", "M7")
    mtype = money_res.get("type", "none")
    if mode == "M1":
        return {"money_class": "shift_non_money", "money_weight": 0.0, "is_price_only": False, "payer_present": False}
    if mode == "M4" or SELF_BUILT_PAT.search(text):
        return {"money_class": "self_built_workaround", "money_weight": 5.0, "is_price_only": False, "payer_present": True}
    if mode == "M3" or mtype == "pays_person":
        return {"money_class": "pays_person", "money_weight": 5.0, "is_price_only": False, "payer_present": True}
    if mtype == "loses_money" or (mtype == "pays_tool" and re.search(r"(?:\$|€|£|₹|rs\.?)\s?\d+", text, re.I)):
        return {"money_class": "quantified_loss_or_spend", "money_weight": 4.0, "is_price_only": False, "payer_present": True}
    if SWITCHED_PAT.search(text):
        return {"money_class": "switched_tools", "money_weight": 3.0, "is_price_only": False, "payer_present": True}
    if FEATURE_REQ_PAT.search(text):
        return {"money_class": "feature_request", "money_weight": 2.0, "is_price_only": False, "payer_present": False}
    if PRICE_ONLY_PAT.search(text) and mtype == "none":
        return {"money_class": "price_only_complaint", "money_weight": 0.5, "is_price_only": True, "payer_present": False}
    if mtype != "none":
        return {"money_class": "pays_tool_unquantified", "money_weight": 3.0, "is_price_only": False, "payer_present": True}
    return {"money_class": "generic_complaint", "money_weight": 1.0, "is_price_only": bool(PRICE_ONLY_PAT.search(text)), "payer_present": False}


def extract_problem_atom(ev: dict) -> dict:
    text = f"{ev.get('group_key', '')} {ev.get('quote', '')}".strip()
    quote = ev.get("quote", "")

    buyer_role = "smb_operator"
    for pat, label in BUYER_PATTERNS:
        if pat.search(text):
            buyer_role = label
            break

    task_verb = "manage_workflow"
    for pat, label in TASK_VERBS:
        if pat.search(text):
            task_verb = label
            break

    object_noun = "operations"
    for pat, label in OBJECT_PATTERNS:
        if pat.search(text):
            object_noun = label
            break

    jurisdiction = detect_jurisdiction(ev, text)
    pain_res = pain_classifier.classify_pain(ev.get("url", ""), quote)
    is_pain = pain_res["is_real_pain"] or ev.get("mode") in {"M1", "M3", "M4", "M8"}
    money_res = ev.get("money") or money_verifier.verify_money_signal(quote, is_real_pain=is_pain)
    mw = score_money_weight(ev, quote, money_res)

    time_m = COSTS_TIME_PAT.search(quote)
    costs_time = bool(time_m)
    time_phrase = time_m.group(0).strip() if time_m else ""

    workflow_key = f"{buyer_role}|{task_verb}|{object_noun}|{jurisdiction}"
    atom = {
        "buyer_role": buyer_role,
        "task_verb": task_verb,
        "object_noun": object_noun,
        "jurisdiction_or_platform": jurisdiction,
        "failure_mode": pain_res.get("reason", "workflow_friction"),
        "consequence": "money_loss_or_manual_labor" if mw["money_weight"] >= 3.0 else "workflow_friction",
        "current_workaround": "self_built_or_manual" if mw["money_weight"] >= 4.0 else "vendor_or_none",
        "current_spend": money_res.get("basis_quote") or ("hiring_or_workaround" if mw["money_weight"] >= 4.0 else "none"),
    }

    enriched = dict(ev)
    enriched["problem_atom"] = atom
    enriched["workflow_key"] = workflow_key
    enriched["money_weight"] = mw["money_weight"]
    enriched["money_class"] = mw["money_class"]
    enriched["is_price_only"] = mw["is_price_only"]
    enriched["payer_present"] = mw["payer_present"]
    enriched["costs_time"] = costs_time
    enriched["time_phrase"] = time_phrase
    if not enriched.get("relevance"):
        enriched["relevance"] = {"label": "on_topic" if is_pain else pain_res["label"], "reason": pain_res["reason"], "confidence": 0.9, "labeler": "v8_extractor"}
    return enriched
