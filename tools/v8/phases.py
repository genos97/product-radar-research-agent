"""Phase dispatch (F0..F13) for Product Radar v8."""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import auditor  # noqa: E402
import evaluate  # noqa: E402
import extractor  # noqa: E402
import harness2_engine  # noqa: E402
import judge  # noqa: E402
import ledger  # noqa: E402
import market_reality  # noqa: E402
import open_cluster  # noqa: E402
import pii_scan  # noqa: E402
import planner  # noqa: E402
import redteam  # noqa: E402
import report  # noqa: E402
import synthesizer  # noqa: E402
from miners import (  # noqa: E402
    m1_shifts_miner,
    m3_labour_miner,
    m4_workarounds_miner,
    m7_complaints_miner,
    m8_viral_diy_miner,
)


def execute_phase(base: Path, run_id: str, step: str, seed: int, staged_dir: Path) -> dict:
    run_dir = base / "runs" / run_id
    cache_dir = base / "v8" / "fetch_cache"
    snaps_dir = base / "v8" / "snapshots"
    flog = run_dir / "fetch_log.jsonl"

    if step == "F1":
        plan = planner.build_plan(base, seed=seed)
        ledger.atomic_write_json(run_dir / "plan.json", plan)
        return {"planned_minutes": plan["total_budget_minutes"], "reality_throttled": plan["reality_throttled"]}

    if step == "F2":
        packs = json.loads((base / "tools" / "v8" / "settings" / "mode_packs.json").read_text(encoding="utf-8"))["packs"]
        pack = packs[seed % len(packs)]
        evs = []

        # M5 Demand Priors (NEVER counted as evidence signals)
        m5_res = m8_viral_diy_miner.fetch_m5_demand_priors(base, cache_dir, flog)

        # M1 Regulatory & Platform Shifts
        for i, q in enumerate(pack.get("m1_fed_reg", []), 1):
            evs.extend(m1_shifts_miner.mine_federal_register(q, cache_dir, flog, limit=4, run_id=run_id, snapshots_dir=snaps_dir, id_prefix=f"EV-{run_id}-M1FR{i}"))
        for i, sid in enumerate(pack.get("m1_rss", []), 1):
            u = "https://rbi.org.in/pressreleases_rss.xml" if sid == "india_rbi_rss" else "https://www.sebi.gov.in/sebirss.xml"
            evs.extend(m1_shifts_miner.mine_rss_shifts(u, sid, "IN", cache_dir, flog, limit=4, run_id=run_id, snapshots_dir=snaps_dir, id_prefix=f"EV-{run_id}-M1IN{i}"))

        # M3 Labour & Service Spend
        for i, b in enumerate(pack.get("m3_greenhouse", []), 1):
            evs.extend(m3_labour_miner.mine_greenhouse(b, cache_dir, flog, limit=4, run_id=run_id, snapshots_dir=snaps_dir, id_prefix=f"EV-{run_id}-M3GH{i}"))
        for i, b in enumerate(pack.get("m3_ashby", []), 1):
            evs.extend(m3_labour_miner.mine_ashby(b, cache_dir, flog, limit=4, run_id=run_id, snapshots_dir=snaps_dir, id_prefix=f"EV-{run_id}-M3AS{i}"))
        for i, t in enumerate(pack.get("m3_remoteok", []), 1):
            evs.extend(m3_labour_miner.mine_remoteok(t, cache_dir, flog, limit=4, run_id=run_id, snapshots_dir=snaps_dir, id_prefix=f"EV-{run_id}-M3RK{i}"))

        # M4 Self-Built Workarounds
        for i, q in enumerate(pack.get("m4_github", []), 1):
            evs.extend(m4_workarounds_miner.mine_github_repos(q, cache_dir, flog, limit=4, run_id=run_id, snapshots_dir=snaps_dir, id_prefix=f"EV-{run_id}-M4GH{i}"))
        for i, q in enumerate(pack.get("m4_npm", []), 1):
            evs.extend(m4_workarounds_miner.mine_npm(q, cache_dir, flog, limit=4, run_id=run_id, snapshots_dir=snaps_dir, id_prefix=f"EV-{run_id}-M4NP{i}"))
        for i, q in enumerate(pack.get("m4_se", []), 1):
            evs.extend(m4_workarounds_miner.mine_stackexchange_workarounds(q, cache_dir, flog, limit=4, run_id=run_id, snapshots_dir=snaps_dir, id_prefix=f"EV-{run_id}-M4SE{i}"))

        # M7 Commercial Complaints
        for i, s in enumerate(pack.get("m7_shopify", []), 1):
            evs.extend(m7_complaints_miner.mine_shopify(s, cache_dir, flog, limit=5, run_id=run_id, snapshots_dir=snaps_dir, id_prefix=f"EV-{run_id}-M7SH{i}"))
        for i, obj in enumerate(pack.get("m7_us_ios", []), 1):
            evs.extend(m7_complaints_miner.mine_app_store(obj["id"], obj["slug"], "us", cache_dir, flog, limit=5, run_id=run_id, snapshots_dir=snaps_dir, id_prefix=f"EV-{run_id}-M7US{i}"))
        for i, pkg in enumerate(pack.get("m7_in_gplay", []), 1):
            evs.extend(m7_complaints_miner.mine_gplay_in(pkg, cache_dir, flog, limit=5, run_id=run_id, snapshots_dir=snaps_dir, id_prefix=f"EV-{run_id}-M7GP{i}"))

        # M8 Viral DIY & Trend-Wave Freemium (with anti-anchoring)
        for i, q in enumerate(pack.get("m8_yt_diy", []), 1):
            evs.extend(m8_viral_diy_miner.mine_yt_viral_diy(base, q, cache_dir, limit=4, run_id=run_id, snapshots_dir=snaps_dir, id_prefix=f"EV-{run_id}-M8YT{i}"))
        for i, q in enumerate(pack.get("m8_hn30", []), 1):
            evs.extend(m8_viral_diy_miner.mine_hn_last30_tools(base, q, cache_dir, flog, limit=4, run_id=run_id, snapshots_dir=snaps_dir, id_prefix=f"EV-{run_id}-M8HN{i}"))

        committed = ledger.stage_and_commit_jsonl(base / "v8" / "evidence.jsonl", evs, staged_dir, id_field="id")
        return {"pack": pack["name"], "mined": len(evs), "committed": committed, "m5_priors": m5_res}

    if step == "F3":
        ev_map = ledger.read_latest_by_id(base / "v8" / "evidence.jsonl", id_field="id")
        run_evs = [e for e in ev_map.values() if e.get("run_id") == run_id]
        enriched = []
        for e in run_evs:
            ee = extractor.extract_problem_atom(e)
            ee["rev"] = int(e.get("rev", 1)) + 1
            enriched.append(ee)
        if enriched:
            ledger.stage_and_commit_jsonl(base / "v8" / "evidence.jsonl", enriched, staged_dir, id_field="id")
        return {"extracted": len(enriched), "payers_present": sum(1 for e in enriched if e.get("payer_present"))}

    if step == "F4":
        return open_cluster.run_open_cluster(base, run_id, staged_dir)

    if step == "F5":
        return synthesizer.generate_theses_and_archive(base, run_id, staged_dir)

    if step == "F6":
        return market_reality.run_market_reality(base, run_id, staged_dir)

    if step == "F7a":
        theses = [t for t in ledger.read_latest_by_id(base / "v8" / "theses" / "theses.jsonl", id_field="thesis_id").values() if t.get("state") == "IN_REVIEW"]
        rt_res = {t["thesis_id"]: redteam.run_f7a_blind(base, run_id, t, staged_dir) for t in theses}
        ledger.atomic_write_json(run_dir / "f7a_results.json", rt_res)
        return {"red_teamed_blind": len(rt_res)}

    if step == "F7b":
        theses = [t for t in ledger.read_latest_by_id(base / "v8" / "theses" / "theses.jsonl", id_field="thesis_id").values() if t.get("state") == "IN_REVIEW"]
        for t in theses:
            redteam.run_f7b_unblinded(base, t)
        return {"gaps_checked": len(theses)}

    if step == "F8":
        theses = [t for t in ledger.read_latest_by_id(base / "v8" / "theses" / "theses.jsonl", id_field="thesis_id").values() if t.get("state") == "IN_REVIEW"]
        aud_map = {t["thesis_id"]: auditor.audit_thesis(base, t) for t in theses}
        ledger.atomic_write_json(run_dir / "f8_audits.json", aud_map)
        return {"audited": len(aud_map)}

    if step == "F9":
        aud_map = json.loads((run_dir / "f8_audits.json").read_text(encoding="utf-8")) if (run_dir / "f8_audits.json").exists() else {}
        rt_map = json.loads((run_dir / "f7a_results.json").read_text(encoding="utf-8")) if (run_dir / "f7a_results.json").exists() else {}
        return judge.run_judge_and_evolve(base, run_id, aud_map, rt_map, staged_dir)

    if step == "F10":
        return {"validation_kits_ready": True}

    if step == "F11":
        metrics = evaluate.evaluate_v8(base, write_tsv=base / "audits" / "v8_metrics.tsv")
        pii_rep = pii_scan.scan_target(base / "v8")
        ledger.atomic_write_json(run_dir / "pii_scan.json", pii_rep)
        ledger.atomic_write_json(run_dir / "metrics.json", metrics)
        if pii_rep["total_findings"] > 0:
            raise RuntimeError(f"PII_LEAK_DETECTED: {pii_rep['total_findings']}")
        return {"pii_findings": pii_rep["total_findings"], "n_theses": metrics.get("n_theses", 0)}

    if step == "F12":
        h2_res = harness2_engine.run_h2_step(base, run_id, k=2, mode="sequential")
        return {"harness2": {"chosen": h2_res["chosen"], "adopted": h2_res["adopted"], "selection_mode": h2_res["selection_mode"]}}

    if step == "F13":
        return report.run_f13(base, run_id)

    return {}
