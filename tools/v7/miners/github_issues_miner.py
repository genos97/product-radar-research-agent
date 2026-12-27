"""GitHub Public Issues v4 miner (extracts title + body, strictly excludes /pull/ PRs)."""
import json
import sys
import urllib.parse
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
import evidence  # noqa: E402
import fetch  # noqa: E402


def mine(
    query: str,
    cache_dir: Path,
    fetch_log: Path | None = None,
    limit: int = 10,
    run_id: str = "run_101",
    snapshots_dir: Path | None = None,
    found_by: str = "miner",
    lane: str = "A_indie_b2b",
    id_prefix: str = "GH",
    source_id: str | None = None,
) -> list[dict]:
    q = urllib.parse.quote(f"{query} -is:pr")
    url = f"https://api.github.com/search/issues?q={q}&per_page={limit}"
    res = fetch.fetch_and_scrub(url, cache_dir, fetch_log)
    if not res["ok"]:
        return []
    snaps = snapshots_dir or (cache_dir.parent / "snapshots")
    try:
        data = json.loads(Path(res["snapshot_path"]).read_text(encoding="utf-8"))
    except Exception:
        return []
    out = []
    for idx, item in enumerate(data.get("items", [])[:limit]):
        title = (item.get("title") or "").strip()
        body = evidence.clean_html_to_text(item.get("body") or "")
        html_url = item.get("html_url") or ""
        if not title or not html_url or "/pull/" in html_url.lower():
            continue
        plain = f"{title}. {body[:1500]}".strip() if body else title
        repo_url = item.get("repository_url") or "github"
        repo_key = repo_url.split("/repos/")[-1] if "/repos/" in repo_url else "github"
        rec = evidence.make_evidence_record(
            ev_id=f"{id_prefix}-{idx+1:03d}",
            run_id=run_id,
            lane=lane,
            source_id=source_id or ("github_india_smb" if lane == "B_india_consumer_smb" else "github_issues"),
            found_by=found_by,
            url=html_url,
            post_id=str(item.get("id", idx + 1)),
            group_key=f"gh:{repo_key}",
            src_snapshot_path=Path(res["snapshot_path"]),
            snapshots_dir=snaps,
            plain_doc_text=plain,
            posted_at=(item.get("created_at") or "unknown")[:10],
            posted_at_basis="exact",
            engagement={"value": item.get("comments", 0), "unit": "replies", "scope": "post"},
        )
        ok, _ = evidence.validate_evidence_record(rec)
        if ok:
            out.append(rec)
    return out
