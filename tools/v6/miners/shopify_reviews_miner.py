"""Shopify App Store 1-2 Star Reviews v6 miner (in-memory HTML parse -> scrubbed plain snapshots)."""
import hashlib
import os
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
import evidence  # noqa: E402
import fetch  # noqa: E402
import pain_classifier  # noqa: E402

TRUNCATE_BLOCK_PAT = re.compile(r"data-truncate-content-copy[^>]*>(.*?)</div>", re.DOTALL | re.IGNORECASE)
VENDOR_REPLY_PAT = re.compile(r"^(?:thank you for|thanks for|hi there|we apologize|we are sorry|our support team|please reach out)", re.I)


def mine(
    app_slug: str,
    cache_dir: Path,
    fetch_log: Path | None = None,
    limit: int = 8,
    run_id: str = "v6_run_301",
    snapshots_dir: Path | None = None,
    found_by: str = "miner",
    lane: str = "A_indie_b2b",
    id_prefix: str = "SHOP",
) -> list[dict]:
    url = f"https://apps.shopify.com/{app_slug}/reviews?ratings%5B%5D=1&ratings%5B%5D=2"
    res = fetch.fetch_html_in_memory(url, fetch_log)
    if not res["ok"]:
        return []
    snaps = snapshots_dir or (cache_dir.parent / "snapshots")
    raw_html = res["html"]

    blocks = TRUNCATE_BLOCK_PAT.findall(raw_html)
    extracted_clean = []
    out = []
    for idx, block_html in enumerate(blocks):
        if len(out) >= limit:
            break
        plain = re.sub(r"\s+", " ", evidence.clean_html_to_text(block_html)).strip()
        if len(plain) < 40 or plain.startswith("Merchants say"):
            continue
        if VENDOR_REPLY_PAT.search(plain):
            continue
        p_res = pain_classifier.classify_pain(url, plain)
        if not p_res["is_real_pain"]:
            continue
        rec = evidence.make_evidence_record(
            ev_id=f"{id_prefix}-{len(out)+1:03d}",
            run_id=run_id,
            lane=lane,
            source_id="shopify_app_reviews",
            found_by=found_by,
            url=f"https://apps.shopify.com/{app_slug}/reviews",
            post_id=f"{app_slug}-{idx+1}",
            group_key=f"shopify:{app_slug}",
            src_snapshot_path=Path(snaps),
            snapshots_dir=snaps,
            plain_doc_text=plain,
        )
        ok, _ = evidence.validate_evidence_record(rec)
        if ok:
            out.append(rec)
            extracted_clean.append(rec["quote"])

    if extracted_clean:
        cache_dir.mkdir(parents=True, exist_ok=True)
        h = hashlib.sha256(url.encode("utf-8")).hexdigest()[:16]
        tmp = cache_dir / f"{h}.txt.tmp"
        tmp.write_text("\n".join(extracted_clean) + "\n", encoding="utf-8")
        os.replace(tmp, cache_dir / f"{h}.txt")
    return out
