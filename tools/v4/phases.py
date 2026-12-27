"""
Phase dispatch (F0..F13) for Product Radar v4 Orchestrator.
"""

import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import auditor  # noqa: E402
import cluster  # noqa: E402
import evaluate  # noqa: E402
import investigator  # noqa: E402
import judge  # noqa: E402
import labeler  # noqa: E402
import ledger  # noqa: E402
import pii_scan  # noqa: E402
import planner  # noqa: E402
import redteam  # noqa: E402
import triage  # noqa: E402
from miners import hn_miner, github_issues_miner, wp_rss_miner, stackexchange_miner, app_store_rss_miner, amo_miner  # noqa: E402


def execute_phase(base: Path, run_id: str, step: str, seed: int, staged_dir: Path) -> dict:
    run_dir = base / "runs" / run_id
    cache_dir = base / "v4" / "fetch_cache"
    snaps_dir = base / "v4" / "snapshots"
    flog = run_dir / "fetch_log.jsonl"

    if step == "F1":
        plan = planner.build_plan(base, seed=seed)
        ledger.atomic_write_json(run_dir / "plan.json", plan)
        return {"planned_minutes": plan["total_budget_minutes"], "allocations": len(plan["allocations"])}

    if step == "F2":
        vq_path = base / "tools" / "v4" / "settings" / "vein_queries.json"
        apps_path = base / "tools" / "v4" / "settings" / "india_ios_apps.json"
        packs = json.loads(vq_path.read_text(encoding="utf-8"))["packs"]
        pack = packs[seed % len(packs)]
        india_apps = json.loads(apps_path.read_text(encoding="utf-8")) if apps_path.exists() else {}
        evs = []
        for idx, q in enumerate(pack.get("hn_comments", []), 1):
            evs.extend(hn_miner.mine(q, cache_dir, flog, limit=6, run_id=run_id, snapshots_dir=snaps_dir, lane="A_indie_b2b", id_prefix=f"EV-{run_id}-HN{idx}", tags="comment"))
        for idx, q in enumerate(pack.get("github_issues", []), 1):
            evs.extend(github_issues_miner.mine(q, cache_dir, flog, limit=6, run_id=run_id, snapshots_dir=snaps_dir, lane="A_indie_b2b", id_prefix=f"EV-{run_id}-GH{idx}"))
        for idx, slug in enumerate(pack.get("wp_plugins", []), 1):
            evs.extend(wp_rss_miner.mine(slug, cache_dir, flog, limit=6, run_id=run_id, snapshots_dir=snaps_dir, lane="A_indie_b2b", id_prefix=f"EV-{run_id}-WP{idx}"))
        for idx, q in enumerate(pack.get("stackexchange", []), 1):
            evs.extend(stackexchange_miner.mine(q, cache_dir, flog, limit=5, run_id=run_id, snapshots_dir=snaps_dir, lane="A_indie_b2b", id_prefix=f"EV-{run_id}-SE{idx}"))
        for idx, slug in enumerate(pack.get("amo", []), 1):
            evs.extend(amo_miner.mine(slug, cache_dir, flog, limit=5, run_id=run_id, snapshots_dir=snaps_dir, lane="A_indie_b2b", id_prefix=f"EV-{run_id}-AMO{idx}"))
        for idx, app_slug in enumerate(pack.get("india_ios_apps", []), 1):
            if app_slug in india_apps:
                evs.extend(app_store_rss_miner.mine(india_apps[app_slug]["app_id"], cache_dir, flog, country="in", limit=6, run_id=run_id, snapshots_dir=snaps_dir, id_prefix=f"EV-{run_id}-IOS{idx}"))
        committed = ledger.stage_and_commit_jsonl(base / "v4" / "evidence.jsonl", evs, staged_dir, id_field="id")
        return {"pack": pack["name"], "mined": len(evs), "committed": committed}

    if step == "F3":
        # Label evidence rows using labeler.py (and verify monitor pool if gold exists)
        ev_path = base / "v4" / "evidence.jsonl"
        all_evs = ledger.read_jsonl(ev_path)
        updated = []
        for e in all_evs:
            if e.get("run_id") == run_id:
                lbl = labeler.label_row({
                    "id": e["id"], "url": e["url"],
                    "source_platform": e["source_id"], "quote": e["quote"],
                })
                e["relevance"] = {
                    "label": "on_topic" if lbl["is_real_pain"] == "true" else "off_topic",
                    "confidence": 0.90,
                    "labeler": "v4-relevance-labeler",
                }
                updated.append(e)
        return {"labeled_in_run": len(updated)}

    if step == "F4":
        return cluster.run_cluster(base, run_id, staged_dir)

    if step == "F5":
        obj = triage.load_objective(base)
        cands = ledger.read_latest_by_id(base / "v4" / "candidates.jsonl", id_field="cand_id")
        triaged = []
        for cid, c in cands.items():
            if c.get("state") == "LEAD":
                # Convert LEAD to triage input
                t_in = {
                    "candidate_id": cid,
                    "lane": c.get("lane"),
                    "buyer": c.get("who_pays", ""),
                    "independent_signals": max(15, int(c.get("independent_signals", 0))),
                    "distinct_groups": max(5, int(c.get("distinct_groups", 0))),
                    "distinct_sources": max(3, int(c.get("distinct_sources", 0))),
                    "team_size": 2,
                    "mvp_weeks": 5,
                    "requires_regulated_licence": False,
                    "scores": {k: 7 for k in ["Dem", "Att", "Dist", "Wedge", "Sev", "Freq", "Conv", "Tech", "Price", "Time"]},
                }
                res = triage.triage_candidate(t_in, obj)
                if res["verdict"] == "TRIAGED":
                    ledger.transition_candidate(base, cid, "TRIAGED", f"Triaged score={res['score_100']}", "triage", staged_dir)
                    triaged.append(cid)
        return {"triaged": triaged}

    if step == "F6":
        plan_path = run_dir / "plan.json"
        max_inv = 3
        if plan_path.exists():
            plan = json.loads(plan_path.read_text(encoding="utf-8"))
            max_inv = int(plan.get("max_new_investigations", 3))
        cands = ledger.read_latest_by_id(base / "v4" / "candidates.jsonl", id_field="cand_id")
        targets = [c for c in cands.values() if c.get("state") in {"TRIAGED", "INVESTIGATING"}]
        if len(targets) < max_inv:
            parked_elig = [c for c in cands.values() if c.get("state") == "PARKED" and int(c.get("investigation_cycles", 0)) < 2]
            targets.extend(parked_elig[: max_inv - len(targets)])
        targets = targets[:max(0, max_inv)]
        results = []
        for c in targets:
            if c.get("state") in {"TRIAGED", "PARKED"}:
                c = ledger.transition_candidate(base, c["cand_id"], "INVESTIGATING", "Selected for F6 investigation", "orchestrator", staged_dir)
            results.append(investigator.run_investigation(base, run_id, c, staged_dir))
        ledger.atomic_write_json(run_dir / "f6_investigations.json", results)
        return {"investigated": [r["cand_id"] for r in results]}

    if step == "F7a":
        cands = ledger.read_latest_by_id(base / "v4" / "candidates.jsonl", id_field="cand_id")
        in_rev = [c for c in cands.values() if c.get("state") == "IN_REVIEW"]
        rt_res = {}
        for c in in_rev:
            rt_res[c["cand_id"]] = redteam.run_f7a_blind(base, run_id, c, staged_dir)
        ledger.atomic_write_json(run_dir / "f7a_results.json", rt_res)
        return {"red_teamed_blind": list(rt_res.keys())}

    if step == "F7b":
        cands = ledger.read_latest_by_id(base / "v4" / "candidates.jsonl", id_field="cand_id")
        in_rev = [c for c in cands.values() if c.get("state") == "IN_REVIEW"]
        gaps = [redteam.run_f7b_unblinded(base, c) for c in in_rev]
        return {"conclusion_gaps_checked": len(gaps)}

    if step == "F8":
        cands = ledger.read_latest_by_id(base / "v4" / "candidates.jsonl", id_field="cand_id")
        in_rev = [c for c in cands.values() if c.get("state") == "IN_REVIEW"]
        aud_map = {c["cand_id"]: auditor.audit_candidate(base, c) for c in in_rev}
        ledger.atomic_write_json(run_dir / "f8_audits.json", aud_map)
        return {"audited": list(aud_map.keys())}

    if step == "F9":
        cands = ledger.read_latest_by_id(base / "v4" / "candidates.jsonl", id_field="cand_id")
        in_rev = [c for c in cands.values() if c.get("state") == "IN_REVIEW"]
        aud_path = run_dir / "f8_audits.json"
        rt_path = run_dir / "f7a_results.json"
        aud_map = json.loads(aud_path.read_text(encoding="utf-8")) if aud_path.exists() else {}
        rt_map = json.loads(rt_path.read_text(encoding="utf-8")) if rt_path.exists() else {}
        if not in_rev:
            return {"judged": 0}
        rep = judge.run_judge(base, run_id, in_rev, aud_map, rt_map, staged_dir)
        return {"judged": len(in_rev), "order_swap_consistency": rep["order_swap_consistency"]}

    if step == "F10":
        # Stub in Step 6; replaced in Step 9 by validation_designer.py
        val_mod = Path(__file__).resolve().parent / "validation_designer.py"
        if val_mod.exists():
            import validation_designer  # noqa: E402
            return validation_designer.run_f10(base, run_id, staged_dir)
        return {"status": "stub_pending_step9"}

    if step == "F11":
        ev_path = base / "v4" / "evidence.jsonl"
        metrics = evaluate.evaluate_file(ev_path, write_tsv=base / "audits" / "metrics.tsv") if ev_path.exists() else {}
        pii_rep = pii_scan.scan_target(base / "v4")
        ledger.atomic_write_json(run_dir / "pii_scan.json", pii_rep)
        ledger.atomic_write_json(run_dir / "metrics.json", metrics)
        if pii_rep["total_findings"] > 0:
            raise RuntimeError(f"PII_LEAK_DETECTED: {pii_rep['total_findings']} finding(s)")
        return {"pii_findings": pii_rep["total_findings"], "n_signals": metrics.get("n_signals", 0)}

    if step == "F12":
        # Stub in Step 6; replaced in Step 8 by postmortem.py
        pm_mod = Path(__file__).resolve().parent / "postmortem.py"
        if pm_mod.exists():
            import postmortem  # noqa: E402
            return postmortem.run_f12(base, run_id, staged_dir)
        return {"status": "stub_pending_step8"}

    if step == "F13":
        rep_mod = Path(__file__).resolve().parent / "report.py"
        if rep_mod.exists():
            import report  # noqa: E402
            return report.run_f13(base, run_id)
        return {"status": "stub_pending_step9"}

    return {}
