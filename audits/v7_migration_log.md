# Product Radar v7 (Phase 7) — Migration & Validation Log

> [!IMPORTANT]
> **WHY PREVIOUS VERSIONS (v1–v6) FAILED OR LEAKED & WHAT V7 ENFORCES IN CODE:**
> - **v1–v3 failed:** Generic AI wrappers, tiny micro-patches, and consumer complaint-forwarding apps with 0 WTP.
> - **v4 failed:** Diluted `*_general` catch-all buckets, 5-star praise leaks, `"works fine"` / `\$1.8B` macro-news money FPs, 0 Lane B ranked, 0 Red-Team kills.
> - **v5 failed (`0 RANKED`):** Over-relied on free developer bug trackers (`1.8%` money yield; `'Subscription'` plugin-name FPs).
> - **v6 residual leaks (caught by dossier audit):** (1) `"blocked for one month"` & `₹3` micro-fee FPs in `money_verifier.py`, (2) Play Store HTML changelog snippets in `google_play_in`, (3) HN `"Who wants to be hired?"` cited in Red Team, (4) dev-forum spillover into India UPI, (5) narrow 2-source coverage missing US B2B SaaS & WP 1-star paid buyers.
> - **V7 Code-Enforced Fix:** Context-bound `"for one month"`, `₹1–₹19` micro-fee guard, HTML changelog filter, HN hiring exclusion in Red Team, strict dev-tracker exclusion from commercial buyer verticals, 30+ live-verified Global B2B & India B2B/SMB sources (`app_store_us_b2b_rss`, `wp_1star_reviews`, `shopify_app_reviews`, `google_play_in`, `app_store_in_rss`, `remoteok_jobs`), + **Phase 7 20-Point Validation Playbooks**.

## 1. Isolation & Locks
- v3 frozen, v4 (`config/locks.json`), v5 (`config/v5_locks.json`), and v6 (`config/v6_locks.json`) remain untouched and `LOCKS_OK`.
- V7 operates in `v7/`, `tools/v7/`, `config/v7_objective.yaml`, `config/v7_locks.json` (12 locked files).
- `scratch/test_v7_unit.py` passed (`TEST_V7_LEAK_FIXES_AND_GOLD_OK`, `TEST_V7_REAUDIT_H2_MVP_PHASE7_OK`, `ALL_V7_UNIT_TESTS_PASSED`).

## 2. Live V7 Cycles (`v7_run_401` -> `v7_run_404`)
- `v7_run_401`–`402`: Mined `557` verified rows (`43` commercial money), `RANKED=2`, `PARKED=2`, `KILLED=1` (`V7-CAND-401-04` Wp Agency Plugin Renewal Trap killed via `P0_BUG_TRACKER_ONLY`).
- `v7_run_403` (`pro` Harness² Agentic Proposer): Authored `runs/v7_run_403/h2_llm_proposal.json` (`0.5818 -> 0.5888`, `on_topic_retain=0.9927`, `17` verified query overrides).
- `v7_run_404`: `1,160` verified evidence rows (`82` confirmed money quotes, `80` from commercial-spend sources), `0` HTML changelog leaks, `0` `"blocked for one month"` FPs, `0` `₹3` micro-fee FPs, `Median Purity=1.0`, `0` PII.
- **`RANKED=2`:** `V7-CAND-401-03` (Shopify Billing Tier Shock, Lane A, **77.0/100**) & `V7-CAND-402-08` (India D2C Cod Rto Shipping, Lane B, **68.5/100**).
- **`PARKED=5`:** `V7-CAND-402-02` (71.4/100), `V7-CAND-404-12` (66.1/100), `V7-CAND-404-08` (63.2/100), `V7-CAND-403-13` (59.3/100), `V7-CAND-401-05` (58.8/100).
- **`KILLED=1`:** `V7-CAND-401-04` (48.7/100).
- **Phase 7 Outputs:** `8` enriched dossiers (`v7/dossiers/*.json`), `5` Phase 7 20-Point Validation Playbooks (`experiments/v7_validation_kits/*_phase7_playbook.md`), `2` F10b MVP specs (`experiments/v7_mvp_specs/`), and [v7_phase7_validation_master_report.md](file:///c:/Users/vk7mm/Grind/startup-research/final-reports/v7_phase7_validation_master_report.md).
