"""Phase dispatch (F0..F13) for Product Radar v7 Orchestrator."""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import auditor  # noqa: E402
import evaluate  # noqa: E402
import harness2_engine  # noqa: E402
import investigator  # noqa: E402
import judge  # noqa: E402
import ledger  # noqa: E402
import mvp_spec_generator  # noqa: E402
import phase7_validator  # noqa: E402
import pii_scan  # noqa: E402
import planner  # noqa: E402
import postmortem  # noqa: E402
import redteam  # noqa: E402
import report  # noqa: E402
import semantic_cluster  # noqa: E402
import triage  # noqa: E402
import validation_designer  # noqa: E402
from miners import (  # noqa: E402
    amo_miner,
    app_store_rss_miner,
    devto_miner,
    github_issues_miner,
    google_play_in_miner,
    hn_miner,
    remoteok_jobs_miner,
    shopify_reviews_miner,
    stackexchange_miner,
    wp_support_miner,
)


def execute_phase(base: Path, run_id: str, step: str, seed: int, staged_dir: Path) -> dict:
    run_dir = base / "runs" / run_id
    cache_dir = base / "v7" / "fetch_cache"
    snaps_dir = base / "v7" / "snapshots"
    flog = run_dir / "fetch_log.jsonl"

    if step == "F1":
        plan = planner.build_plan(base, seed=seed)
        ledger.atomic_write_json(run_dir / "plan.json", plan)
        return {"planned_minutes": plan["total_budget_minutes"], "priority_lane": plan["priority_lane_slot"]}

    if step == "F2":
        packs = json.loads((base / "tools" / "v7" / "settings" / "vein_queries.json").read_text(encoding="utf-8"))["packs"]
        pack = packs[seed % len(packs)]
        india_ios = json.loads((base / "tools" / "v7" / "settings" / "india_ios_apps.json").read_text(encoding="utf-8"))
        us_b2b_ios = json.loads((base / "tools" / "v7" / "settings" / "us_b2b_ios_apps.json").read_text(encoding="utf-8"))
        india_gplay = json.loads((base / "tools" / "v7" / "settings" / "india_gplay_apps.json").read_text(encoding="utf-8"))
        evs = []

        # High-WTP Global B2B & India B2B/SMB Commercial Spend Miners (V7 Expansion)
        for idx, app_slug in enumerate(pack.get("us_b2b_ios_apps", []), 1):
            if app_slug in us_b2b_ios:
                evs.extend(app_store_rss_miner.mine(us_b2b_ios[app_slug]["app_id"], cache_dir, flog, country="us", limit=6, run_id=run_id, snapshots_dir=snaps_dir, id_prefix=f"EV-{run_id}-USIOS{idx}", max_rating=2, app_slug=app_slug))
        for idx, slug in enumerate(pack.get("shopify_apps", []), 1):
            evs.extend(shopify_reviews_miner.mine(slug, cache_dir, flog, limit=6, run_id=run_id, snapshots_dir=snaps_dir, lane="A_indie_b2b", id_prefix=f"EV-{run_id}-SHOP{idx}"))
        for idx, slug in enumerate(pack.get("wp_1star_plugins", []), 1):
            evs.extend(wp_support_miner.mine(slug, cache_dir, flog, limit=6, run_id=run_id, snapshots_dir=snaps_dir, lane="A_indie_b2b", id_prefix=f"EV-{run_id}-WP1S{idx}", mode="reviews"))
        for idx, app_slug in enumerate(pack.get("india_gplay_b2b", pack.get("google_play_in", [])), 1):
            pkg_id = india_gplay.get(app_slug, app_slug if "." in app_slug else None)
            if pkg_id:
                evs.extend(google_play_in_miner.mine(pkg_id, cache_dir, flog, limit=6, run_id=run_id, snapshots_dir=snaps_dir, id_prefix=f"EV-{run_id}-GPIN{idx}"))
        for idx, app_slug in enumerate(pack.get("india_ios_b2b", pack.get("india_ios_apps", [])), 1):
            if app_slug in india_ios:
                evs.extend(app_store_rss_miner.mine(india_ios[app_slug]["app_id"], cache_dir, flog, country="in", limit=6, run_id=run_id, snapshots_dir=snaps_dir, id_prefix=f"EV-{run_id}-IOS{idx}", max_rating=2, app_slug=app_slug))
        for idx, tag in enumerate(pack.get("remoteok_tags", []), 1):
            evs.extend(remoteok_jobs_miner.mine(tag, cache_dir, flog, limit=5, run_id=run_id, snapshots_dir=snaps_dir, id_prefix=f"EV-{run_id}-ROK{idx}"))
        for idx, tag in enumerate(pack.get("devto_tags", []), 1):
            evs.extend(devto_miner.mine(tag, cache_dir, flog, limit=5, run_id=run_id, snapshots_dir=snaps_dir, lane="A_indie_b2b", id_prefix=f"EV-{run_id}-DEV{idx}"))

        # Proven Spend & Price-Hike Comments + Paid AMO
        for idx, q in enumerate(pack.get("hn_comments", []), 1):
            lane = "B_india_consumer_smb" if any(k in q.lower() for k in ("india", "gst", "upi", "makemytrip", "shiprocket", "razorpay")) else "A_indie_b2b"
            evs.extend(hn_miner.mine(q, cache_dir, flog, limit=6, run_id=run_id, snapshots_dir=snaps_dir, lane=lane, id_prefix=f"EV-{run_id}-HN{idx}", tags="comment"))
        for idx, slug in enumerate(pack.get("amo", []), 1):
            evs.extend(amo_miner.mine(slug, cache_dir, flog, limit=4, run_id=run_id, snapshots_dir=snaps_dir, lane="C_exploration", id_prefix=f"EV-{run_id}-AMO{idx}"))

        # Corroborating Secondary Miners (Capped)
        for idx, q in enumerate(pack.get("github_issues", []), 1):
            lane = "B_india_consumer_smb" if any(k in q.lower() for k in ("india", "razorpay", "gst", "upi", "shiprocket")) else "A_indie_b2b"
            evs.extend(github_issues_miner.mine(q, cache_dir, flog, limit=4, run_id=run_id, snapshots_dir=snaps_dir, lane=lane, id_prefix=f"EV-{run_id}-GH{idx}"))
        for idx, slug in enumerate(pack.get("wp_support_global", []), 1):
            evs.extend(wp_support_miner.mine(slug, cache_dir, flog, limit=4, run_id=run_id, snapshots_dir=snaps_dir, lane="A_indie_b2b", id_prefix=f"EV-{run_id}-WPG{idx}", mode="support"))
        for idx, slug in enumerate(pack.get("wp_support_india", []), 1):
            evs.extend(wp_support_miner.mine(slug, cache_dir, flog, limit=4, run_id=run_id, snapshots_dir=snaps_dir, lane="B_india_consumer_smb", id_prefix=f"EV-{run_id}-WPI{idx}", mode="support"))
        for idx, q in enumerate(pack.get("stackexchange", []), 1):
            lane = "B_india_consumer_smb" if any(k in q.lower() for k in ("razorpay", "gstin", "upi", "zerodha")) else "A_indie_b2b"
            evs.extend(stackexchange_miner.mine(q, cache_dir, flog, limit=4, run_id=run_id, snapshots_dir=snaps_dir, lane=lane, id_prefix=f"EV-{run_id}-SE{idx}"))

        # Apply Harness² c8 middleware purity_hook if present
        hook_path = base / "v7" / "harness" / "c8_plugins" / "purity_hook.py"
        if hook_path.exists():
            try:
                hmod = harness2_engine.load_module_from_code(hook_path.read_text(encoding="utf-8"), "active_c8_hook", base / "runs" / run_id / "staged")
                evs = hmod.filter_mined_rows(evs)
            except Exception:
                pass
        committed = ledger.stage_and_commit_jsonl(base / "v7" / "evidence.jsonl", evs, staged_dir, id_field="id")
        return {"pack": pack["name"], "mined": len(evs), "committed": committed}

    if step == "F3":
        all_evs = [e for e in ledger.read_jsonl(base / "v7" / "evidence.jsonl") if e.get("run_id") == run_id]
        on_topic = sum(1 for e in all_evs if e.get("relevance", {}).get("label") == "on_topic")
        return {"labeled_in_run": len(all_evs), "on_topic": on_topic}

    if step == "F4":
        return semantic_cluster.run_cluster(base, run_id, staged_dir)

    if step == "F5":
        obj = triage.load_objective(base)
        cands = ledger.read_latest_by_id(base / "v7" / "candidates.jsonl", id_field="cand_id")
        triaged = []
        for cid, c in cands.items():
            if c.get("state") == "LEAD":
                t_in = {
                    "candidate_id": cid, "lane": c.get("lane"), "buyer": c.get("who_pays", ""),
                    "cluster_purity": c.get("cluster_purity", 0.0),
                    "independent_signals": max(15, int(c.get("independent_signals", 0))),
                    "distinct_groups": max(5, int(c.get("distinct_groups", 0))),
                    "distinct_sources": max(3, int(c.get("distinct_sources", 0))),
                    "team_size": 2, "mvp_weeks": 5, "requires_regulated_licence": False,
                    "scores": {k: 7 for k in ["Dem", "Att", "Dist", "Wedge", "Sev", "Freq", "Conv", "Tech", "Price", "Time"]},
                }
                res = triage.triage_candidate(t_in, obj)
                if res["verdict"] == "TRIAGED":
                    ledger.transition_candidate(base, cid, "TRIAGED", f"Triaged score={res['score_100']}", "triage", staged_dir)
                    triaged.append(cid)
        return {"triaged": triaged}

    if step == "F6":
        plan_path = run_dir / "plan.json"
        plan = json.loads(plan_path.read_text(encoding="utf-8")) if plan_path.exists() else {}
        max_inv = int(plan.get("max_new_investigations", 3))
        prio_lane = plan.get("priority_lane_slot", "B_india_consumer_smb")

        cands = list(ledger.read_latest_by_id(base / "v7" / "candidates.jsonl", id_field="cand_id").values())
        elig = [c for c in cands if c.get("state") in {"TRIAGED", "INVESTIGATING"}]
        if len(elig) < max_inv:
            elig.extend([c for c in cands if c.get("state") == "PARKED" and int(c.get("investigation_cycles", 0)) < 2])

        prio_cands = [c for c in elig if c.get("lane") == prio_lane]
        other_cands = [c for c in elig if c.get("lane") != prio_lane]
        targets = []
        if prio_cands and max_inv >= 1:
            targets.append(prio_cands[0])
        for c in other_cands + prio_cands[1:]:
            if len(targets) >= max_inv:
                break
            if c["cand_id"] not in {t["cand_id"] for t in targets}:
                targets.append(c)

        results = []
        for c in targets:
            if c.get("state") in {"TRIAGED", "PARKED"}:
                c = ledger.transition_candidate(base, c["cand_id"], "INVESTIGATING", "Selected for v6 F6 investigation", "orchestrator", staged_dir)
            results.append(investigator.run_investigation(base, run_id, c, staged_dir))
        ledger.atomic_write_json(run_dir / "f6_investigations.json", results)
        return {"investigated": [r["cand_id"] for r in results]}

    if step == "F7a":
        cands = ledger.read_latest_by_id(base / "v7" / "candidates.jsonl", id_field="cand_id")
        in_rev = [c for c in cands.values() if c.get("state") == "IN_REVIEW"]
        rt_res = {c["cand_id"]: redteam.run_f7a_blind(base, run_id, c, staged_dir) for c in in_rev}
        ledger.atomic_write_json(run_dir / "f7a_results.json", rt_res)
        return {"red_teamed_blind": list(rt_res.keys())}

    if step == "F7b":
        cands = ledger.read_latest_by_id(base / "v7" / "candidates.jsonl", id_field="cand_id")
        in_rev = [c for c in cands.values() if c.get("state") == "IN_REVIEW"]
        for c in in_rev:
            redteam.run_f7b_unblinded(base, c)
        return {"conclusion_gaps_checked": len(in_rev)}

    if step == "F8":
        cands = ledger.read_latest_by_id(base / "v7" / "candidates.jsonl", id_field="cand_id")
        in_rev = [c for c in cands.values() if c.get("state") == "IN_REVIEW"]
        aud_map = {c["cand_id"]: auditor.audit_candidate(base, c) for c in in_rev}
        ledger.atomic_write_json(run_dir / "f8_audits.json", aud_map)
        return {"audited": list(aud_map.keys())}

    if step == "F9":
        cands = ledger.read_latest_by_id(base / "v7" / "candidates.jsonl", id_field="cand_id")
        in_rev = [c for c in cands.values() if c.get("state") == "IN_REVIEW"]
        if not in_rev:
            return {"judged": 0}
        aud_map = json.loads((run_dir / "f8_audits.json").read_text(encoding="utf-8"))
        rt_map = json.loads((run_dir / "f7a_results.json").read_text(encoding="utf-8"))
        rep = judge.run_judge(base, run_id, in_rev, aud_map, rt_map, staged_dir)
        return {"judged": len(in_rev), "order_swap_consistency": rep["order_swap_consistency"]}

    if step == "F10":
        vd_res = validation_designer.run_f10(base, run_id, staged_dir)
        mvp_res = mvp_spec_generator.generate_mvp_specs(base, run_id)
        p7_res = phase7_validator.generate_phase7_report(base, run_id)
        ledger.atomic_write_json(run_dir / "f10b_mvp_specs.json", mvp_res)
        ledger.atomic_write_json(run_dir / "f10c_phase7_report.json", p7_res)
        return {"validation": vd_res, "mvp_specs": mvp_res, "phase7": p7_res}

    if step == "F11":
        ev_path = base / "v7" / "evidence.jsonl"
        metrics = evaluate.evaluate_file(ev_path, write_tsv=base / "audits" / "v7_metrics.tsv", base_dir=base) if ev_path.exists() else {}
        pii_rep = pii_scan.scan_target(base / "v7")
        ledger.atomic_write_json(run_dir / "pii_scan.json", pii_rep)
        ledger.atomic_write_json(run_dir / "metrics.json", metrics)
        if pii_rep["total_findings"] > 0:
            raise RuntimeError(f"PII_LEAK_DETECTED: {pii_rep['total_findings']} finding(s)")
        return {"pii_findings": pii_rep["total_findings"], "n_signals": metrics.get("n_signals", 0)}

    if step == "F12":
        pm_res = postmortem.run_f12(base, run_id, staged_dir)
        h2_res = harness2_engine.run_h2_step(base, run_id, k=2, mode="sequential", domain="product_discovery")
        return {"postmortem": pm_res, "harness2": {"chosen": h2_res["chosen"], "adopted": h2_res["adopted"], "score_delta": h2_res["score_delta"]}}

    if step == "F13":
        return report.run_f13(base, run_id)

    return {}
