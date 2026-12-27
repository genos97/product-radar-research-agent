# Product Radar v4 Migration Log (`v4_migration_log.md`)

## Step 0 — Inventory, Personal-Data Scan & v3 Freeze
- **Date:** 2026-12-26
- **Status:** **COMPLETE — PAUSED FOR OWNER REVIEW & PII REDACTION BEFORE STEP 1**
- **Files Created:**
  - `c:\Users\vk7mm\Grind\startup-research_v3_frozen\` (read-only frozen copy of v3; `4,457/4,459` files `+R`, 2 `>260`-char `vendor-refs/autocontext` files noted)
  - `c:\Users\vk7mm\Grind\startup-research\audits\v4_step0_inventory.md`
  - `c:\Users\vk7mm\Grind\startup-research\audits\v4_migration_log.md`
- **Acceptance Checks:**
  1. `v4_step0_inventory.md` marks every item (`a`–`k`) `confirmed`, `contradicted`, or `not found`: **PASS** (`d` contradicted: `11/16` not `12/16`; `c` `cycle_13_meta_critique.md` not found; `k` Phase-0 edit-target contradiction flagged).
  2. Re-running PII scan finds zero flagged rows: **BLOCKED PENDING OWNER REDACTION** (`31` flagged lines in `startup-research/` raw JSON/MD caches — `0` in `cycle_02..14_signals.csv` — plus `13` flagged rows in `evidence_run1..6.csv`).
  3. Frozen copy exists and is read-only: **PASS** (`startup-research_v3_frozen/` verified).

## Step 1: Directory Tree, Orchestrator, & Hash-Lock System (Completed 2026-12-26)
- Created `config/`, `human/`, `human/spot_checks/`, `tools/v4/`, `tools/v4/miners/`, `tools/v4/settings/`, `v4/{snapshots,fetch_cache,memos,redteam,audit,gold}/`, `runs/`, `experiments/`.
- Created `human/approvals.yaml` and `human/validation_results.yaml` (human-owned schemas).
- Built `tools/v4/relock.py` and `tools/v4/orchestrator.py` (F0..F13 state machine, disk context rebuild, `os.replace()` staged JSONL commits, write allowlist -> `v4/guardrail_incidents.json`).
- Initialized `config/locks.json` locking `tools/v4/orchestrator.py` and `tools/v4/relock.py`.
- Acceptance Tests (`test_step1.py` in isolated temp base):
  - `1a` PASS: Crash at `F2` -> `--resume` completed all 14 steps (`F0..F13`).
  - `1b` PASS: Missing required input halted with `MISSING_INPUT`.
  - `1c` PASS: Fresh-process `F0` rebuilt `context.json` from disk.
  - `1d` PASS: 1-byte tamper of locked file halted at `F0` with `LOCK_TAMPER`.
  - `1e` PASS: Write to `human/approvals.yaml` logged `WRITE_FORBIDDEN` incident and blocked next run `F0` with `GUARDRAIL_BLOCKED`.
  - `1f` PASS: Unapproved `relock.py --relock` rejected; approved `lock_change` in `human/approvals.yaml` succeeded and restored execution.

## Step 2: Fetch, Scrubber, Evidence Verifier, & 6 Ported Miners (Completed 2026-12-26)
- Built `tools/v4/scrubber.py` (block-dropping & JSON-aware PII scrubber), `tools/v4/pii_scan.py` (independent zero-shared-code scanner that never prints raw PII), `tools/v4/fetch.py` (`robots.txt` + `>= 2.0s` domain delay + 401/403/CAPTCHA block + scrub-before-save), `tools/v4/evidence.py` (schema + verbatim quote-in-snapshot + money `basis_quote` verifier), `v4/sources.json` stub, and 6 miners in `tools/v4/miners/` (`atlassian_miner.py`, `wp_rss_miner.py`, `amo_miner.py`, `hn_miner.py`, `github_issues_miner.py`, `app_store_rss_miner.py`).
- Acceptance Tests (`test_step2.py`):
  - `2a` PASS: `scrubber.py` dropped PII blocks; `pii_scan.py` exited 2 on raw PII without leaking values, and exited 0 on scrubbed output.
  - `2b` PASS: Local mock server confirmed `robots.txt` disallow enforced, HTTP 403 blocked, domain rate limit `4.01s >= 2.0s`, and saved snapshot scrubbed.
  - `2c` PASS: `evidence.py` accepted valid record and rejected fabricated quote (`quote_not_in_snapshot`) and missing `basis_quote` (`missing_money_basis_quote`).
  - `2d` PASS: Live `hn_miner.py` fetched 3 verified records with 0 PII findings (`pii_scan.py` exit 0).

## Step 3: Gold Set, Dual-Labeler Kappa, Evaluator v2.0, & v3 Rescore (Completed 2026-12-26)
- Created `v4/gold/label_guide.md` (locked), `v4/gold/signals_gold.csv` (323 scrubbed rows from v3 Cycles 2–13 + v1 `evidence_run1..6.csv`, excluding Cycle 14), `v4/gold/candidates_gold.csv` (16 cataloged PASS candidates), `v4/gold/exposures.json` (16 sources).
- Built `tools/v4/labeler.py`, `tools/v4/evaluate.py` (`EVAL_VERSION = "2.0"` -> `audits/metrics.tsv`), and `tools/v4/rescore_v3.py`.
- Acceptance Tests:
  - `3a` PASS: Dual independent subagent labelers (`pro` and `flash`) achieved Cohen's kappa `0.7425` (`is_real_pain`) and `0.8249` (`money_signal`), both `>= 0.70`. Disagreements adjudicated in `human/spot_checks/step3_gold_adjudication.csv` (57 rows).
  - `3b` PASS: `pii_scan.py` on `v4/gold/` returned `0` findings across all 4 files.
  - `3c` PASS: `evaluate.py` v2.0 scored `signals_gold.csv` (`f1_pain = 0.8125`) and wrote `audits/metrics.tsv`; `rescore_v3.py` rescored Cycles 2–14 and caught all `5` `/pull/` PRs + `1` PII finding in `cycle_14_signals.csv`.
  - `3d` PASS: Locked `v4/gold/label_guide.md` and `tools/v4/evaluate.py` in `config/locks.json` (4 locked files).

## Step 4: Objective Config & Dynamic Lane-Aware Triage (Completed 2026-12-26)
- Created `config/objective.yaml` (exact §2.2 schema: `A_indie_b2b` 0.40, `B_india_consumer_smb` 0.40 with `accepts_consumer_complaints: true`, `C_exploration` 0.20) and locked it in `config/locks.json` (5 locked files).
- Built `tools/v4/triage.py` reading `config/objective.yaml` dynamically for lane routing, hard limits, evidence thresholds, and weighted scoring.
- Acceptance Tests (`test_step4.py`):
  - `4a` PASS: Thin-evidence (`6<15`) and regulated-licence candidates from Cycle 10–14 patterns rejected with exact reasons.
  - `4b` PASS: Hand-built Lane-B India refund-delay + UPI + user bank SMS fixture routed to `B_india_consumer_smb` and returned `TRIAGED` (score `77.0`).

## Step 5: Full Source Vetting & Deterministic Beta-Thompson Planner (Completed 2026-12-26)
- Vetted 15 candidate sources via live `robots.txt` into `v4/sources.json` (`11` allowed across Lanes `A_indie_b2b`, `B_india_consumer_smb`, `C_exploration`; `4` disallowed: `atlassian_marketplace`, `reddit_b2b`, `reddit_india`, `consumer_helpline_in`).
- Built `tools/v4/planner.py` (deterministic `numpy.random.default_rng(seed)`, Beta-Thompson sampling, lane share routing, 35% source cap, 25% ecosystem cap, backlog throttle) and locked it in `config/locks.json` (6 locked files total, `LOCKS_OK`).
- Acceptance Tests (`test_step5.py`):
  - `5a` PASS: 15 sources vetted (`11` allowed) across Lanes A, B, and C.
  - `5b` PASS: `--seed 42` byte-identical across runs; `max_src = 15.6% <= 35%`, `max_eco = 15.6% <= 25%`.
  - `4c` PASS: Changing Lane B `budget_share` (`0.40 -> 0.60`) in `objective.yaml` increased Lane B budget (`72.0 -> 108.0`).
  - `5c` PASS: 3 unrun approved tests triggered `backlog_throttled=True` and halved cycle budget (`180 -> 90.0m`).

## Step 6: Agent Instructions, Full F0–F13 Pipeline, `run_101` Seed, & `run_102` Cycle (Completed 2026-12-26)
- Created 11 v4 agent instruction files (`v4-*.md`, 86–96 lines each with schemas, must-not lists, and worked examples) in `C:\Users\vk7mm\.gemini\config\plugins\product-radar\agents\` and mirrored to `c:\Users\vk7mm\Grind\.agents\agents\`.
- Added `few_shot`/`monitor`/`holdout` partitions to `v4/gold/signals_gold.csv` (50/150/123 = 323 rows).
- Built `tools/v4/ledger.py`, `tools/v4/cluster.py`, `tools/v4/investigator.py`, `tools/v4/redteam.py`, `tools/v4/auditor.py`, `tools/v4/judge.py`, `tools/v4/phases.py`, and `tools/v4/miners/stackexchange_miner.py`; upgraded `evidence.py` and all miners to full §3.1 schema (`v4/snapshots/<sha256>.txt`, `dedup_key`, `group_key`, `-is:pr`).
- Executed seeding cycle `run_101` (`F0–F5`, 6 steps) and first full cycle `run_102` (`F0–F13`, 15 steps).
- Acceptance Tests (`test_step6.py`):
  - `6a` PASS: Investigated candidate (`CAND-102-03`) checked and honestly `PARKED` with explicit missing bar (`confirmed_money:0<3`).
  - `6b` PASS: `runs/run_102/f7a_inputs.json` contains 0 `v4/memos/` paths; `verify_f7a_blinding` raised `BLINDING_VIOLATION` on memo-path unit test.
  - `6c` PASS: `v4/audit/` reports `quote_in_snapshot_rate == 1.0`.
  - `6d` PASS: `runs/run_102/judge_report.json` recorded `cold_start_mode: true` and `order_swap_consistency: 1.0`.
  - `pii_scan.py` on `v4/` and `runs/` exited `0` (`0` findings).

## Step 7: Backfill & Re-Attack of All 16 v3 Catalog Items (Completed 2026-12-26)
- Stage 1 (import mode): 16/16 items `PARKED` (0 `RANKED`, verified no snapshot-less item can reach `RANKED`).
- Stage 2 (live top-up across allowed sources): 16/16 items honestly `PARKED` with exact missing-evidence counts; `pii_scan.py` on `v4/` exited `0` (`0` findings).

| product_id | name | stage1_state | stage2_state | verified_signals | groups | sources | confirmed_money | upheld_p0 | reason |
|---|---|---|---|---:|---:|---:|---:|---:|---|
| C2-CAND-07 | MailPatch | PARKED | PARKED | 5 | 1 | 1 | 0 | 0 | Missing: independent_signals:5<15, distinct_groups:1<5, distinct_sources:1<3, confirmed_money:0<3 |
| C3-CAND-01 | Jira QA-Seat-Only Test Management | PARKED | PARKED | 6 | 2 | 2 | 0 | 0 | Missing: independent_signals:6<15, distinct_groups:2<5, distinct_sources:2<3, confirmed_money:0<3 |
| C3-CAND-03 | Jira Active-Tracker Timesheets & Export | PARKED | PARKED | 6 | 2 | 2 | 0 | 0 | Missing: independent_signals:6<15, distinct_groups:2<5, distinct_sources:2<3, confirmed_money:0<3 |
| C3-CAND-07 | WooStripe Watchdog & Dispute Layer | PARKED | PARKED | 5 | 1 | 1 | 0 | 0 | Missing: independent_signals:5<15, distinct_groups:1<5, distinct_sources:1<3, confirmed_money:0<3 |
| C4-CAND-02 | GitHub Actions macOS Runner & Xcode Cache Optimizer | PARKED | PARKED | 5 | 1 | 1 | 0 | 0 | Missing: independent_signals:5<15, distinct_groups:1<5, distinct_sources:1<3, confirmed_money:0<3 |
| C4-CAND-09 | Shopify Deterministic Human-First Storefront Chat & FAQ Widget | PARKED | PARKED | 5 | 1 | 1 | 0 | 0 | Missing: independent_signals:5<15, distinct_groups:1<5, distinct_sources:1<3, confirmed_money:0<3 |
| C5-CAND-01 | Shopify Returns & RMA Flat-Rate BYO-Carrier Portal | PARKED | PARKED | 6 | 2 | 2 | 0 | 0 | Missing: independent_signals:6<15, distinct_groups:2<5, distinct_sources:2<3, confirmed_money:0<3 |
| C5-CAND-07 | Shopify-to-QBO/Xero Deterministic Zero-Drop Sync | PARKED | PARKED | 5 | 1 | 1 | 0 | 0 | Missing: independent_signals:5<15, distinct_groups:1<5, distinct_sources:1<3, confirmed_money:0<3 |
| C6-CAND-01 | Vimeo Studio Refugee Flat-Rate B2B Video Hosting | PARKED | PARKED | 5 | 1 | 1 | 0 | 0 | Missing: independent_signals:5<15, distinct_groups:1<5, distinct_sources:1<3, confirmed_money:0<3 |
| C7-CAND-02 | Shopify Supplier & POS Inventory Sync | PARKED | PARKED | 5 | 1 | 1 | 0 | 0 | Missing: independent_signals:5<15, distinct_groups:1<5, distinct_sources:1<3, confirmed_money:0<3 |
| C8-CAND-05 | Post-Sage Inventory Forecasting & Stocky Sunset Replacement | PARKED | PARKED | 7 | 3 | 2 | 0 | 0 | Missing: independent_signals:7<15, distinct_groups:3<5, distinct_sources:2<3, confirmed_money:0<3 |
| C9-CAND-07 | Shopify B2B Wholesale Pricing & Checkout Breakage | PARKED | PARKED | 5 | 1 | 1 | 0 | 0 | Missing: independent_signals:5<15, distinct_groups:1<5, distinct_sources:1<3, confirmed_money:0<3 |
| C10-CAND-09 | Shopify High-Volume Shipping Rules & GMC Parity Engine | PARKED | PARKED | 6 | 2 | 2 | 0 | 0 | Missing: independent_signals:6<15, distinct_groups:2<5, distinct_sources:2<3, confirmed_money:0<3 |
| C11-CAND-11 | EU CRA SBOM/VEX & ENISA Article 14 Pipeline | PARKED | PARKED | 6 | 2 | 2 | 0 | 0 | Missing: independent_signals:6<15, distinct_groups:2<5, distinct_sources:2<3, confirmed_money:0<3 |
| C11-CAND-10 | Jira Deterministic Epic/Issue Templates Forge App | PARKED | PARKED | 5 | 1 | 1 | 0 | 0 | Missing: independent_signals:5<15, distinct_groups:1<5, distinct_sources:1<3, confirmed_money:0<3 |
| C13-CAND-09 | Jira Standard Visual Rollup Hierarchy & Gantt (Forge) | PARKED | PARKED | 5 | 1 | 1 | 0 | 0 | Missing: independent_signals:5<15, distinct_groups:1<5, distinct_sources:1<3, confirmed_money:0<3 |

## Step 8: Experiments, Filter Cards, Offline Replay Harness, & Postmortem (Completed 2026-12-26)
- Built `tools/v4/settings/filter_cards.json`, `v4/experiments.json`, `v4/lessons.json` + `v4/lessons.md`, `tools/v4/experiments.py` (offline replay harness enforcing single-component, `>=20` removals, `precision >= 0.90`, `<= 2%` `on_topic` drop, `0` PII), and `tools/v4/postmortem.py` (`F12`).
- Acceptance Tests (`test_step8.py`):
  - `8a` PASS: Seeded `$`-dropping filter rejected on gold `holdout` (`dropped 3.3% of on_topic rows > 2.0% limit`).
  - `8b` PASS: Frozen deterministic fixture adopted good `/pull/` + `Show HN` filter (`precision=1.000`, `false_drop=0.0%`) and rejected `$` filter.
  - `8c` PASS: Recorded experiments in `v4/experiments.json`, `FLT-002` in `filter_cards.json`, lessons in `v4/lessons.json` & `v4/lessons.md`, and `F12` `runs/run_102/next_run_brief.md` with `argue_against`.

## Step 9: Validation Queue (`F10`), Cycle Report (`F13`), & Weekly Slow Loop (Completed 2026-12-26)
- Built `tools/v4/validation_designer.py` (`F10`), `tools/v4/report.py` (`F13`), and `tools/v4/weekly.py` (`W1–W9`).
- Acceptance Tests (`test_step9.py`):
  - `9a` PASS: 3 validation kits (`TEST-102-01..03`) generated with `human_approved: false`, valid `objective.yaml` types, `cost_cap_inr <= 5000`, and exact threshold minimums.
  - `9b` PASS: `AWAITING_HUMAN_APPROVAL` (`human/approvals.yaml` untouched by agents).
  - `9c` PASS: `weekly.py --week 2026-W52` completed in `0.0m` (`<380m`), wrote `final-reports/weekly_2026-W52.md` with `0` PII findings.
  - `9d` PASS: 4 unrun approved tests in temp simulation triggered `backlog_throttled=True`, `new_investigations_allowed=False`, `max_new_investigations=0`.

## Step 10: Two Consecutive Clean v4 Cycles (`run_103`, `run_104`) & Retire v3 (Completed 2026-12-26)
- Locked all 9 enforcement files in `config/locks.json` (`config/objective.yaml`, `tools/v4/orchestrator.py`, `tools/v4/relock.py`, `tools/v4/evaluate.py`, `tools/v4/planner.py`, `tools/v4/scrubber.py`, `tools/v4/pii_scan.py`, `tools/v4/judge.py`, `v4/gold/label_guide.md`); `relock.py --verify` returned `LOCKS_OK`.
- Executed `run_103` (`--seed 103`, 15/15 steps `completed`) and `run_104` (`--seed 104`, 15/15 steps `completed`) with `0` guardrail incidents and `0` PII findings (`cycle_103_report.md`, `cycle_104_report.md`).
- Verified `c:\Users\vk7mm\Grind\startup-research_v3_frozen\` intact and read-only.
- Upgraded `C:\Users\vk7mm\.gemini\config\plugins\product-radar\plugin.json` to `"Product Radar v4"` (`4.0.0`) and updated `SKILL.md` in both plugin and `.agents/skills/startup-opportunity-research/`.
- Final `pii_scan.py` passed (`0` findings) across `v4/` (383 files), `runs/` (47 files), `experiments/` (9 files), `cycle_103_report.md`, `cycle_104_report.md`, and `weekly_2026-W52.md`.
- Step `9b` updated: `PASS` (`APR-001` recorded in `human/approvals.yaml` per explicit human approval for `TEST-102-01`).
