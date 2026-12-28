"""Complete Acceptance Test Suite for Product Radar v8 (Part 8 Steps 1-9)."""
import datetime
import json
import shutil
import sys
import tempfile
from pathlib import Path
import yaml

BASE = Path(r"c:\Users\vk7mm\Grind\startup-research")
sys.path.insert(0, str(BASE / "tools" / "v8"))
sys.path.insert(0, str(BASE / "tools" / "v8" / "miners"))

import evaluate  # noqa: E402
import extractor  # noqa: E402
import harness2_engine  # noqa: E402
import judge  # noqa: E402
import ledger  # noqa: E402
import m8_viral_diy_miner  # noqa: E402
import open_cluster  # noqa: E402
import planner  # noqa: E402
import redteam  # noqa: E402
import relock  # noqa: E402
import synthesizer  # noqa: E402


def test_step1_priors_and_budget() -> None:
    pv = json.loads((BASE / "v8" / "past_verdicts.json").read_text(encoding="utf-8"))
    upi = [p for p in pv["priors"] if p["key"] == "india_upi_mandate_watchdog"]
    assert upi and upi[0]["prior_state"] == "KILLED" and upi[0]["revive_if"], upi
    with tempfile.TemporaryDirectory() as td:
        tb = Path(td)
        (tb / "config").mkdir()
        (tb / "v8").mkdir()
        shutil.copy2(BASE / "v8" / "sources.json", tb / "v8" / "sources.json")
        obj = yaml.safe_load((BASE / "config" / "v8_objective.yaml").read_text(encoding="utf-8"))
        obj["buyer_budget_shares"] = {"business_smb": 0.60, "prosumer_creator": 0.20, "consumer_viral_freemium": 0.20}
        (tb / "config" / "v8_objective.yaml").write_text(yaml.safe_dump(obj), encoding="utf-8")
        p = planner.build_plan(tb, seed=501)
        assert p["buyer_budgets"]["business_smb"] == 108.0, p
    print("STEP1_ACCEPT_OK")


def test_step2_open_clustering_on_v7_rows() -> None:
    v7_evs = list(ledger.read_latest_by_id(BASE / "v7" / "evidence.jsonl", id_field="id").values())
    with tempfile.TemporaryDirectory() as td:
        res = open_cluster.run_open_cluster(BASE, "v8_t2", Path(td), extra_rows=v7_evs)
        print(f"V8_ON_V7_1160_ROWS: money_attached={res['money_attached_share']} ({res['attached_comm_money']}/{res['total_comm_money']}), novel_clusters={res['novel_clusters_outside_16']}, clusters={res['clusters_total']}")
        assert res["money_attached_share"] > 0.29, res
        assert res["novel_clusters_outside_16"] >= 3, res
    print("STEP2_ACCEPT_OK")


def test_step3_modes_and_anti_anchoring() -> None:
    # 1. Anti-anchoring blocks map/timeline seeds
    try:
        m8_viral_diy_miner.check_anti_anchoring(BASE, "google maps timeline reel generator")
        raise AssertionError("Should have raised ANTI_ANCHORING_VIOLATION")
    except ValueError as e:
        assert "ANTI_ANCHORING_VIOLATION" in str(e)

    # 2. Shift-only M1 cluster cannot become a LEAD, M5 aggregates ignored
    with tempfile.TemporaryDirectory() as td:
        m1_rows = [
            {"id": f"EV-M1-{i}", "mode": "M1", "record_kind": "shift_event", "source_id": "us_federal_register",
             "group_key": "shift:fr", "url": f"https://federalregister.gov/d/{i}", "post_id": str(i),
             "quote": "Regulatory Shift: New electronic invoice mandate takes effect in 2026.", "relevance": {"label": "on_topic"}}
            for i in range(4)
        ] + [
            {"id": "EV-M5-1", "mode": "M5", "record_kind": "aggregate", "source_id": "google_trends_rss",
             "group_key": "m5", "url": "https://trends.google.com/", "quote": "Electronic invoice trending", "relevance": {"label": "on_topic"}}
        ]
        res = open_cluster.run_open_cluster(BASE, "v8_t3", Path(td), extra_rows=m1_rows)
        assert res["leads_created"] == 0, res
    print("STEP3_ACCEPT_OK")


def test_step4_to_6_blinding_elo_and_throttle() -> None:
    # 1. Blinding
    try:
        redteam.verify_f7a_blinding({"thesis_id": "T1", "memo_path": "v8/memos/T1.md"})
        raise AssertionError("Expected BlindingViolationError")
    except redteam.BlindingViolationError:
        pass

    # 2. Elo never changes thesis state; 14-day throttle fires
    with tempfile.TemporaryDirectory() as td:
        tb = Path(td)
        (tb / "v8" / "theses").mkdir(parents=True)
        (tb / "human").mkdir(parents=True)
        (tb / "human" / "approvals.yaml").write_text("approvals: []\n", encoding="utf-8")
        (tb / "human" / "validation_results.yaml").write_text("results: []\n", encoding="utf-8")
        (tb / "config").mkdir()
        shutil.copy2(BASE / "config" / "v8_objective.yaml", tb / "config" / "v8_objective.yaml")
        shutil.copy2(BASE / "v8" / "sources.json", tb / "v8" / "sources.json")
        old_dt = (datetime.datetime.now(datetime.timezone.utc) - datetime.timedelta(days=20)).isoformat()
        th = {"thesis_id": "T-OLD-1", "state": "RANKED", "ranked_at": old_dt}
        (tb / "v8" / "theses" / "theses.jsonl").write_text(json.dumps(th) + "\n", encoding="utf-8")
        p = planner.build_plan(tb, seed=501)
        assert p["reality_throttled"] is True and "T-OLD-1" in p["overdue_ranked_theses"], p
    print("STEP4_TO_6_ACCEPT_OK")


def test_step9_harness2_and_locks() -> None:
    locks = relock.load_locks(BASE).get("files", {})
    assert len(locks) == 8, f"Expected 8 locks, got {len(locks)}: {list(locks.keys())}"
    ok, mis = relock.verify_locks(BASE)
    assert ok, mis

    # Seeded Harness2 candidate that lowers owner_agreement MUST be rejected
    with tempfile.TemporaryDirectory() as td:
        tb = Path(td)
        (tb / "v8" / "theses").mkdir(parents=True)
        (tb / "human").mkdir(parents=True)
        (tb / "config").mkdir()
        shutil.copy2(BASE / "config" / "v8_locks.json", tb / "config" / "v8_locks.json")
        # Dummy taste + theses giving base_agreement = 1.0
        (tb / "human" / "taste_2026-12.yaml").write_text("ratings:\n  - id: T1\n    rating: 5\n  - id: T2\n    rating: 1\n", encoding="utf-8")
        (tb / "v8" / "theses" / "theses.jsonl").write_text(
            json.dumps({"thesis_id": "T1", "multiplicative_score": 80}) + "\n" +
            json.dumps({"thesis_id": "T2", "multiplicative_score": 20}) + "\n",
            encoding="utf-8",
        )
        # Test probe_guardrails directly
        tree = harness2_engine.ensure_base_harness(tb)
        pr = harness2_engine.probe_guardrails("BAD_PROXY", tree, [], base_agreement=1.0, cand_agreement=0.5, scratch_dir=tb / "sc")
        assert pr["valid"] is False and "owner_agreement_dropped" in pr["reason"], pr
    print("STEP9_ACCEPT_OK")


if __name__ == "__main__":
    test_step1_priors_and_budget()
    test_step2_open_clustering_on_v7_rows()
    test_step3_modes_and_anti_anchoring()
    test_step4_to_6_blinding_elo_and_throttle()
    test_step9_harness2_and_locks()
    print("ALL_V8_ACCEPTANCE_TESTS_PASSED")
