"""
Evidence schema & quote-in-snapshot verifier for Product Radar v5 (§3.1).
Uses pain_classifier + money_verifier + strict PII line-drop before snapshot save.
"""

import datetime
import hashlib
import html
import os
import re
import sys
import unicodedata
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import money_verifier  # noqa: E402
import pain_classifier  # noqa: E402
import pii_scan  # noqa: E402
import scrubber  # noqa: E402

REQUIRED_FIELDS = ("id", "source_id", "url", "quote", "snapshot_path", "lane")
HTML_TAG_PAT = re.compile(r"<[^>]+>")
MONEY_FOCUS_PAT = re.compile(
    r"(?:\$\s?\d+|€\s?\d+|£\s?\d+|\₹\s?\d+|rs\.?\s?\d+|inr\s?\d+|/mo\b|/yr\b|per month|subscription|refund|deducted|charged|billed\s|penalty|overcharg|overpay|paying for|paid plan|price hike|lost money|would pay|hire a|hiring\s)",
    re.IGNORECASE,
)


def norm_ws(text: str) -> str:
    s = unicodedata.normalize("NFKC", text or "").lower()
    return re.sub(r"\s+", " ", s).strip()


def clean_html_to_text(raw: str) -> str:
    txt = html.unescape(raw or "")
    txt = re.sub(r"<br\s*/?>|</p>|</div>|</li>", "\n", txt, flags=re.IGNORECASE)
    txt = HTML_TAG_PAT.sub(" ", txt)
    return txt


def scrub_strict_text(raw_text: str) -> str:
    cleaned, _ = scrubber.scrub_text(raw_text)
    safe_lines = []
    for line in cleaned.splitlines():
        has_pii = False
        for _, regex in pii_scan.SCAN_RULES:
            for m in regex.finditer(line):
                ctx = line[max(0, m.start() - 10) : min(len(line), m.end() + 20)]
                if not pii_scan.ALLOW_CONTEXT.search(ctx):
                    has_pii = True
                    break
            if has_pii:
                break
        if not has_pii:
            safe_lines.append(line)
    return "\n".join(safe_lines)


def extract_best_window(plain_text: str, max_len: int = 285) -> str:
    single = re.sub(r"\s+", " ", plain_text or "").strip()
    if len(single) <= max_len:
        return single
    m = MONEY_FOCUS_PAT.search(single)
    if not m:
        return single[:max_len].rsplit(" ", 1)[0] or single[:max_len]
    center = m.start()
    start = max(0, center - 100)
    if start > 0:
        sp = single.find(" ", start)
        if sp != -1 and sp < center:
            start = sp + 1
    end = min(len(single), start + max_len)
    if end < len(single):
        sp_end = single.rfind(" ", start, end)
        if sp_end > center:
            end = sp_end
    return single[start:end].strip()


def sha256_file(path: Path) -> str:
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(65536), b""):
            h.update(chunk)
    return h.hexdigest()


def ensure_snapshot_in_store(src_snap: Path, snapshots_dir: Path) -> tuple[str, str]:
    digest = sha256_file(src_snap)
    snapshots_dir.mkdir(parents=True, exist_ok=True)
    dest = snapshots_dir / f"{digest}.txt"
    if not dest.exists():
        tmp = snapshots_dir / f"{digest}.txt.tmp"
        tmp.write_text(src_snap.read_text(encoding="utf-8", errors="replace"), encoding="utf-8")
        os.replace(tmp, dest)
    return str(dest), digest


def save_plain_snapshot(plain_text: str, snapshots_dir: Path) -> tuple[str, str, str]:
    safe_text = scrub_strict_text(plain_text)
    safe_single = re.sub(r"\s+", " ", safe_text).strip()
    digest = hashlib.sha256(safe_single.encode("utf-8")).hexdigest()
    snapshots_dir.mkdir(parents=True, exist_ok=True)
    dest = snapshots_dir / f"{digest}.txt"
    if not dest.exists():
        tmp = snapshots_dir / f"{digest}.txt.tmp"
        tmp.write_text(safe_single + "\n", encoding="utf-8")
        os.replace(tmp, dest)
    return str(dest), digest, safe_single


def make_evidence_record(
    ev_id: str,
    run_id: str,
    lane: str,
    source_id: str,
    found_by: str,
    url: str,
    post_id: str,
    group_key: str,
    src_snapshot_path: Path,
    snapshots_dir: Path,
    quote: str = "",
    plain_doc_text: str | None = None,
    posted_at: str = "unknown",
    posted_at_basis: str = "api_field",
    author_type: str = "unknown",
    country: str = "unknown",
    country_basis: str = "unknown",
    engagement: dict | None = None,
) -> dict:
    if plain_doc_text is not None:
        snap_str, digest, snap_single = save_plain_snapshot(plain_doc_text, snapshots_dir)
        clean_q = extract_best_window(snap_single, max_len=285)
    else:
        clean_q = re.sub(r"\s+", " ", scrub_strict_text(quote)).strip()[:285]
        snap_str, digest = ensure_snapshot_in_store(src_snap=src_snapshot_path, snapshots_dir=snapshots_dir)
        snap_single = Path(snap_str).read_text(encoding="utf-8", errors="replace")

    snap_norm = norm_ws(snap_single)
    in_snap = bool(clean_q) and (norm_ws(clean_q) in snap_norm)

    pain_res = pain_classifier.classify_pain(url, clean_q)
    money_res = money_verifier.verify_money_signal(clean_q, is_real_pain=pain_res["is_real_pain"])
    if money_res["type"] != "none" and money_res["basis_quote"] and norm_ws(money_res["basis_quote"]) not in snap_norm:
        money_res = {"type": "none", "amount": None, "currency": None, "basis_quote": ""}

    dedup_raw = f"{norm_ws(clean_q)[:120]}|{group_key}"
    dedup_key = hashlib.sha256(dedup_raw.encode("utf-8")).hexdigest()[:16]

    return {
        "id": ev_id,
        "rev": 1,
        "run_id": run_id,
        "lane": lane,
        "source_id": source_id,
        "found_by": found_by,
        "url": url,
        "post_id": str(post_id),
        "group_key": str(group_key),
        "retrieved_at": datetime.datetime.now(datetime.timezone.utc).isoformat(),
        "snapshot_path": snap_str,
        "snapshot_sha256": digest,
        "quote": clean_q,
        "quote_in_snapshot": in_snap,
        "posted_at": posted_at or "unknown",
        "posted_at_basis": posted_at_basis,
        "author_type": author_type,
        "country": country,
        "country_basis": country_basis,
        "engagement": engagement or {"value": 0, "unit": "unknown", "scope": "post"},
        "money": money_res,
        "relevance": {
            "label": pain_res["label"],
            "reason": pain_res["reason"],
            "confidence": 0.90,
            "labeler": "v5_pain_classifier",
        },
        "pii_checked": True,
        "dedup_key": dedup_key,
    }


def validate_evidence_record(rec: dict, base_dir: Path | None = None) -> tuple[bool, list[str]]:
    errors = []
    for field in REQUIRED_FIELDS:
        if not rec.get(field):
            errors.append(f"missing_field:{field}")

    quote = str(rec.get("quote", ""))
    if len(quote) > 350:
        errors.append("quote_too_long")

    for k, v in rec.items():
        if isinstance(v, str):
            pii = scrubber.detect_pii_types(v)
            if pii:
                errors.append(f"pii_detected_in_{k}:{','.join(pii)}")

    snap_raw = rec.get("snapshot_path")
    snap_text = ""
    if snap_raw:
        snap_path = Path(snap_raw)
        if not snap_path.is_absolute() and base_dir:
            snap_path = base_dir / snap_path
        if not snap_path.exists():
            errors.append(f"snapshot_missing:{snap_raw}")
        else:
            snap_text = norm_ws(snap_path.read_text(encoding="utf-8", errors="replace"))
            if quote and norm_ws(quote) not in snap_text:
                errors.append("quote_not_in_snapshot")

    m = rec.get("money", {})
    m_type = str(m.get("type", "none"))
    basis = str(m.get("basis_quote", "")).strip()
    if m_type != "none":
        if not basis:
            errors.append("missing_money_basis_quote")
        elif snap_text and norm_ws(basis) not in snap_text:
            errors.append("basis_quote_not_in_snapshot")

    return len(errors) == 0, errors
