# Product Radar v7 — Cycle 403 Report

\
> [!IMPORTANT]
> **WHY PREVIOUS VERSIONS (v1–v6) FAILED OR LEAKED & WHAT V7 ENFORCES IN CODE:**
> - **v1–v3 failed:** Generic AI wrappers, tiny micro-patches, and consumer complaint-forwarding apps with 0 WTP.
> - **v4 failed:** Diluted `*_general` catch-all buckets, 5-star praise leaks, `"works fine"` / `\$1.8B` macro-news money FPs, 0 Lane B ranked, 0 Red-Team kills.
> - **v5 failed (`0 RANKED`):** Over-relied on free developer bug trackers (`1.8%` money yield; `'Subscription'` plugin-name FPs).
> - **v6 residual leaks (caught by dossier audit):** (1) `"blocked for one month"` & `₹3` micro-fee FPs in `money_verifier.py`, (2) Play Store HTML changelog snippets in `google_play_in`, (3) HN `"Who wants to be hired?"` cited in Red Team, (4) dev-forum spillover into India UPI, (5) narrow 2-source coverage missing US B2B SaaS & WP 1-star paid buyers.
> - **V7 Code-Enforced Fix:** Context-bound `"for one month"`, `₹1–₹19` micro-fee guard, HTML changelog filter, HN hiring exclusion in Red Team, strict dev-tracker exclusion from commercial buyer verticals, 30+ live-verified Global B2B & India B2B/SMB sources (`app_store_us_b2b_rss`, `wp_1star_reviews`, `shopify_app_reviews`, `google_play_in`, `app_store_in_rss`, `remoteok_jobs`), + **Phase 7 20-Point Validation Playbooks**.

1. **Decisions (state changes & reasons):**
- `V7-CAND-401-05` -> **PARKED** (Missing: distinct_sources:2<3)
- `V7-CAND-402-02` -> **PARKED** (Missing: independent_signals:12<15, confirmed_money:2<3)
- `V7-CAND-403-13` -> **PARKED** (Missing: distinct_sources:2<3, confirmed_money:2<3)

2. **Reversals & Quality:**
- Order-swap consistency: `1.0` | Priority lane slot: `C_exploration`
- MVP Specs (`F10b`) generated: `2` (['c:\\Users\\vk7mm\\Grind\\startup-research\\experiments\\v7_mvp_specs\\V7-CAND-402-08_mvp_spec.md', 'c:\\Users\\vk7mm\\Grind\\startup-research\\experiments\\v7_mvp_specs\\V7-CAND-401-03_mvp_spec.md'])
- Phase 7 Playbooks (`F10c`): `5` | Master Report: `c:\Users\vk7mm\Grind\startup-research\final-reports\v7_phase7_validation_master_report.md`

3. **Lane spend vs target (minutes):**
- Planned total: `179.98m` | Lane budgets: `{"A_indie_b2b": 72.0, "B_india_consumer_smb": 72.0, "C_exploration": 36.0}`

4. **Rolling metrics (EVAL_VERSION 4.0):**
- Validated outcomes (north star): `0` (awaiting human test runs)
- Signals evaluated: `880` | Real-pain rate: `0.5` | Money rate: `0.0761` | **Commercial Money rate:** `0.0739`
- Praise caught: `0` | Fine FP caught: `9` | Median Purity: `1.0`
- PII findings: `0`

5. **Experiments:** `0` recorded in `v7/experiments.json`.

6. **Harness² Recursive Self-Improvement (`google-research/harness2`):**
- Mode: `sequential` (`k=2`) | Proposer: `llm_agentic_proposer`
- Chosen: `COMPOSED_r1` (adopted=`True`, score `0.5832` -> `0.5898`, delta `0.0066`)
- Modified components: `['c2_guardrails.md', 'c6_scripts/query_rewriter.py', 'c8_plugins/purity_hook.py']` | Query veins added: `11`
