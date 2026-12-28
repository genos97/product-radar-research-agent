"""M4 Self-Built Workarounds Miner for Product Radar v8 (GitHub Repos, npm Registry, StackOverflow)."""
import json
import sys
import urllib.parse
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
import evidence  # noqa: E402
import fetch  # noqa: E402


def _make_workaround_rec(ev_id: str, run_id: str, source_id: str, url: str, post_id: str, group_key: str, snap: Path, snaps_dir: Path, plain: str, posted_at: str) -> dict | None:
    rec = evidence.make_evidence_record(
        ev_id=ev_id, run_id=run_id, lane="prosumer_creator", source_id=source_id, found_by="m4_workarounds",
        url=url, post_id=post_id, group_key=group_key, src_snapshot_path=snap, snapshots_dir=snaps_dir,
        plain_doc_text=plain, posted_at=posted_at, posted_at_basis="api_field",
    )
    rec["mode"] = "M4"
    rec["record_kind"] = "workaround_signal"
    ok, _ = evidence.validate_evidence_record(rec)
    return rec if ok else None


def mine_github_repos(query: str, cache_dir: Path, fetch_log: Path | None, limit: int = 5, run_id: str = "v8_run_501", snapshots_dir: Path | None = None, id_prefix: str = "M4GH") -> list[dict]:
    q = urllib.parse.quote(query)
    url = f"https://api.github.com/search/repositories?q={q}&sort=updated&per_page={limit}"
    res = fetch.fetch_and_scrub(url, cache_dir, fetch_log)
    if not res["ok"]:
        return []
    snaps = snapshots_dir or (cache_dir.parent / "snapshots")
    try:
        items = json.loads(Path(res["snapshot_path"]).read_text(encoding="utf-8")).get("items", [])
    except Exception:
        return []
    out = []
    for it in items[:limit]:
        name = (it.get("full_name") or "").strip()
        desc = (it.get("description") or "").strip()
        rurl = it.get("html_url") or url
        stars = it.get("stargazers_count", 0)
        if not name or not desc:
            continue
        plain = f"Self-built GitHub workaround repo ({stars} stars): {name} — {desc}".strip()
        rec = _make_workaround_rec(f"{id_prefix}-{len(out)+1:03d}", run_id, "github_repos", rurl, str(it.get("id") or name), f"ghrepo:{query[:30]}", Path(res["snapshot_path"]), snaps, plain, str(it.get("pushed_at") or "unknown")[:10])
        if rec:
            out.append(rec)
    return out


def mine_npm(query: str, cache_dir: Path, fetch_log: Path | None, limit: int = 5, run_id: str = "v8_run_501", snapshots_dir: Path | None = None, id_prefix: str = "M4NPM") -> list[dict]:
    q = urllib.parse.quote(query)
    url = f"https://registry.npmjs.org/-/v1/search?text={q}&size={limit}"
    res = fetch.fetch_and_scrub(url, cache_dir, fetch_log)
    if not res["ok"]:
        return []
    snaps = snapshots_dir or (cache_dir.parent / "snapshots")
    try:
        objs = json.loads(Path(res["snapshot_path"]).read_text(encoding="utf-8")).get("objects", [])
    except Exception:
        return []
    out = []
    for idx, obj in enumerate(objs[:limit], 1):
        pkg = obj.get("package", {})
        name = (pkg.get("name") or "").strip()
        desc = (pkg.get("description") or "").strip()
        purl = (pkg.get("links") or {}).get("npm") or f"https://www.npmjs.com/package/{name}"
        if not name or not desc:
            continue
        plain = f"Self-built npm workaround script '{name}': {desc}".strip()
        rec = _make_workaround_rec(f"{id_prefix}-{len(out)+1:03d}", run_id, "npm_registry_search", purl, name, f"npm:{query[:30]}", Path(res["snapshot_path"]), snaps, plain, str(pkg.get("date") or "unknown")[:10])
        if rec:
            out.append(rec)
    return out


def mine_stackexchange_workarounds(tag_query: str, cache_dir: Path, fetch_log: Path | None, limit: int = 5, run_id: str = "v8_run_501", snapshots_dir: Path | None = None, id_prefix: str = "M4SE") -> list[dict]:
    q = urllib.parse.quote(tag_query)
    url = f"https://api.stackexchange.com/2.3/questions?order=desc&sort=votes&tagged={q}&site=stackoverflow&pagesize={limit}"
    res = fetch.fetch_and_scrub(url, cache_dir, fetch_log)
    if not res["ok"]:
        return []
    snaps = snapshots_dir or (cache_dir.parent / "snapshots")
    try:
        items = json.loads(Path(res["snapshot_path"]).read_text(encoding="utf-8")).get("items", [])
    except Exception:
        return []
    out = []
    for it in items[:limit]:
        title = evidence.clean_html_to_text(it.get("title") or "").strip()
        link = it.get("link") or url
        qid = str(it.get("question_id") or len(out)+1)
        plain = f"Manual engineering workaround question (score={it.get('score', 0)}): {title}"
        rec = _make_workaround_rec(f"{id_prefix}-{len(out)+1:03d}", run_id, "stackexchange_questions", link, qid, f"se:{tag_query}", Path(res["snapshot_path"]), snaps, plain, "recent")
        if rec:
            out.append(rec)
    return out
