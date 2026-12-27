"""Unit tests for Product Radar v6 core modules (reaudit, sequential Harness2 k=2, mvp_spec_generator)."""
import json
import shutil
import sys
import tempfile
from pathlib import Path

BASE = Path(r"c:\Users\vk7mm\Grind\startup-research")
sys.path.insert(0, str(BASE / "tools" / "v6"))

import harness2_engine  # noqa: E402
import ledger  # noqa: E402
import mvp_spec_generator  # noqa: E402
import reaudit  # noqa: E402
import relock  # noqa: E402


def test_reaudit_stale_purge() -> None:
    with tempfile.TemporaryDirectory() as td:
        tb = Path(td)
        (tb / "tools" / "v6").mkdir(parents=True)
        for wf in ("pain_classifier.py", "money_verifier.py", "semantic_cluster.py"):
            shutil.copy2(BASE / "tools" / "v6" / wf, tb / "tools" / "v6" / wf)
        (tb / "v6").mkdir(parents=True)
        staged = tb / "runs" / "v6_run_t1" / "staged"
        staged.mkdir(parents=True)

        # Write 1 FP evidence row ("works fine") and 1 stale candidate referencing it
        ev = {
            "id": "EV-TEST-001",
            "rev": 1,
            "run_id": "v6_run_t1",
            "lane": "A_indie_b2b",
            "source_id": "wp_plugin_reviews",
            "url": "https://wordpress.org/support/topic/x/",
            "quote": "Works fine for our small shop, great plugin!",
            "relevance": {"label": "on_topic", "reason": "stale", "confidence": 0.9, "labeler": "old"},
            "money": {"type": "would_pay", "basis_quote": "great plugin", "confidence": 0.8},
        }
        ledger.stage_and_commit_jsonl(tb / "v6" / "evidence.jsonl", [ev], staged, id_field="id")
        cand = {
            "cand_id": "CAND-TEST-001",
            "rev": 1,
            "state": "PARKED",
            "lane": "A_indie_b2b",
            "title": "Test Stale",
            "evidence_ids": ["EV-TEST-001"],
            "independent_signals": 1,
        }
        ledger.stage_and_commit_jsonl(tb / "v6" / "candidates.jsonl", [cand], staged, id_field="cand_id")

        res = reaudit.run_reaudit(tb, "v6_run_t1", staged, force=True)
        assert res["reaudited"] is True, res
        assert res["purged_candidate_refs"] >= 1, res
        c_after = ledger.read_latest_by_id(tb / "v6" / "candidates.jsonl", id_field="cand_id")["CAND-TEST-001"]
        assert "EV-TEST-001" not in c_after.get("evidence_ids", []), c_after
    print("TEST_REAUDIT_OK")


def test_harness2_sequential_k2_and_locks() -> None:
    locks_before = (BASE / "config" / "v6_locks.json").read_text(encoding="utf-8")
    with tempfile.TemporaryDirectory() as td:
        tb = Path(td)
        (tb / "v6").mkdir(parents=True)
        (tb / "tools" / "v6" / "settings").mkdir(parents=True)
        shutil.copy2(BASE / "tools" / "v6" / "settings" / "vein_queries.json", tb / "tools" / "v6" / "settings" / "vein_queries.json")
        staged = tb / "runs" / "v6_run_t2" / "staged"
        staged.mkdir(parents=True)
        ev = {
            "id": "EV-H2-001",
            "rev": 1,
            "run_id": "v6_run_t2",
            "lane": "A_indie_b2b",
            "source_id": "shopify_app_reviews",
            "group_key": "shopify:klaviyo",
            "url": "https://apps.shopify.com/klaviyo-email-marketing/reviews",
            "quote": "We are overpaying $150/mo and billing tripled after update.",
            "relevance": {"label": "on_topic", "reason": "pain", "confidence": 0.9, "labeler": "v6"},
            "money": {"type": "pays_tool", "basis_quote": "overpaying $150/mo", "confidence": 0.9},
        }
        ledger.stage_and_commit_jsonl(tb / "v6" / "evidence.jsonl", [ev], staged, id_field="id")

        # 1. Test degraded proposal rejection
        bad_prop = {
            "inv_edits": {"c8_plugins/purity_hook.py": "def filter_mined_rows(rows):\n    return []\n"},
            "dom_edits": {"c8_plugins/purity_hook.py": "def filter_mined_rows(rows):\n    return []\n"},
        }
        rep_bad = harness2_engine.run_h2_step(tb, "v6_run_t2", k=2, mode="sequential", proposal_override=bad_prop)
        assert rep_bad["mode"] == "sequential" and rep_bad["k"] == 2, rep_bad
        assert rep_bad["budget_rollouts"] == 8 and rep_bad["budget_stages"] == 6, rep_bad
        assert rep_bad["probes"]["INV_r1"]["valid"] is False and rep_bad["probes"]["COMPOSED_r1"]["valid"] is False, rep_bad

        # 2. Verify live config/v6_locks.json untouched
        locks_after = (BASE / "config" / "v6_locks.json").read_text(encoding="utf-8")
        assert locks_before == locks_after, "v6_locks.json was modified!"
        ok, mis = relock.verify_locks(BASE)
        assert ok, mis
    print("TEST_HARNESS2_SEQ_K2_OK")


def test_mvp_spec_generator() -> None:
    with tempfile.TemporaryDirectory() as td:
        tb = Path(td)
        (tb / "v6").mkdir(parents=True)
        staged = tb / "runs" / "v6_run_t3" / "staged"
        staged.mkdir(parents=True)
        ev = {
            "id": "EV-MVP-001",
            "rev": 1,
            "run_id": "v6_run_t3",
            "lane": "A_indie_b2b",
            "source_id": "shopify_app_reviews",
            "url": "https://apps.shopify.com/klaviyo-email-marketing/reviews",
            "quote": "Paying $200/month and still charged extra for unsubscribed profiles.",
            "relevance": {"label": "on_topic", "reason": "pain", "confidence": 0.9, "labeler": "v6"},
            "money": {"type": "pays_tool", "basis_quote": "Paying $200/month", "confidence": 0.9},
        }
        ledger.stage_and_commit_jsonl(tb / "v6" / "evidence.jsonl", [ev], staged, id_field="id")
        cand = {
            "cand_id": "CAND-MVP-001",
            "rev": 1,
            "state": "RANKED",
            "lane": "A_indie_b2b",
            "rank_rating": 1524.0,
            "cluster_purity": 0.91,
            "title": "Shopify Billing Leak Auditor",
            "who_pays": "Shopify merchants paying $100+/mo",
            "evidence_ids": ["EV-MVP-001"],
        }
        ledger.stage_and_commit_jsonl(tb / "v6" / "candidates.jsonl", [cand], staged, id_field="cand_id")
        res = mvp_spec_generator.generate_mvp_specs(tb, "v6_run_t3")
        assert res["mvp_specs_generated"] == 1, res
        txt = Path(res["paths"][0]).read_text(encoding="utf-8")
        assert "LOCKED_PENDING_VALIDATION" in txt and "WHY PREVIOUS VERSIONS" in txt
    print("TEST_MVP_SPEC_OK")


if __name__ == "__main__":
    test_reaudit_stale_purge()
    test_harness2_sequential_k2_and_locks()
    test_mvp_spec_generator()
    print("ALL_V6_UNIT_TESTS_PASSED")
