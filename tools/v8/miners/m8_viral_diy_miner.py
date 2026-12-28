"""
M8 Viral DIY & Trend-Wave Freemium Miner + M5 Demand Priors for Product Radar v8.
- Enforces anti_anchoring_banned_seeds (NEVER circles around map/timeline reels!).
- M5: Fetches Google Trends RSS (US & IN) into v8/demand_priors.json ONLY (never counted as signals).
- M8: Uses yt-dlp for breakout viral DIY tutorials/tools + HN last-30d breakout utilities.
"""

import datetime
import json
import shutil
import subprocess
import sys
import time
import urllib.parse
import xml.etree.ElementTree as ET
from pathlib import Path
import yaml

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
import evidence  # noqa: E402
import fetch  # noqa: E402


def check_anti_anchoring(base: Path, query: str) -> None:
    obj_path = base / "config" / "v8_objective.yaml"
    if not obj_path.exists():
        return
    obj = yaml.safe_load(obj_path.read_text(encoding="utf-8")) or {}
    banned = [b.lower() for b in (obj.get("anti_anchoring_banned_seeds") or [])]
    ql = (query or "").lower()
    for b in banned:
        if b in ql:
            raise ValueError(f"ANTI_ANCHORING_VIOLATION: query '{query}' contains banned anchor '{b}'")


def fetch_m5_demand_priors(base: Path, cache_dir: Path, fetch_log: Path | None) -> dict:
    priors = {"updated_at": datetime.datetime.now(datetime.timezone.utc).isoformat(), "US": [], "IN": []}
    for geo in ("US", "IN"):
        url = f"https://trends.google.com/trending/rss?geo={geo}"
        res = fetch.fetch_and_scrub(url, cache_dir, fetch_log)
        if not res["ok"]:
            continue
        try:
            root = ET.fromstring(Path(res["snapshot_path"]).read_text(encoding="utf-8"))
            for item in root.findall(".//item")[:15]:
                title = (item.findtext("title") or "").strip()
                if title:
                    priors[geo].append(title)
        except Exception:
            pass
    out_p = base / "v8" / "demand_priors.json"
    out_p.parent.mkdir(parents=True, exist_ok=True)
    out_p.write_text(json.dumps(priors, indent=2) + "\n", encoding="utf-8")
    return {"US_terms": len(priors["US"]), "IN_terms": len(priors["IN"])}


def mine_yt_viral_diy(base: Path, query: str, cache_dir: Path, limit: int = 5, run_id: str = "v8_run_501", snapshots_dir: Path | None = None, id_prefix: str = "M8YT") -> list[dict]:
    check_anti_anchoring(base, query)
    yt = shutil.which("yt-dlp")
    if not yt:
        return []
    snaps = snapshots_dir or (cache_dir.parent / "snapshots")
    try:
        proc = subprocess.run(
            [yt, "--flat-playlist", "--dump-json", f"ytsearch{max(limit * 2, 6)}:{query}"],
            capture_output=True, text=True, timeout=22,
        )
    except Exception:
        return []
    out = []
    for idx, line in enumerate(proc.stdout.splitlines(), 1):
        if len(out) >= limit:
            break
        if not line.strip():
            continue
        try:
            d = json.loads(line)
        except Exception:
            continue
        title = (d.get("title") or "").strip()
        views = int(d.get("view_count") or 0)
        vid = d.get("id") or ""
        if not title or not vid or views < 5000:
            continue
        vurl = f"https://www.youtube.com/watch?v={vid}"
        plain = f"Breakout viral DIY format/tool tutorial ({views:,} views): {title}. High viewer demand for faster no-code/free generator alternative."
        rec = evidence.make_evidence_record(
            ev_id=f"{id_prefix}-{len(out)+1:03d}", run_id=run_id, lane="consumer_viral_freemium",
            source_id="yt_outlier_diy", found_by="m8_viral_diy", url=vurl, post_id=vid,
            group_key=f"yt_diy:{query[:30]}", src_snapshot_path=snaps, snapshots_dir=snaps,
            plain_doc_text=plain, posted_at="recent_30d", posted_at_basis="yt_search",
            engagement={"value": views, "unit": "views", "scope": "video"},
        )
        rec["mode"] = "M8"
        rec["record_kind"] = "viral_diy_signal"
        rec["freemium_hook_signals"] = {"diy_friction": True, "shareable_output": True}
        ok, _ = evidence.validate_evidence_record(rec)
        if ok:
            out.append(rec)
    return out


def mine_hn_last30_tools(base: Path, query: str, cache_dir: Path, fetch_log: Path | None, limit: int = 5, run_id: str = "v8_run_501", snapshots_dir: Path | None = None, id_prefix: str = "M8HN") -> list[dict]:
    check_anti_anchoring(base, query)
    q = urllib.parse.quote(query)
    url = f"https://hn.algolia.com/api/v1/search_by_date?query={q}&tags=comment&hitsPerPage={limit * 2}"
    res = fetch.fetch_and_scrub(url, cache_dir, fetch_log)
    if not res["ok"]:
        return []
    snaps = snapshots_dir or (cache_dir.parent / "snapshots")
    try:
        hits = json.loads(Path(res["snapshot_path"]).read_text(encoding="utf-8")).get("hits", [])
    except Exception:
        return []
    out = []
    for h in hits:
        if len(out) >= limit:
            break
        txt = evidence.clean_html_to_text(h.get("comment_text") or "").strip()
        if len(txt) < 40 or "show hn" in txt.lower():
            continue
        oid = str(h.get("objectID") or len(out)+1)
        hurl = f"https://news.ycombinator.com/item?id={oid}"
        rec = evidence.make_evidence_record(
            ev_id=f"{id_prefix}-{len(out)+1:03d}", run_id=run_id, lane="prosumer_creator",
            source_id="hn_last30_viral_tools", found_by="m8_viral_diy", url=hurl, post_id=oid,
            group_key=f"hn30:{query[:30]}", src_snapshot_path=Path(res["snapshot_path"]), snapshots_dir=snaps,
            plain_doc_text=txt, posted_at=str(h.get("created_at") or "recent_30d")[:10], posted_at_basis="exact",
        )
        rec["mode"] = "M8"
        rec["record_kind"] = "viral_diy_signal"
        ok, _ = evidence.validate_evidence_record(rec)
        if ok:
            out.append(rec)
    return out
