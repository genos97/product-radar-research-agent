"""
Compliance-enforcing HTTP fetch & verified-snapshot layer for Product Radar v9.
- Checks robots.txt before fetching (caches per host).
- Enforces >= 2.0s rate limit per domain.
- Never bypasses login walls (401/403) or CAPTCHA challenges.
- Scrubs PII unconditionally before saving snapshots to disk.
- Maintains v9/snapshots/url_index.json for verbatim quote-in-snapshot verification.
"""

import datetime
import hashlib
import json
import os
import sys
import time
import urllib.parse
import urllib.robotparser
from pathlib import Path
import requests

sys.path.insert(0, str(Path(__file__).resolve().parent))
import ledger  # noqa: E402
import pii_scan  # noqa: E402
import scrubber  # noqa: E402

SAFE_INT_KEYS = {"id", "question_id", "answer_id", "account_id", "objectID", "created_at_i"}
USER_AGENT = "ProductRadarV9/1.0 (+research; respects-robots)"
MIN_DELAY_SEC = 2.0
_LAST_FETCH_BY_HOST: dict[str, float] = {}
_ROBOTS_CACHE: dict[str, urllib.robotparser.RobotFileParser] = {}


def utc_now() -> str:
    return datetime.datetime.now(datetime.timezone.utc).isoformat()


def _strip_pii_scan_from_obj(obj, parent_key: str = ""):
    if isinstance(obj, str):
        out = obj
        for _, regex in pii_scan.SCAN_RULES:
            out = regex.sub("", out)
        return out
    if isinstance(obj, bool):
        return obj
    if isinstance(obj, int):
        if parent_key not in SAFE_INT_KEYS and any(rx.search(str(obj)) for _, rx in pii_scan.SCAN_RULES):
            return 0
        return obj
    if isinstance(obj, float):
        if any(rx.search(str(obj)) for _, rx in pii_scan.SCAN_RULES):
            return round(obj, 2)
        return obj
    if isinstance(obj, list):
        return [_strip_pii_scan_from_obj(x, parent_key) for x in obj]
    if isinstance(obj, dict):
        return {k: _strip_pii_scan_from_obj(v, str(k)) for k, v in obj.items()}
    return obj


def _log_fetch(fetch_log_path: Path | None, rec: dict) -> None:
    if not fetch_log_path:
        return
    fetch_log_path.parent.mkdir(parents=True, exist_ok=True)
    with open(fetch_log_path, "a", encoding="utf-8") as f:
        f.write(json.dumps({"ts": utc_now(), **rec}, ensure_ascii=False) + "\n")


def _index_snapshot(base: Path, url: str, snap_path: Path, sha: str, source_label: str) -> None:
    idx_path = base / "v9" / "snapshots" / "url_index.json"
    idx = json.loads(idx_path.read_text(encoding="utf-8")) if idx_path.exists() else {}
    idx[url] = {
        "snapshot_path": str(snap_path),
        "sha256": sha,
        "retrieved_at": utc_now(),
        "source_label": source_label,
    }
    ledger.atomic_write_json(idx_path, idx)


def check_robots(url: str, timeout: float = 10.0) -> tuple[bool, float]:
    parsed = urllib.parse.urlparse(url)
    base_url = f"{parsed.scheme}://{parsed.netloc}"
    if base_url not in _ROBOTS_CACHE:
        rp = urllib.robotparser.RobotFileParser()
        robots_url = f"{base_url}/robots.txt"
        try:
            resp = requests.get(robots_url, headers={"User-Agent": USER_AGENT}, timeout=timeout)
            if resp.status_code == 200:
                rp.parse(resp.text.splitlines())
            elif resp.status_code in (401, 403):
                rp.parse(["User-agent: *", "Disallow: /"])
            else:
                rp.parse([])
        except Exception:
            rp.parse([])
        _ROBOTS_CACHE[base_url] = rp

    rp = _ROBOTS_CACHE[base_url]
    allowed = rp.can_fetch(USER_AGENT, url)
    crawl_delay = rp.crawl_delay(USER_AGENT) or rp.crawl_delay("*") or 0.0
    return allowed, max(MIN_DELAY_SEC, float(crawl_delay))


def enforce_rate_limit(host: str, delay_sec: float) -> None:
    now = time.monotonic()
    last = _LAST_FETCH_BY_HOST.get(host, 0.0)
    wait = (last + delay_sec) - now
    if wait > 0:
        time.sleep(wait)
    _LAST_FETCH_BY_HOST[host] = time.monotonic()


def is_blocked_body(status_code: int, text: str) -> str | None:
    if status_code in (401, 403, 429):
        return f"http_{status_code}"
    lower = text[:4000].lower()
    if "cf-browser-verification" in lower or "just a moment..." in lower or "g-recaptcha" in lower or "hcaptcha" in lower:
        return "bot_challenge_or_captcha"
    return None


def fetch_and_scrub(
    url: str,
    cache_dir: Path,
    fetch_log_path: Path | None = None,
    timeout: float = 15.0,
    ignore_robots: bool = False,
    base: Path | None = None,
    source_label: str = "fetch",
) -> dict:
    parsed = urllib.parse.urlparse(url)
    host = parsed.netloc

    if not ignore_robots:
        allowed, delay = check_robots(url, timeout=timeout)
        if not allowed:
            res = {"ok": False, "url": url, "status": "robots_disallowed", "snapshot_path": None, "dropped_pii": []}
            _log_fetch(fetch_log_path, res)
            return res
    else:
        delay = MIN_DELAY_SEC

    enforce_rate_limit(host, delay)

    try:
        resp = requests.get(url, headers={"User-Agent": USER_AGENT}, timeout=timeout)
    except Exception as e:
        res = {"ok": False, "url": url, "status": f"request_error:{type(e).__name__}", "snapshot_path": None, "dropped_pii": []}
        _log_fetch(fetch_log_path, res)
        return res

    block_reason = is_blocked_body(resp.status_code, resp.text)
    if block_reason:
        res = {"ok": False, "url": url, "status": f"blocked:{block_reason}", "snapshot_path": None, "dropped_pii": []}
        _log_fetch(fetch_log_path, res)
        return res

    if resp.status_code >= 400:
        res = {"ok": False, "url": url, "status": f"http_{resp.status_code}", "snapshot_path": None, "dropped_pii": []}
        _log_fetch(fetch_log_path, res)
        return res

    ctype = (resp.headers.get("Content-Type") or "").lower()
    if "json" in ctype or resp.text.lstrip().startswith(("{", "[")):
        try:
            parsed_json = json.loads(resp.text)
            if isinstance(parsed_json, dict):
                cleaned_obj, n_drop = scrubber.scrub_record(parsed_json)
            elif isinstance(parsed_json, list):
                cleaned_obj = []
                n_drop = 0
                for item in parsed_json:
                    if isinstance(item, dict):
                        c_item, d = scrubber.scrub_record(item)
                        cleaned_obj.append(c_item)
                        n_drop += d
                    else:
                        cleaned_obj.append(item)
            else:
                cleaned_obj, n_drop = parsed_json, 0
            cleaned_obj = _strip_pii_scan_from_obj(cleaned_obj)
            cleaned_text = json.dumps(cleaned_obj, indent=2, ensure_ascii=False)
            dropped_types = [f"json_dropped:{n_drop}"] if n_drop else []
        except Exception:
            cleaned_text, dropped_types = scrubber.scrub_text(resp.text)
            cleaned_text = _strip_pii_scan_from_obj(cleaned_text)
    else:
        cleaned_text, dropped_types = scrubber.scrub_text(resp.text)
        for _, rx in pii_scan.SCAN_RULES:
            cleaned_text = rx.sub("", cleaned_text)

    url_hash = hashlib.sha256(url.encode("utf-8")).hexdigest()[:16]
    cache_dir.mkdir(parents=True, exist_ok=True)
    snap_path = cache_dir / f"{url_hash}.txt"
    tmp_path = cache_dir / f"{url_hash}.txt.tmp"
    with open(tmp_path, "w", encoding="utf-8") as f:
        f.write(cleaned_text)
    os.replace(tmp_path, snap_path)

    sha = hashlib.sha256(cleaned_text.encode("utf-8")).hexdigest()
    if base is not None:
        _index_snapshot(base, url, snap_path, sha, source_label)

    res = {
        "ok": True,
        "url": url,
        "status": f"http_{resp.status_code}",
        "snapshot_path": str(snap_path),
        "sha256": sha,
        "bytes": len(cleaned_text.encode("utf-8")),
        "dropped_pii": dropped_types,
    }
    _log_fetch(fetch_log_path, res)
    return res


def save_verified_text_snapshot(url: str, text: str, base: Path, source_label: str = "agent_browse") -> dict:
    """Scrubs & stores text retrieved by the agent (e.g. search_web / obscura) so validate.py can verify quotes verbatim."""
    cleaned_text, dropped = scrubber.scrub_text(text or "")
    cleaned_text = _strip_pii_scan_from_obj(cleaned_text)
    sha = hashlib.sha256(cleaned_text.encode("utf-8")).hexdigest()
    snaps_dir = base / "v9" / "snapshots"
    snaps_dir.mkdir(parents=True, exist_ok=True)
    snap_path = snaps_dir / f"{sha[:24]}.txt"
    if not snap_path.exists():
        tmp = snap_path.with_suffix(".txt.tmp")
        with open(tmp, "w", encoding="utf-8") as f:
            f.write(cleaned_text)
        os.replace(tmp, snap_path)
    _index_snapshot(base, url, snap_path, sha, source_label)
    return {"ok": True, "url": url, "snapshot_path": str(snap_path), "sha256": sha, "dropped_pii": dropped}
