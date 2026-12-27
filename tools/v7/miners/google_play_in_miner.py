"""Google Play India Public Reviews v6 miner (in-memory HTML parse -> scrubbed plain snapshots)."""
import hashlib
import json
import os
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
import evidence  # noqa: E402
import fetch  # noqa: E402
import pain_classifier  # noqa: E402

QUOTED_REVIEW_PAT = re.compile(r'"((?:[^"\\]|\\.){45,600})"')
NOISE_JS_PAT = re.compile(r"(?:https?://|play\.google|googleusercontent|function\s*\(|var\s+|px;|rgb\(|aria-|data-|android\.|com\.|widget|tooltip|button|menu|privacy policy|terms of service|recordisabovefold|<src:|img element|webkit|viewport|<br\s*/?>|</div>|curated collections|bug fixes|what'?s new|performance improvements|minor fixes|ui enhancements)", re.I)


def mine(
    package_id: str,
    cache_dir: Path,
    fetch_log: Path | None = None,
    limit: int = 10,
    run_id: str = "v7_run_301",
    snapshots_dir: Path | None = None,
    found_by: str = "miner",
    id_prefix: str = "GPLAY",
) -> list[dict]:
    url = f"https://play.google.com/store/apps/details?id={package_id}&hl=en_IN&gl=IN"
    res = fetch.fetch_html_in_memory(url, fetch_log)
    if not res["ok"]:
        return []
    snaps = snapshots_dir or (cache_dir.parent / "snapshots")
    raw_html = res["html"]

    seen_txt = set()
    extracted_clean = []
    out = []
    for idx, m in enumerate(QUOTED_REVIEW_PAT.finditer(raw_html)):
        if len(out) >= limit:
            break
        raw_s = m.group(1)
        if NOISE_JS_PAT.search(raw_s):
            continue
        try:
            decoded = json.loads(f'"{raw_s}"')
        except Exception:
            decoded = raw_s.replace('\\"', '"').replace("\\n", " ")
        clean_s = re.sub(r"\s+", " ", decoded).strip()
        if len(clean_s) < 45 or clean_s.count(" ") < 6:
            continue
        if clean_s in seen_txt:
            continue
        p_res = pain_classifier.classify_pain(url, clean_s)
        if not p_res["is_real_pain"]:
            continue
        seen_txt.add(clean_s)
        rec = evidence.make_evidence_record(
            ev_id=f"{id_prefix}-{len(out)+1:03d}",
            run_id=run_id,
            lane="B_india_consumer_smb",
            source_id="google_play_in",
            found_by=found_by,
            url=url,
            post_id=f"gp-{package_id}-{idx+1}",
            group_key=f"gplay:in:{package_id}",
            src_snapshot_path=Path(snaps),
            snapshots_dir=snaps,
            plain_doc_text=clean_s,
            country="IN",
            country_basis="store_country",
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
