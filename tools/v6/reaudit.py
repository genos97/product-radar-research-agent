"""
Auto-Reaudit & Stale-Signal Purger (F0b) for Product Radar v6.
Detects changes in (pain_classifier.py, money_verifier.py, semantic_cluster.py),
re-evaluates all v6/evidence.jsonl rows, and purges stale/FP attachments from
non-VALIDATED candidates in v6/candidates.jsonl.
"""

import hashlib
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import ledger  # noqa: E402
import money_verifier  # noqa: E402
import pain_classifier  # noqa: E402
import semantic_cluster  # noqa: E402

WATCHED_FILES = (
    "tools/v6/pain_classifier.py",
    "tools/v6/money_verifier.py",
    "tools/v6/semantic_cluster.py",
)


def compute_classifier_fingerprint(base: Path) -> str:
    h = hashlib.sha256()
    for rel in WATCHED_FILES:
        p = base / rel
        if p.exists():
            h.update(p.read_bytes())
    return h.hexdigest()


def run_reaudit(base: Path, run_id: str, staged_dir: Path, force: bool = False) -> dict:
    fp_path = base / "v6" / "classifier_fingerprint.json"
    current_fp = compute_classifier_fingerprint(base)
    prev_fp = None
    if fp_path.exists():
        prev_fp = json.loads(fp_path.read_text(encoding="utf-8")).get("fingerprint")

    if not force and prev_fp == current_fp:
        return {"reaudited": False, "fingerprint": current_fp[:16], "purged_candidate_refs": 0}

    ev_path = base / "v6" / "evidence.jsonl"
    ev_map = ledger.read_latest_by_id(ev_path, id_field="id")
    updated_evs = []
    for eid, e in ev_map.items():
        p_res = pain_classifier.classify_pain(e.get("url", ""), e.get("quote", ""))
        m_res = money_verifier.verify_money_signal(e.get("quote", ""), is_real_pain=p_res["is_real_pain"])
        old_lbl = e.get("relevance", {}).get("label")
        old_m = e.get("money", {}).get("type")
        if old_lbl != p_res["label"] or old_m != m_res["type"]:
            ne = dict(e)
            ne["rev"] = int(e.get("rev", 1)) + 1
            ne["relevance"] = {"label": p_res["label"], "reason": p_res["reason"], "confidence": 0.90, "labeler": "v6_reaudit"}
            ne["money"] = m_res
            updated_evs.append(ne)
            ev_map[eid] = ne
    if updated_evs:
        ledger.stage_and_commit_jsonl(ev_path, updated_evs, staged_dir, id_field="id")

    # Purge stale/off-topic/cross-lane evidence from non-VALIDATED candidates
    cand_path = base / "v6" / "candidates.jsonl"
    cands = ledger.read_latest_by_id(cand_path, id_field="cand_id")
    purged_refs = 0
    updated_cands = []
    for cid, c in cands.items():
        if c.get("state") == "VALIDATED":
            continue
        old_ids = list(c.get("evidence_ids") or [])
        kept_ids = []
        seen_dk_url = set()
        for eid in old_ids:
            ev = ev_map.get(eid)
            if not ev:
                continue
            if not semantic_cluster.matches_candidate(ev, c):
                purged_refs += 1
                continue
            dk_url = (ev.get("dedup_key", eid), ev.get("url", ""))
            if dk_url in seen_dk_url:
                purged_refs += 1
                continue
            seen_dk_url.add(dk_url)
            kept_ids.append(eid)

        if len(kept_ids) != len(old_ids):
            slug = (c.get("theme_key") or "").split(":")[-1]
            kept_evs = [ev_map[eid] for eid in kept_ids]
            nc = dict(c)
            nc["rev"] = int(c.get("rev", 1)) + 1
            nc["evidence_ids"] = kept_ids
            nc["independent_signals"] = len(kept_ids)
            nc["distinct_groups"] = len({e.get("group_key", e["id"]) for e in kept_evs})
            nc["distinct_sources"] = len({e.get("source_id", "unknown") for e in kept_evs})
            nc["cluster_purity"] = semantic_cluster.compute_cluster_purity(kept_evs, slug)
            updated_cands.append(nc)

    if updated_cands:
        ledger.stage_and_commit_jsonl(cand_path, updated_cands, staged_dir, id_field="cand_id")

    ledger.atomic_write_json(fp_path, {"fingerprint": current_fp, "updated_at": ledger.utc_now(), "run_id": run_id})
    return {
        "reaudited": True,
        "fingerprint": current_fp[:16],
        "updated_evidence": len(updated_evs),
        "updated_candidates": len(updated_cands),
        "purged_candidate_refs": purged_refs,
    }
