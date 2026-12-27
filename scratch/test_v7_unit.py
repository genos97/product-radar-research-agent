"""Unit & Regression Tests for Product Radar v7 (all 6 V6-leak fixes + Phase 7 + Harness2 k=2)."""
import shutil
import sys
import tempfile
from pathlib import Path

BASE = Path(r"c:\Users\vk7mm\Grind\startup-research")
sys.path.insert(0, str(BASE / "tools" / "v7"))

import harness2_engine  # noqa: E402
import ledger  # noqa: E402
import money_verifier  # noqa: E402
import mvp_spec_generator  # noqa: E402
import pain_classifier  # noqa: E402
import phase7_validator  # noqa: E402
import reaudit  # noqa: E402
import redteam  # noqa: E402
import relock  # noqa: E402
import semantic_cluster  # noqa: E402


def test_v7_leak_fixes_and_gold() -> None:
    # 1. V6 PhonePe 'blocked for one month' FP -> MUST be none
    q_blk = "My PhonePe account has been blocked for one month I haven't received any help."
    p_blk = pain_classifier.classify_pain("https://play.google.com/store/apps/details?id=com.phonepe.app", q_blk)
    m_blk = money_verifier.verify_money_signal(q_blk, is_real_pain=p_blk["is_real_pain"])
    assert m_blk["type"] == "none", m_blk

    # 2. V6 ₹3 micro-fee FP -> MUST be none
    q_fee = "I did a ₹299 mobile recharge now using PhonePe and PhonePe charged me an additional ₹3 service charge."
    p_fee = pain_classifier.classify_pain("https://play.google.com/store/apps/details?id=com.phonepe.app", q_fee)
    m_fee = money_verifier.verify_money_signal(q_fee, is_real_pain=p_fee["is_real_pain"])
    assert m_fee["type"] == "none", m_fee

    # 3. Positive Loox €362.31 for just one month -> MUST be pays_tool EUR
    q_loox = "I was shocked to see that Loox charged me €362.31 for just one month."
    p_loox = pain_classifier.classify_pain("https://apps.shopify.com/loox/reviews", q_loox)
    m_loox = money_verifier.verify_money_signal(q_loox, is_real_pain=p_loox["is_real_pain"])
    assert p_loox["is_real_pain"] and m_loox["type"] == "pays_tool" and m_loox["currency"] == "EUR", (p_loox, m_loox)

    # 4. Play Store changelog HTML -> MUST be off_topic
    q_html = "* Curated collections added<br>* Bug fixes</div>"
    p_html = pain_classifier.classify_pain("https://play.google.com/store/apps/details?id=com.nobroker.app", q_html)
    assert not p_html["is_real_pain"] and p_html["reason"] == "changelog_html_noise", p_html

    # 5. HN hiring noise regex in redteam
    assert redteam.HN_HIRING_NOISE_PAT.search("Ask HN: Who wants to be hired? Location: Bengaluru Remote: Yes")

    # 6. Dev-tracker spillover banned from india_upi_mandate_bank_leak
    ev_so = {
        "id": "EV-SO-1", "lane": "B_india_consumer_smb", "source_id": "stackexchange_india",
        "group_key": "so:razorpay", "quote": "Razorpay UPI webhook callback failing in production",
        "relevance": {"label": "on_topic"},
    }
    res_cls = semantic_cluster.classify_vertical(ev_so)
    assert res_cls is None or not res_cls[0].endswith("india_upi_mandate_bank_leak"), res_cls

    # 7. Gold regressions (must NOT be FPs)
    for u, q in [
        ("https://wordpress.org/support/topic/x/", "Works fine for our small team, love this plugin!"),
        ("https://news.ycombinator.com/item?id=1", "Company acquired for $1.8B valuation in series C."),
        ("https://wordpress.org/support/topic/y/", "WooCommerce Subscriptions plugin update broke webhook"),
        ("https://news.ycombinator.com/item?id=2", "Show HN: I built a free billing tracker for startups"),
    ]:
        p = pain_classifier.classify_pain(u, q)
        m = money_verifier.verify_money_signal(q, is_real_pain=p["is_real_pain"])
        assert m["type"] == "none", (q, p, m)

    print("TEST_V7_LEAK_FIXES_AND_GOLD_OK")


def test_v7_reaudit_h2_mvp_phase7() -> None:
    locks_before = (BASE / "config" / "v7_locks.json").read_text(encoding="utf-8")
    with tempfile.TemporaryDirectory() as td:
        tb = Path(td)
        (tb / "tools" / "v7" / "settings").mkdir(parents=True)
        for wf in ("pain_classifier.py", "money_verifier.py", "semantic_cluster.py"):
            shutil.copy2(BASE / "tools" / "v7" / wf, tb / "tools" / "v7" / wf)
        shutil.copy2(BASE / "tools" / "v7" / "settings" / "vein_queries.json", tb / "tools" / "v7" / "settings" / "vein_queries.json")
        (tb / "v7").mkdir(parents=True)
        staged = tb / "runs" / "v7_run_t1" / "staged"
        staged.mkdir(parents=True)

        ev = {
            "id": "EV-V7-001", "rev": 1, "run_id": "v7_run_t1", "lane": "A_indie_b2b",
            "source_id": "shopify_app_reviews", "group_key": "shopify:klaviyo",
            "url": "https://apps.shopify.com/klaviyo-email-marketing/reviews",
            "quote": "We are overpaying $150/mo and billing tripled after update.",
            "relevance": {"label": "on_topic", "reason": "pain", "confidence": 0.9, "labeler": "v7"},
            "money": {"type": "pays_tool", "basis_quote": "overpaying $150/mo", "confidence": 0.9},
        }
        ledger.stage_and_commit_jsonl(tb / "v7" / "evidence.jsonl", [ev], staged, id_field="id")
        cand = {
            "cand_id": "V7-CAND-T1-01", "rev": 1, "state": "RANKED", "lane": "A_indie_b2b",
            "rank_rating": 1525.0, "cluster_purity": 0.95, "title": "Shopify Billing Tier Shock",
            "who_pays": "Shopify merchants paying $100+/mo", "evidence_ids": ["EV-V7-001"],
            "independent_signals": 20, "distinct_groups": 6, "distinct_sources": 3,
        }
        ledger.stage_and_commit_jsonl(tb / "v7" / "candidates.jsonl", [cand], staged, id_field="cand_id")

        h2_rep = harness2_engine.run_h2_step(tb, "v7_run_t1", k=2, mode="sequential")
        assert h2_rep["budget_rollouts"] == 8 and h2_rep["budget_stages"] == 6, h2_rep

        mvp_res = mvp_spec_generator.generate_mvp_specs(tb, "v7_run_t1")
        assert mvp_res["mvp_specs_generated"] == 1, mvp_res

        p7_res = phase7_validator.generate_phase7_report(tb, "v7_run_t1")
        assert p7_res["shortlisted"] == 1 and len(p7_res["playbooks"]) == 1, p7_res
        master_txt = Path(p7_res["master_report"]).read_text(encoding="utf-8")
        assert "WHY THIS IDEA MIGHT FAIL" in master_txt and "WHY PREVIOUS VERSIONS" in master_txt

        locks_after = (BASE / "config" / "v7_locks.json").read_text(encoding="utf-8")
        assert locks_before == locks_after
        ok, mis = relock.verify_locks(BASE)
        assert ok, mis

    print("TEST_V7_REAUDIT_H2_MVP_PHASE7_OK")


if __name__ == "__main__":
    test_v7_leak_fixes_and_gold()
    test_v7_reaudit_h2_mvp_phase7()
    print("ALL_V7_UNIT_TESTS_PASSED")
