# Product Radar v5 Migration & Verification Log

## Phase 0: Customization Loading Fix
- Fixed missing YAML frontmatter in `C:\Users\vk7mm\.gemini\config\plugins\product-radar\skills\product-radar\SKILL.md` and `c:\Users\vk7mm\Grind\.agents\skills\startup-opportunity-research\SKILL.md`.
- Quoted `description` strings with colons in `distribution-attention-architect.md` and `ecosystem-shift-hunter.md` in both plugin and `.agents/agents/`.
- Verified via `tools/v5/validate_customizations.py`: `ALL_CUSTOMIZATIONS_VALID (41 files checked)`.

## Phases 1–3: v5 Architecture & Anti-Noise Upgrades
- **Config & Sources:** `config/v5_objective.yaml` (`min_cluster_purity: 0.75`, `ban_general_catchall_clusters: true`, `reserve_underrepresented_lane_slot: true`), `v5/sources.json` (16 sources vetted; added `wp_support_rss`, `wp_india_support_rss`, `github_india_smb`, `stackexchange_india`, `hn_india_comments`), `6` live India WP plugins, `16` India iOS apps.
- **Classifiers & Gold Set:** Built `tools/v5/pain_classifier.py` (rejects 4–5★ praise, Show HN promo, `/pull/` PRs, macro M&A news) and `tools/v5/money_verifier.py` (strips `"works fine"`/`"is fine"` and macro `$1.8B`/`$50M` valuations). Unit tests `test_v5_classifiers.py`: `ALL_V5_CLASSIFIER_TESTS_PASSED`.
- **Gold v5 & Evaluator v3.0:** `v5/gold/signals_gold_v5.csv` (473 scrubbed rows; dual-labeler Cohen's kappa `0.9071` `is_real_pain` and `0.8096` `money_signal`; `0` PII). `tools/v5/evaluate.py` (`EVAL_VERSION = "3.0"` -> `audits/v5_metrics.tsv`).
- **Semantic Clustering, Purity Gate, & Adversarial Red Team:** `tools/v5/semantic_cluster.py` (15 verticals, zero `*_general` fallback, TF-IDF + domain anchor `cluster_purity >= 0.70` LEAD / `>= 0.75` RANKED), `tools/v5/redteam.py` (code-enforced `BLINDING_VIOLATION` + `P0_ZERO_DOMAIN_MONEY`, `P0_DILUTED_CLUSTER`, `P0_HARD_LIMIT_REGULATED`, `P0_INCUMBENT_FREE_SOLVED`), `tools/v5/auditor.py`, `tools/v5/judge.py`, `tools/v5/inventory.py` (merges persistent `v5/dossiers/*.json`).
- **Hash-Locks:** Locked 11 enforcement files in `config/v5_locks.json` (`LOCKS_OK`).

## Phase 4: Live Cycles (`v5_run_201`–`v5_run_203`) & Adversarial Audit
- `v5_run_201` (`--seed 201`): `116` signals, `8` `"fine"` FP caught, `0` PII, `LOCKS_OK`. `EXP-201-01` (`V5-FLT-002`) adopted (`precision=1.000`, `false_drop=0.0%`).
- `v5_run_202` (`--seed 202`): `265` signals, `13` `"fine"` FP caught, `V5-CAND-201-02` (`Wp Plugin Outage Guard`) killed on `P0_ZERO_DOMAIN_MONEY`, `0` PII, `LOCKS_OK`.
- `v5_run_203` (`--seed 203`): `378` signals, `17` `"fine"` FP caught, `0` catch-all clusters, `V5-CAND-202-08` (`India Upi Refund Autopay`, Lane B) killed on `P0_ZERO_DOMAIN_MONEY`, `V5-CAND-201-01` (`Stripe Woo Order Reconcile`, Lane A) `PARKED` (`confirmed_money:2<3`), `0` PII, `LOCKS_OK`.
- Enriched persistent dossier `v5/dossiers/V5-CAND-201-01.json` via `pro` subagent; fixed cross-run `(dedup_key, url)` deduplication in `semantic_cluster.py` & `investigator.py` and removed synthetic `V5-FLT-BAD` test card.
- Upgraded `plugin.json` and both `SKILL.md` files to `5.0.0`.

## v5.1 + Google `Harness²` Integration (`v5_run_204`–`v5_run_206`, Completed 2026-12-27)
- **Vendored `google-research/harness2`** (Apache-2.0) into `vendor-refs/harness2/` (`HARNESS2_CORE_IMPORT_OK`).
- **4 Adversarial Audit Fixes Applied:**
  1. `tools/v5/money_verifier.py` (approved `APR-002` in `human/approvals.yaml`, relocked `LOCKS_OK`): eliminated `WooCommerce Subscriptions` plugin-feature false positive (`8/8` classifier tests pass).
  2. `tools/v5/semantic_cluster.py`: enforced strict Lane A vs Lane B isolation, tightened `stripe_woo_order_reconcile` regex, raised TF-IDF bar (`0.05 -> 0.09`).
  3. `tools/v5/investigator.py` & `tools/v5/redteam.py`: deduped claims by `(cand_id, source_url)` and domain-filtered Red-Team `incumbent_bundling` citations.
  4. `tools/v5/settings/vein_queries.json` & `tools/v5/phases.py`: added 3 high-WTP money+pain packs (`v5_pack_3..5`) and low-star WP review mining (`mode="reviews"`).
- **Built `tools/v5/harness2_engine.py`:** 8-component editable harness (`v5/harness/c1..c8`), `Propose -> Probe -> Compose -> Anonymized Select` (`R=4k`, `P=3k` ledger), and Experience Library (`v5/harness_library/`). `test_harness2_integration.py` passed (`ALL_HARNESS2_TESTS_PASSED`).
- **Live `Harness²` Cycles:**
  - `v5_run_204`: `453` signals (`22` `"fine"` FP caught), `DOM` adopted (`0.152 -> 0.302`, `+6` query veins).
  - `v5_run_205` (Agentic `pro` LLM Proposer): `521` signals, `COMPOSED` adopted (`0.3019 -> 0.3213`, `6` components updated, `+12` query veins).
  - `v5_run_206`: `599` signals (`11` verified buyer money quotes, `24` `"fine"` FP caught, median purity `0.9091`), `BASE` retained (`delta=0.0`, demonstrating honest non-regression selection).
