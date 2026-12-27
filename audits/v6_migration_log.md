# Product Radar v6 — Migration & Calibration Log

> [!IMPORTANT]
> **WHY PREVIOUS VERSIONS (v1–v5) FAILED & WHAT V6 FIXES IN CODE:**
> - **v1–v3 failed:** Generic AI wrappers, tiny micro-patches, and consumer complaint-forwarding apps with zero verified willingness-to-pay.
> - **v4 failed:** Diluted `*_general` catch-all buckets, 5-star WordPress praise leaks, `"works fine"` / `$1.8B` macro-news money false positives, 0 Lane B India ranked, and 0 Red-Team kills.
> - **v5 failed (`0 RANKED`):** Over-relied on free developer bug trackers (GitHub Issues, StackOverflow, WP Support Forums) where users file technical bugs instead of budget-holding buyers losing real money or paying for painful software (`1.8%` money yield; `'Subscription'` plugin-name FPs).
> - **V6 Code-Enforced Fix:** Mine proven **commercial spend & money-bleed sources** (`shopify_app_reviews`, `remoteok_jobs`, `google_play_in`, `app_store_in_rss`, `hn_algolia` spend/price-hike comments, paid `mozilla_amo`, `devto_api`) + enforce the **Commercial Spend Gate** (`>= 2` verified money quotes from commercial sources; `P0_BUG_TRACKER_ONLY` kills bug-tracker-only ideas).

## 1. Architecture Additions in V6 (`tools/v6/` & `v6/`)
- **Isolation:** v4 (`v4/`, `tools/v4/`, `config/locks.json`) and v5 (`v5/`, `tools/v5/`, `config/v5_locks.json`) remain untouched and `LOCKS_OK`. V6 operates in `v6/`, `tools/v6/`, `config/v6_objective.yaml`, and `config/v6_locks.json` (12 locked files).
- **Commercial-Spend Miners:** `shopify_reviews_miner.py`, `google_play_in_miner.py`, `remoteok_jobs_miner.py`, and `devto_miner.py` (using `fetch.fetch_html_in_memory()` before scrubbing).
- **Sequential Google `Harness²` (`k=2`):** `harness2_engine.py` uses `vendor-refs/harness2` (`R=4k=8`, `P=3k=6`) with a non-saturating commercial-spend objective.
- **Auto-Reaudit (`F0b`):** `reaudit.py` re-evaluates prior `v6/evidence.jsonl` rows when classifier/clustering hashes change.
- **Post-`RANKED` MVP Specs (`F10b`):** `mvp_spec_generator.py` writes scoped 2-week 1-feature MVP specs gated by `LOCKED_PENDING_VALIDATION`.

## 2. Pre-Release Calibration (`v6_run_301`–`303` -> `v6_run_304`–`305`)
- `v6_run_301`–`303` accumulated `233` verified evidence rows (`0` PII), with `Harness²` sequential `k=2` adopting `DOM_r2` (`0.4787 -> 0.5587`, `+7` query veins) in `v6_run_301`, and `pro` Agentic Proposer authoring `runs/v6_run_302/h2_llm_proposal.json`.
- However, `v6_run_303` produced `0 LEADS / 0 RANKED` (`commercial_money_rate=0.0258`) due to 6 concrete code bugs: EUR/GBP/Shopify `"charged €362.31"` / `"Charged $399.99"` and RemoteOK ops hiring missed by `pain_classifier.py`/`money_verifier.py`, JS `recordIsAboveFold` noise in Google Play scrapes, `semantic_cluster.py` assignment/purity threshold mismatch, and 7 Shopify + 1 Google Play HTTP 404 slugs.
- Fixed all 6 bugs, re-locked the 12 V6 files via `relock.py --init --add` before `v6_run_304`, and verified `ALL_V6_UNIT_TESTS_PASSED` + `GOLD_AND_CALIBRATION_CHECKS_OK`.

## 3. Live Cycle Progression (`v6_run_301` -> `v6_run_305`)
- `v6_run_304` (`seed=304`): `F0b` auto-reaudited `25` prior rows (`reaudited: true`), evaluated `490` signals (`commercial_money_rate=0.098`, `Median Purity=1.0`), promoted `3` `PARKED` candidates (`V6-CAND-304-03`, `V6-CAND-304-08`, `V6-CAND-304-06`), `order_swap_consistency=1.0`, `0` PII.
- `v6_run_305` (`seed=305`): Evaluated `741` signals (`716` unique in inventory, `55` confirmed buyer money quotes, `52` commercial), `commercial_money_rate=0.0877`, `Median Purity=1.0`, **`RANKED=2`** (`V6-CAND-304-03` Shopify Billing Tier Shock Elo `1522.44` in Lane A; `V6-CAND-304-09` India Upi Autopay Leak Guard Elo `1499.59` in Lane B), `PARKED=2`, `KILLED=0`, generated `2` `F10b` MVP specs (`experiments/v6_mvp_specs/`), authored `4` persistent dossiers (`v6/dossiers/*.json`), `0` PII.
- `weekly.py --week 2026-W52`: Generated `final-reports/v6_weekly_2026-W52.md` (`0` PII).
