"""
Block-dropping PII scrubber for Product Radar v4 (§3.9).
Never stores raw PII. Any sentence/line/block containing PII is dropped entirely.
"""

import re
from typing import Tuple, List

PII_PATTERNS = {
    "email": re.compile(r"[A-Za-z0-9_.+-]+@[A-Za-z0-9-]+\.[A-Za-z0-9-.]+"),
    "upi_id": re.compile(r"\b[A-Za-z0-9._-]{2,}@(?:okicici|oksbi|okhdfcbank|okaxis|ybl|ibl|axl|paytm|upi|apl|icici|sbi|hdfcbank)\b", re.IGNORECASE),
    "phone_intl": re.compile(r"(?:\+\d{1,3}[\s.-](?:\(\d{2,4}\)|\d{2,4})[\s.-]\d{3,5}[\s.-]\d{4}\b|\(\d{2,4}\)[\s.-]?\d{3,5}[\s.-]\d{4}\b)"),
    "phone_in_mobile": re.compile(r"(?<!\d)(?:\+91[-.\s]?)?[6-9]\d{9}(?!\d)"),
    "phone_dash": re.compile(r"\d{3,4}[-.\s]\d{4}\b"),
    "pan_card": re.compile(r"\b[A-Z]{5}[0-9]{4}[A-Z]\b"),
    "aadhaar": re.compile(r"\b\d{4}[\s-]\d{4}[\s-]\d{4}\b"),
    "ifsc": re.compile(r"\b[A-Z]{4}0[A-Z0-9]{6}\b"),
    "credit_card": re.compile(r"\b(?:\d{4}[\s-]?){3}\d{4}\b"),
    "user_handle": re.compile(r"(?:^|\s)(?:u/[A-Za-z0-9_-]{2,}|@[A-Za-z0-9_.-]{3,})"),
    "user_profile_url": re.compile(r"https?://[^\s]+/(?:u|user|users|profile)/[A-Za-z0-9_.-]+", re.IGNORECASE),
}

DROP_KEYS = {"author", "username", "user_name", "email", "phone", "mobile", "handle", "user_id", "reviewer_name"}


def detect_pii_types(text: str) -> List[str]:
    if not text:
        return []
    found = []
    for name, pat in PII_PATTERNS.items():
        if pat.search(text):
            found.append(name)
    return found


def scrub_text(text: str) -> Tuple[str, List[str]]:
    """
    Block-dropping scrubber: splits text by newlines, drops any line/block
    containing PII, and returns (cleaned_text, list_of_pii_types_dropped).
    """
    if not text:
        return "", []
    dropped_types = set()
    kept_lines = []
    for line in text.splitlines():
        types = detect_pii_types(line)
        if types:
            dropped_types.update(types)
        else:
            kept_lines.append(line)
    return "\n".join(kept_lines), sorted(dropped_types)


def scrub_record(record: dict) -> Tuple[dict, int]:
    """
    Recursively scrubs a dict/JSON record:
    - Drops keys in DROP_KEYS.
    - Scrubs string values using block-dropping.
    Returns (cleaned_record, num_fields_or_blocks_dropped).
    """
    cleaned = {}
    dropped = 0
    for k, v in record.items():
        if k.lower() in DROP_KEYS:
            dropped += 1
            continue
        if isinstance(v, str):
            clean_v, types = scrub_text(v)
            if types:
                dropped += len(types)
            cleaned[k] = clean_v
        elif isinstance(v, dict):
            sub_clean, sub_drop = scrub_record(v)
            cleaned[k] = sub_clean
            dropped += sub_drop
        elif isinstance(v, list):
            new_list = []
            for item in v:
                if isinstance(item, dict):
                    sc, sd = scrub_record(item)
                    new_list.append(sc)
                    dropped += sd
                elif isinstance(item, str):
                    sv, st = scrub_text(item)
                    if st:
                        dropped += len(st)
                    new_list.append(sv)
                else:
                    new_list.append(item)
            cleaned[k] = new_list
        else:
            cleaned[k] = v
    return cleaned, dropped
