"""Block-dropping & JSON-aware PII scrubber for Product Radar v9."""

import re

EMAIL_PAT = re.compile(r"[a-zA-Z0-9_.+-]+@[a-zA-Z0-9-]+\.[a-zA-Z0-9-.]+")
PHONE_PAT = re.compile(r"(?:\+\d{1,3}[-.\s]?)?(?:\(\d{2,4}\)[-.\s]?)?\d{3,4}[-.\s]\d{4}\b|(?<!\d)(?:\+91[-.\s]?)?[6-9]\d{9}(?!\d)")
PAN_PAT = re.compile(r"\b[A-Z]{5}\d{4}[A-Z]\b")
AADHAAR_PAT = re.compile(r"\b\d{4}[- ]\d{4}[- ]\d{4}\b")
IFSC_PAT = re.compile(r"\b[A-Z]{4}0[A-Z0-9]{6}\b")
CARD_PAT = re.compile(r"\b\d{4}[- ]?\d{4}[- ]?\d{4}[- ]?\d{4}\b")
HANDLE_PAT = re.compile(r"(?:^|\s)(?:u/[a-zA-Z0-9_-]{2,}|@[a-zA-Z0-9_.-]{3,})")

PII_PATTERNS = [
    ("EMAIL", EMAIL_PAT),
    ("PHONE", PHONE_PAT),
    ("PAN", PAN_PAT),
    ("AADHAAR", AADHAAR_PAT),
    ("IFSC", IFSC_PAT),
    ("CARD", CARD_PAT),
    ("HANDLE", HANDLE_PAT),
]

DROP_JSON_KEYS = {
    "author", "author_name", "username", "user_name", "user", "email",
    "phone", "mobile", "address", "ip", "ip_address", "profile_url", "author_url",
}


def scrub_text(text: str) -> tuple[str, list[str]]:
    if not text:
        return "", []
    out_blocks = []
    dropped: set[str] = set()
    for block in text.splitlines():
        hit = False
        for name, rx in PII_PATTERNS:
            if rx.search(block):
                dropped.add(name)
                hit = True
        if not hit:
            out_blocks.append(block)
    return "\n".join(out_blocks), sorted(dropped)


def scrub_record(obj) -> tuple[object, int]:
    dropped_cnt = 0
    if isinstance(obj, dict):
        cleaned = {}
        for k, v in obj.items():
            if str(k).lower() in DROP_JSON_KEYS:
                dropped_cnt += 1
                continue
            cv, d = scrub_record(v)
            dropped_cnt += d
            cleaned[k] = cv
        return cleaned, dropped_cnt
    if isinstance(obj, list):
        out = []
        for item in obj:
            ci, d = scrub_record(item)
            dropped_cnt += d
            out.append(ci)
        return out, dropped_cnt
    if isinstance(obj, str):
        s, dlist = scrub_text(obj)
        return s, len(dlist)
    return obj, 0
