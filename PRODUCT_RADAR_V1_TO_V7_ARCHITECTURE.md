# Product Radar (v1 → v7): Complete Architecture, Evolution & Pipeline Guide

> **Purpose:** This document is the complete, self-contained technical blueprint of **Product Radar** as built on disk (`c:\Users\vk7mm\Grind\startup-research\`). It explains **why every version from v1 to v6 failed or leaked**, **what v7 enforces in code**, and **how every stage of the pipeline (`F0`–`F13`, `F0b`, `F10b`, `F10c`, `Harness²`, and the Weekly Slow Loop) works** so any engineer, founder, or auditor can understand the entire system end to end.

---

## 1. Core Philosophy: Why This System Exists

Traditional AI "startup idea prompts" fail because they ask an LLM to **invent** ideas from thin air, producing generic AI wrappers (chatbots, trackers, dashboards) with no verified buyer pain and zero willingness to pay (WTP).

**Product Radar** flips the paradigm:
1. It is **not** an idea generator. It is a **deterministic, tamper-locked, evidence-driven research and falsification pipeline**.
2. Every opportunity must start as **verbatim, scrubbed, snapshot-verified complaints** from real budget-holding buyers or operators who are already **paying for software or losing money**.
3. An independent **blind adversarial Red Team** tries to kill every candidate *without* reading the investigator's memo.
4. A **code-enforced decision table** (`judge.py`) promotes candidates to `RANKED`, holds them as `PARKED`, or executes `KILLED` based strictly on hard numeric bars—never LLM enthusiasm.
5. **No production application code is written** until a human owner executes a pre-registered `north_star` paid validation test (`paid_pilot`, `paid_preorder`, `deposit`, or `signed_loi`) and logs `outcome: passed` in `human/validation_results.yaml` (`BUILD_GATE: LOCKED_PENDING_VALIDATION`).

---

## 2. Full Version Evolution (`v1` → `v7`)

Each version remained **strictly isolated on disk** so prior runs and lockfiles are never overwritten and regressions remain auditable.

| Version | Era / Runs | Core Architecture | What Failed or Leaked | What the Next Version Fixed in Code |
|---|---|---|---|---|
| **v1** | Pre-system & Cycle 1 (`evidence_run1..6.csv`) | Broad multi-sector problem dumps, 2-line agent stubs, generic 12-criterion B2B scorecard. | Blind to Reddit/G2/Capterra HTTP 403 walls; over-indexed on consumer refund rants (`ConsumerComplaints.in`); zero distribution or WTP gates; killed 5/7 ideas late. | Replaced with native plugin, stdlib Python miners, Hard Gates A–E, and Day-1 MoR checks (`v2`). |
| **v2** | Cycle 2 | Added `product-radar` plugin, 3 Python miners, **5 Hard Gates (A–E)**, **100-pt Distribution-First Scorecard**. | Mined cliché horizontal SaaS terms (`typeform`, `calendly`, `zapier`, `loom`, `mailchimp`); 39.2% of signals were marketing descriptions, not complaints; no cross-cycle memory. | Added 8 specialist agents, B2B ecosystem miners, locked evaluator, and cross-cycle memory (`v3`). |
| **v3** | Cycles 3–14 (`startup-research_v3_frozen/`) | 8 specialized agents (`Ecosystem Shift Hunter`, `Meta-Self-Critic`), `mine_b2b_ecosystems.py`, `evaluate_cycle_metrics.py`, `tested_topics_memory.json`, `master_product_catalog`. | Cataloged 16 products without raw verbatim snapshots; leaked `/pull/` PRs and 1 PII row in `cycle_14_signals.csv`; lacked hard file locks, blind Red Team, and `money.basis_quote` verification. | Frozen read-only; rebuilt ground-up with durable orchestrator, scrubber, locks, gold set, and blind Red Team (`v4`). |
| **v4** | `run_101`–`run_108` (`v4/`, `config/locks.json`) | Durable `F0..F13` state machine, `os.replace()` atomic commits, `relock.py` hash-locks, block-dropping `scrubber.py`, independent `pii_scan.py`, gold set (323 rows, κ `0.7425`/`0.8249`), `objective.yaml` 3-lane portfolio (A `40%`, B India `40%`, C `20%`), Beta-Thompson planner, blinded `F7a` Red Team, `F8` Auditor, `F9` Judge, `F12` offline replay harness. | Diluted `*_general` catch-all buckets; 5-star WordPress praise leaked into complaints; `"works fine"` & `$1.8B` macro-news triggered money FPs; `0` Lane B India ranked; `0` Red-Team kills. | Built true pain-polarity & context-aware money verifiers, banned `*_general` buckets, enforced purity gate & P0 kills (`v5`). |
| **v5** | `v5_run_201`–`v5_run_203` (`v5/`, `config/v5_locks.json`) | `pain_classifier.py` (rejects 4–5★ praise, Show HN promo, `/pull/` PRs, M&A news), `money_verifier.py` (strips `"works fine"`), `semantic_cluster.py` (15 verticals, zero `*_general`, purity `>= 0.70` LEAD / `>= 0.75` RANKED), `redteam.py` (`BLINDING_VIOLATION` + P0 kill rules), gold v5 (473 rows, κ `0.9071`/`0.8096`), persistent `v5/dossiers/*.json`. | **`0 RANKED`** — over-relied on free developer bug trackers (GitHub Issues, StackOverflow, WP Support Forums) yielding only `1.8%` money rate; `"WooCommerce Subscriptions"` plugin-name triggered money FPs. | Added `APR-002` plugin-name fix & Google `Harness²` in `v5.1`; pivoted source mix to commercial spend in `v6`. |
| **v5.1 + `Harness²`** | `v5_run_204`–`v5_run_206` | Vendored **`google-research/harness2`** (Apache-2.0) into `vendor-refs/harness2/`; added 8-component editable harness (`c1..c8`), Experience Library, `APR-002` fix, strict Lane A/B isolation, TF-IDF bar `0.09`, and claim dedup. | `Harness²` proved self-improvement (`0.152 → 0.302 → 0.3213`, then honestly held `BASE` on `v5_run_206`), raising yield to 11 verified money quotes—but still anchored on bug trackers (`0 RANKED`). | Pivoted mines to paid storefronts & B2B ops hiring, added Commercial Spend Gate, sequential `k=2`, `F0b`, and `F10b` (`v6`). |
| **v6** | `v6_run_301`–`v6_run_305` (`v6/`, `config/v6_locks.json`) | 4 new high-WTP miners (`shopify_reviews_miner.py`, `google_play_in_miner.py`, `remoteok_jobs_miner.py`, `devto_miner.py`) with `fetch_html_in_memory()` (parses before scrubbing so CSS/JS digits never wipe reviews); Commercial Spend Gate (`>= 2` commercial money quotes; `P0_BUG_TRACKER_ONLY`); **Sequential `Harness²` (`k=2`, `R=8, P=6`)**; **`F0b` Auto-Reaudit (`reaudit.py`)**; **`F10b` MVP Specs (`mvp_spec_generator.py`)**. Achieved `716` unique rows, `55` money quotes (`52` commercial), **`RANKED=2`**. | Dossier audit caught **6 residual leaks**: (1) `"blocked for one month"` PhonePe FP, (2) `₹3` micro-fee FP, (3) Play Store HTML changelog snippets, (4) HN `"Who wants to be hired?"` cited in Red Team, (5) dev-forum spillover into India UPI, (6) narrow 2-source coverage missing US B2B SaaS & WP 1★ paid buyers. | Fixed all 6 leaks in code, expanded to 30+ live-verified Global B2B & India B2B/SMB sources, and added **Phase 7 20-Point Validation Playbooks** (`v7`). |
| **v7 (Phase 7, Current)** | `v7_run_401`–`v7_run_404` (`v7/`, `config/v7_locks.json`, Plugin `7.0.0`) | All 6 V6 leak fixes enforced in locked code; added **10 US B2B iOS SaaS RSS apps** (`QuickBooks`, `Xero`, `FreshBooks`, `Gusto`, `Square`, `Shopify`, `Jira`, `HubSpot`, `Mailchimp`, `Calendly`), **WordPress 1-star review RSS** (`?filter=1`), **11 India B2B/SMB/OTA Play & iOS apps** (`IndiaMART`, `Justdial`, `Zoho Books`, `Shiprocket`, `Razorpay`, `BharatPe`, `OkCredit`, `Goibibo`, `Cleartrip`, `Ixigo`, `EaseMyTrip`); **16 sharp commercial verticals** with `BAN_DEV_TRACKER_VERTICALS`; **`F10c` Phase 7 Validation Validator (`phase7_validator.py`)** generating 12-criterion weighted scorecards & 20-point Day 1–14 zero-code playbooks. | **Current live state after `v7_run_404`:** `1,160` verified rows (`82` money quotes, `80` commercial), `0` HTML/one-month/₹3 leaks, `Median Purity = 1.0`, **`RANKED=2`**, **`PARKED=5`**, **`KILLED=1`**, `8` enriched `pro` dossiers, `5` Phase 7 Playbooks, `0` PII, all 4 lockfiles (`v4`/`v5`/`v6`/`v7`) `LOCKS_OK`. | Ready for human-run `north_star` validation (`V7-TEST-404-02`, `V7-TEST-404-01`). |

---

## 3. Directory & Isolation Architecture

```text
c:\Users\vk7mm\Grind\startup-research\
├── config/
│   ├── locks.json / objective.yaml             # v4 (read-only, LOCKS_OK)
│   ├── v5_locks.json / v5_objective.yaml       # v5 (read-only, LOCKS_OK)
│   ├── v6_locks.json / v6_objective.yaml       # v6 (read-only, LOCKS_OK)
│   └── v7_locks.json / v7_objective.yaml       # v7 (12 SHA-256 locked files, LOCKS_OK)
├── human/                                      # HUMAN-OWNED (agents forbidden from writing)
│   ├── approvals.yaml                          # Lock-change & experiment budget approvals
│   ├── validation_results.yaml                 # Real-world paid test outcomes (BUILD_GATE)
│   └── spot_checks/                            # Gold adjudication spreadsheets
├── tools/
│   ├── v4/, v5/, v6/                           # Frozen prior versions
│   └── v7/                                     # Active V7 Engine
│       ├── orchestrator.py                     # Durable F0..F13 state machine (LOCKED)
│       ├── phases.py                           # Phase dispatcher
│       ├── relock.py                           # SHA-256 lock verifier (LOCKED)
│       ├── reaudit.py                          # F0b auto-reaudit & stale purger (LOCKED)
│       ├── planner.py                          # Beta-Thompson 3-lane planner (LOCKED)
│       ├── fetch.py                            # robots.txt + rate-limit + in-memory HTML
│       ├── scrubber.py                         # Block-dropping & JSON-aware PII scrubber (LOCKED)
│       ├── pii_scan.py                         # Independent zero-shared-code PII scanner (LOCKED)
│       ├── pain_classifier.py                  # Pain polarity & noise filter (LOCKED)
│       ├── money_verifier.py                   # Context-aware buyer money verifier (LOCKED)
│       ├── evidence.py                         # Schema & quote-in-snapshot verifier
│       ├── ledger.py                           # Atomic os.replace() JSONL ledger helpers
│       ├── semantic_cluster.py                 # 16 verticals + purity + lane isolation
│       ├── triage.py                           # Lane-aware hard-limit & score triage
│       ├── investigator.py                     # Multi-source F6 deep investigator
│       ├── redteam.py                          # Blind F7a 10-vector P0 killer + F7b gap check
│       ├── auditor.py                          # F8 quote/URL/purity/commercial-money auditor
│       ├── judge.py                            # F9 order-swapped Elo & §6.4 decision table (LOCKED)
│       ├── evaluate.py                         # EVAL_VERSION 4.0 evaluator (LOCKED)
│       ├── postmortem.py                       # F12 failure audit & next_run_brief.md
│       ├── experiments.py                      # Offline replay harness
│       ├── harness2_engine.py                  # Google Harness² sequential k=2 engine
│       ├── validation_designer.py              # F10 north-star validation kit generator
│       ├── mvp_spec_generator.py               # F10b 2-week MVP spec generator (BUILD_GATE)
│       ├── phase7_validator.py                 # F10c 12-criterion scorecard & 20-pt playbooks
│       ├── inventory.py                        # Merges ledgers + persistent dossiers + specs
│       ├── report.py                           # F13 one-page cycle report writer
│       ├── weekly.py                           # Weekly slow loop (W1–W9)
│       ├── v7_mandate.py                       # ANTI_FAILURE_HIGHLIGHT & COMMERCIAL_MONEY_SOURCES
│       ├── validate_customizations.py          # Checks YAML frontmatter across 41 plugin/skill files
│       ├── settings/
│       │   ├── vein_queries.json               # 4 rotated commercial-spend query packs
│       │   ├── us_b2b_ios_apps.json            # 10 verified US B2B Apple App Store IDs
│       │   ├── india_ios_apps.json             # 16+ verified India consumer/B2B/OTA iOS IDs
│       │   └── india_gplay_apps.json           # 22 verified India Google Play package IDs
│       └── miners/                             # 10 compliant public API / RSS / HTML miners
├── v7/                                         # Active V7 State & Ledgers
│   ├── sources.json                            # Source registry (allowed/disallowed + Beta priors)
│   ├── evidence.jsonl                          # Append/rev-versioned verified evidence rows
│   ├── candidates.jsonl                        # Candidate state machine (LEAD→TRIAGED→...→RANKED/PARKED/KILLED)
│   ├── claims.jsonl                            # Verified pricing/competitor claims
│   ├── weak_signals.jsonl                      # Below-threshold clusters + unmatched_no_general_allowed
│   ├── validation_tests.jsonl                  # Pre-registered validation tests
│   ├── beliefs.json                            # B1–B3 falsifiable belief statuses
│   ├── experiments.json                        # Offline filter experiments
│   ├── classifier_fingerprint.json             # SHA-256 of pain/money/cluster code for F0b
│   ├── guardrail_incidents.json                # Any forbidden-write attempts (blocks F0 until resolved)
│   ├── snapshots/<sha256>.txt                  # Immutable scrubbed plain-text proof snapshots
│   ├── fetch_cache/                            # Content-addressed scrubbed fetch cache
│   ├── memos/                                  # F6 investigation memos (BLOCKED from F7a!)
│   ├── redteam/                                # F7a/F7b blind 10-vector attack reports
│   ├── audit/                                  # F8 deterministic audit reports
│   ├── dossiers/<cand_id>.json                 # Persistent pro-audited dossiers (never overwritten)
│   ├── gold/                                   # signals_gold_v7.csv (473 rows) + label_guide_v7.md (LOCKED)
│   ├── harness/                                # Editable Harness² 8-component tree (c1..c8)
│   └── harness_library/sequential/             # Experience library (EXPERIENCE.md + INDEX.md)
├── runs/v7_run_NNN/                            # Per-cycle manifests, plan, logs, h2_context, h2_report
├── experiments/
│   ├── v7_mvp_specs/                           # F10b 2-week 1-feature MVP specs (LOCKED_PENDING_VALIDATION)
│   └── v7_validation_kits/                     # F10/F10c Phase 7 20-Point Validation Playbooks
├── final-reports/
│   ├── v7_product_inventory.{md,csv}           # Living ranked/parked/killed inventory
│   ├── v7_phase7_validation_master_report.md   # Master 12-criterion + 20-pt validation report
│   ├── v7_cycle_NNN_report.md                  # Per-cycle one-page report
│   └── v7_weekly_YYYY-WNN.md                   # Weekly slow-loop report
├── audits/
│   ├── v7_metrics.tsv                          # Rolling EVAL_VERSION 4.0 metrics log
│   └── v7_migration_log.md                     # Migration, calibration & gate history
└── vendor-refs/harness2/                       # Cloned google-research/harness2 (Apache-2.0)
```

**Plugin Layer (`version: 7.0.0`):**
- `C:\Users\vk7mm\.gemini\config\plugins\product-radar\plugin.json`
- `C:\Users\vk7mm\.gemini\config\plugins\product-radar\skills\product-radar\SKILL.md`
- `c:\Users\vk7mm\Grind\.agents\skills\startup-opportunity-research\SKILL.md` (workspace mirror)

---

## 4. End-to-End Pipeline Architecture Diagram

```mermaid
flowchart TD
    F0["F0: Safety Gate (verify v7_locks.json, unresolved incidents, rebuild context.json)"] --> F0b["F0b: Auto-Reaudit (reaudit.py if classifier hash changed)"]
    F0b --> F1["F1: Beta-Thompson 3-Lane Planner (planner.py, priority_lane_slot)"]
    F1 --> F2["F2: Multi-Ecosystem Mining (10 miners + c8 purity_hook.py)"]
    F2 --> F3["F3: Evidence Hygiene & On-Topic Labeling Summary"]
    F3 --> F4["F4: Semantic Clustering (16 verticals, Lane A/B isolation, purity >= 0.70)"]
    F4 --> F5["F5: Lane-Aware Triage (LEAD -> TRIAGED)"]
    F5 --> F6["F6: Deep Commercial Investigator (multi-source + memos + claims)"]
    F6 --> F7a["F7a: BLIND Red Team (10 vectors, NO memos, HN hiring filtered, P0 kills)"]
    F7a --> F7b["F7b: Unblinded Gap Check (post-memo conclusion gaps)"]
    F7b --> F8["F8: Strict Deterministic Auditor (100% snapshot + URL + comm-money)"]
    F8 --> F9["F9: Order-Swapped Pairwise Judge (Elo + §6.4 table -> RANKED/PARKED/KILLED)"]
    F9 --> F10["F10: Validation Designer + F10b MVP Specs + F10c Phase 7 20-Pt Playbooks"]
    F10 --> F11["F11: EVAL_VERSION 4.0 + Independent PII Scan (halts on PII > 0)"]
    F11 --> F12["F12: Postmortem + Google Harness² Sequential k=2 (R=8, P=6)"]
    F12 --> F13["F13: Cycle Report + Persistent Dossier Inventory Merge"]
    F13 --> W["Weekly Slow Loop (weekly.py): Locks + Harness Library + Pool Calibration"]
```

---

## 5. Step-by-Step Pipeline Breakdown (`F0`–`F13`)

### `F0` — Safety, Lock & Crash-Recovery Gate (`orchestrator.py`)
1. Reads `v7/guardrail_incidents.json`. If **any** unresolved incident exists (e.g., an agent tried writing to `human/` or `config/`), halts immediately with `GUARDRAIL_BLOCKED`.
2. Calls `relock.verify_locks()` against `config/v7_locks.json`. A single-byte edit to any of the 12 locked files halts the run with `LOCK_TAMPER`.
3. Rebuilds `runs/v7_run_NNN/context.json` **exclusively from on-disk ledgers** (no stale in-memory assumptions).
4. Enforces the write allowlist (`runs/<run_id>/`, `v7/`, `experiments/`; forbids `human/`, `config/`, locked exact files). All ledger writes use staged temp files + atomic `os.replace()`.

### `F0b` — Automatic Classifier Re-Audit (`reaudit.py`)
- Computes a SHA-256 fingerprint over `(pain_classifier.py, money_verifier.py, semantic_cluster.py)`.
- If the fingerprint changed since `v7/classifier_fingerprint.json`, it automatically re-classifies **every** prior row in `v7/evidence.jsonl`, bumps `rev`, and **purges stale or newly-flagged false-positive attachments** from non-validated candidates. This guarantees historical rows never contaminate new cycles with old bugs.

### `F1` — Lane-Balanced Beta-Thompson Portfolio Planner (`planner.py`)
- Reads `config/v7_objective.yaml` (`A_indie_b2b`: `40%`, `B_india_consumer_smb`: `40%`, `C_exploration`: `20%`) and `v7/sources.json`.
- **Backlog throttle:** If `unrun_approved_tests > max_unrun_approved_tests (3)`, automatically halves the cycle mining budget (`180m → 90m`) and pauses new investigations so research never outruns real-world human testing.
- Uses deterministic `numpy.random.default_rng(seed)` Beta-Thompson sampling across allowed sources with strict caps: **max `35%` per single source**, **max `25%` per ecosystem**.
- Computes `priority_lane_slot` — the lane furthest behind its target investigation share — and reserves at least 1 investigation slot for it.

### `F2` — Multi-Ecosystem Commercial Spend Mining (`phases.py` + `tools/v7/miners/`)
Rotates across 4 packs in `tools/v7/settings/vein_queries.json`:
1. **Apple App Store US B2B SaaS RSS (`app_store_rss_miner.py`, `country="us"`, `max_rating=2`):** 10 live-verified B2B apps (`QuickBooks`, `Xero`, `FreshBooks`, `Gusto`, `Square`, `Shopify`, `Jira`, `HubSpot`, `Mailchimp`, `Calendly`).
2. **Shopify App Store 1–2★ Reviews (`shopify_reviews_miner.py`):** 14 live-verified HTTP 200 slugs (`klaviyo-email-marketing`, `loox`, `pagefly`, `aftership`, `printful`, `tidio-chat`, `smile-io`, `recharge-subscriptions`, `shipstation`, `bold-subscriptions`, `loop-returns`, `omnisend`, `privy`, `mailchimp`).
3. **WordPress.org 1-Star Reviews RSS (`wp_support_miner.py`, `mode="reviews"`, `?filter=1`):** Pure 1-star paying/blocked buyer reviews (`elementor`, `wpforms-lite`, `wp-mail-smtp`, `updraftplus`, `wordfence`, `all-in-one-wp-migration`, `woocommerce-gateway-stripe`, `woo-razorpay`, `shiprocket`).
4. **Google Play India Reviews (`google_play_in_miner.py`, `hl=en_IN&gl=IN`):** 22 verified apps spanning B2B (`IndiaMART`, `Justdial`, `Zoho Books`, `Shiprocket`, `Razorpay`, `BharatPe`, `OkCredit`, `Khatabook`), OTA (`MakeMyTrip`, `Goibibo`, `Cleartrip`, `Ixigo`, `EaseMyTrip`), Fintech/UPI (`PhonePe`, `Paytm`, `CRED`, `Groww`, `Zerodha`), Society (`MyGate`, `NoBroker`), and Q-Comm (`Zomato`, `Swiggy`).
5. **Apple App Store India RSS (`app_store_rss_miner.py`, `country="in"`, `max_rating=2`):** Matching India B2B/SMB/OTA/Fintech IDs.
6. **RemoteOK B2B Ops Jobs API (`remoteok_jobs_miner.py`):** Captures `pays_person` proof where companies hire full-time payroll, bookkeeping, billing, reconciliation, and compliance ops roles.
7. **Hacker News Algolia API (`hn_miner.py`):** Spend/price-hike/chargeback/India comments (`"per month"`, `"price hike"`, `"switched from"`, `"overpaying"`).
8. **DEV.to Articles API (`devto_miner.py`)** & **Mozilla AMO API (`amo_miner.py`, 1–2★)** for Lane A/C exploration.
9. **Secondary Capped Corroborators:** `github_issues_miner.py`, `stackexchange_miner.py`, `wp_support_miner.py` (`mode="support"`).
- Applies the editable **`Harness²` `c8_plugins/purity_hook.py`** middleware before atomic commit to `v7/evidence.jsonl`.

### `F3` — Hygiene & On-Topic Summary
- Every mined record has already been validated by `evidence.make_evidence_record()` (`quote_in_snapshot == True`, verbatim `money.basis_quote` inside snapshot, `pii_checked == True`, `dedup_key`). `F3` logs run-level `on_topic` yield.

### `F4` — Semantic Clustering & Purity Gate (`semantic_cluster.py`)
- Groups `on_topic` evidence across **16 sharp commercial verticals** (no `*_general` catch-all bucket allowed!):
  - **Lane A (8):** `shopify_billing_tier_shock`, `b2b_accounting_invoicing_ops`, `pos_merchant_payout_holds`, `jira_crm_seat_tax_ops`, `wp_agency_plugin_renewal_trap`, `email_marketing_tier_shock`, `saas_price_hike_exit_ops`, `cloud_api_bill_shock_guard`.
  - **Lane B (6):** `india_b2b_lead_spam_roi`, `india_smb_gst_tally_billing`, `india_d2c_cod_rto_shipping`, `india_high_ticket_ota_dispute`, `india_upi_mandate_bank_leak`, `india_rwa_society_treasurer_ops`.
  - **Lane C (2):** `ai_llm_token_cost_ops`, `browser_ext_workflow_breakage`.
- **Anti-spillover invariants:**
  1. Strict **Lane A vs Lane B isolation** (never mixes global B2B and India consumer/SMB rows).
  2. **`BAN_DEV_TRACKER_VERTICALS`:** Explicitly blocks `github_issues`, `stackexchange_api`, `stackexchange_india`, `wp_support_rss`, and `wp_india_support_rss` from entering consumer/merchant verticals (`india_upi_mandate_bank_leak`, `india_high_ticket_ota_dispute`, `india_rwa_society_treasurer_ops`, `india_b2b_lead_spam_roi`, `pos_merchant_payout_holds`).
  3. **`(dedup_key, url)` deduplication** + **max 3 signals per `group_key`** so one viral app or thread cannot fake broad demand.
  4. **Aligned TF-IDF cosine bar (`>= 0.06`)** across `classify_vertical()`, `matches_candidate()`, and `compute_cluster_purity()`.
  5. **LEAD Promotion Bar:** `independent_signals >= 5`, `distinct_groups >= 2`, `cluster_purity >= 0.70`. Smaller clusters stay in `v7/weak_signals.jsonl`.

### `F5` — Lane-Aware Triage (`triage.py`)
- Evaluates every `LEAD` against `config/v7_objective.yaml` hard limits (`max_team: 3`, `first_version_weeks: 8`, `no_regulated_licence_needed: true`) and lane-specific scorecard weights. Passing `LEAD`s transition to `TRIAGED`.

### `F6` — Deep Commercial Investigator (`investigator.py`)
- Selects up to `max_investigations (3)` candidates per cycle, **guaranteeing 1 slot for `priority_lane_slot`**.
- Runs targeted multi-source commercial mining per vertical (`LANE_A_MAP` / `LANE_B_MAP`), plus a disconfirming query (`"<title> free open source"`).
- Writes verified pricing/competitor claims to `v7/claims.jsonl` (deduped by `(cand_id, source_url)`), writes an investigation memo to `v7/memos/<cand_id>_r<rev>.md`, and transitions the candidate to `IN_REVIEW`.

### `F7a` (Blind) & `F7b` (Unblinded) — Adversarial Red Team (`redteam.py`)
- **Code-enforced blinding:** `verify_f7a_blinding()` raises `BlindingViolationError` if `v7/memos` ever appears in `F7a` inputs.
- Runs live counter-searches on HN & GitHub (`"<title> open source free"`, `"<title> solved fixed"`), **filtering out HN hiring/freelancer ads via `HN_HIRING_NOISE_PAT`**.
- Attacks across **10 fixed vectors**: `vitamin_vs_painkiller`, `incumbent_bundling`, `willingness_to_pay_ceiling`, `distribution_stall`, `fix_once_churn`, `platform_fragility`, `ops_support_drag`, `evidence_quality`, `lane_fit`, `legal`.
- **Automatic evidence-backed `P0` Kill Triggers:**
  - `P0_DILUTED_CLUSTER`: `cluster_purity < 0.60`.
  - `P0_BUG_TRACKER_ONLY`: `0` commercial-spend money quotes after `>= 2` investigation cycles (stops v5 failure!).
  - `P0_HARD_LIMIT_REGULATED`: Requires escrow/SEBI/RBI/insurance licence.
  - `P0_INCUMBENT_FREE_SOLVED`: `>= 2` domain-matched hits confirming free native solution.
- `F7b` then reads the memo solely to list unaddressed conclusion gaps.

### `F8` — Deterministic Strict Auditor (`auditor.py`)
- Re-validates **100%** of a candidate's evidence against `v7/snapshots/<sha256>.txt`:
  - `quote_in_snapshot_rate == 1.0`
  - Zero redirect/search URLs (`google.com/url?`, `vertexaisearch`, `/search?q=`)
  - All linked claims `status == "verified"`
  - `cluster_purity >= 0.75`
  - Re-runs `pain_classifier` + `money_verifier` live to tally `confirmed_money_count` and **`commercial_money_count`** (rows whose `source_id` is in `v7_mandate.COMMERCIAL_MONEY_SOURCES`).

### `F9` — Order-Swapped Pairwise Judge & §6.4 Decision Table (`judge.py`)
- Compares every pair `(A, B)` and order-swapped `(B, A)` deterministically on `(commercial_money_count, confirmed_money_count, cluster_purity, independent_signals, distinct_sources)` to update Elo ratings and verify `order_swap_consistency == 1.0`.
- **§6.4 Hard Decision Table:**
  - **`KILLED`:** Any hard-limit failure, OR `upheld_p0 > 0`, OR unanswered falsifier on `B1`/`B2`.
  - **`RANKED`:** Must pass **ALL** bars simultaneously:
    - `independent_signals >= 15`
    - `distinct_groups >= 5`
    - `distinct_sources >= 3`
    - `confirmed_money >= 3`
    - **`commercial_money >= 2`** (V6/V7 Commercial Spend Gate)
    - **`cluster_purity >= 0.75`**
    - `audit_verdict == "pass"`
    - At least 1 falsifier tested
  - **`PARKED`:** Everything else, with an explicit `revive_if` list of exact missing bars.

### `F10`, `F10b` & `F10c` — Validation Kits, MVP Specs & Phase 7 Playbooks
- **`F10` (`validation_designer.py`):** Generates pre-registered `north_star` test kits (`paid_pilot` for Lane A B2B, `paid_preorder` for Lane B India; cost cap `₹2,500`, `1.5h` human time) in `experiments/v7_validation_kits/`.
- **`F10b` (`mvp_spec_generator.py`):** Generates scoped 2-week, 1-feature MVP specs in `experiments/v7_mvp_specs/<cand_id>_mvp_spec.md` **ONLY for `RANKED` candidates**, stamped **`BUILD_GATE: LOCKED_PENDING_VALIDATION`**.
- **`F10c` (`phase7_validator.py`):** Generates **12-Criterion Weighted Opportunity Scorecards** and full **20-Point Phase 7 Validation Playbooks** (`*_phase7_playbook.md`) plus **`final-reports/v7_phase7_validation_master_report.md`** containing bottom-up TAM/SAM/SOM, 3-incumbent competitor tables, `"WHY THIS IDEA MIGHT FAIL"`, copy-paste outreach scripts, landing-page headlines, and Day 1–14 zero-code execution checklists.

### `F11` — Evaluation & Independent Zero-PII Gate
- Runs `evaluate.py` (`EVAL_VERSION = "4.0"`) appending rolling metrics (`real_pain_rate`, `money_signal_rate`, `commercial_money_rate`, `fine_fp_caught`, `cluster_purity_median`) to `audits/v7_metrics.tsv`.
- Runs `pii_scan.py` (written with zero shared code from `scrubber.py`) across `v7/`. Any finding `> 0` immediately raises `PII_LEAK_DETECTED` and halts the cycle.

### `F12` — Postmortem & Google `Harness²` Self-Improvement (`harness2_engine.py`)
- Writes `runs/v7_run_NNN/next_run_brief.md` via `postmortem.py`.
- Executes **Google `Harness²` (`google-research/harness2`, sequential mode, `k=2`)** — see **Section 8**.

### `F13` — Reports & Persistent Dossier Merge (`report.py` + `inventory.py`)
- Writes `final-reports/v7_cycle_NNN_report.md` with the prominent `ANTI_FAILURE_HIGHLIGHT` banner.
- Calls `inventory.update_inventory()` which merges live `v7/` ledgers + **`v7/dossiers/<cand_id>.json`** + `experiments/v7_mvp_specs/` into `final-reports/v7_product_inventory.{md,csv}` **without ever overwriting rich `pro`-authored dossier synthesis**.

---

## 6. Anti-Noise Classifiers, Privacy & Compliance

### A. Zero-PII & In-Memory HTML Architecture
- **`fetch.py`:** Enforces `robots.txt`, minimum `2.0s` per-domain delay, blocks HTTP 401/403/429/CAPTCHA responses (never bypasses Cloudflare or logins), and scrubs before saving to `v7/fetch_cache/`.
- **HTML Scrubbing Fix (`fetch_html_in_memory()`):** In early V6 tests, scrubbing raw Shopify/Google Play HTML wiped real reviews because CSS/JS numeric strings matched `phone_dash`. `fetch_html_in_memory()` parses clean review text **in memory**, discards all HTML/JS/CSS, scrubs each extracted review via `evidence.make_evidence_record()`, and writes only plain-text `v7/snapshots/<sha256>.txt`.
- **Two Independent Defenses:** `scrubber.py` (block-dropping & JSON-aware) and `pii_scan.py` (independent regex auditor that exits `2` without printing raw PII values).

### B. `pain_classifier.py` (V7 Locked)
Rejects before pain matching:
1. Short stubs (`< 20` chars) & GitHub `/pull/` or `/releases/tag/` URLs.
2. **`JS_NOISE_PAT`:** `recordisabovefold`, `<src:`, `img element`, `webkit`.
3. **`CHANGELOG_NOISE_PAT` (V7):** `<br>`, `</div>`, `curated collections`, `bug fixes`, `what's new`, `performance improvements`, `minor fixes`, `ui enhancements`, `^\s*\*\s+[A-Z]`.
4. **`PROMO_PAT`:** `"Show HN: I built"`, `"top 10 tools"`, `"free trial now"`, etc.
5. **`MACRO_NEWS_PAT`:** `"acquired for"`, `"valuation"`, `"Series A-D"`, `"IPO filing"`.
6. **`PRAISE_PAT`:** 4–5★ praise (`"great plugin"`, `"love this"`, `"works seamlessly"`) unless paired with severe loss/breakage.

### C. `money_verifier.py` (V7 Locked)
- Masks benign phrases before matching: `"works fine"` / `"is fine"` (`BENIGN_FINE_PAT`) and `"WooCommerce Subscriptions"` / `"plugin/API/webhook subscription"` (`BENIGN_SUBSCRIPTION_PAT`).
- Rejects macro valuations (`$1.8B`, `$50M`) when no personal bill/refund phrase is present.
- **V7 Context-Bound `"for one month"`:** Matches ONLY when preceded by `(?:charged|billed|paid|cost|fee|subscription).{0,35}` — eliminating V6's `"account blocked for one month"` FP while preserving Loox's `"charged me €362.31 for just one month"`.
- **V7 `MICRO_INR_FEE_PAT`:** Rejects trivial `₹1–₹19` recharge/platform/service fees (e.g., `"₹3 service charge"` on a `₹299` mobile recharge) when no subscription, refund, debit, or overcharge is present.
- Supports `USD ($)`, `EUR (€)`, `GBP (£)`, and `INR (₹ / Rs. / INR)`, plus RemoteOK `pays_person` hiring patterns (`hiring ... payroll/bookkeep/billing/reconcil/revops/compliance`).
- Requires **`basis_quote` to exist verbatim inside `v7/snapshots/<sha256>.txt`**.

### D. Blocked vs. Allowed Sources
- **Allowed (Compliant Public APIs, RSS & HTML, `robots=True`, HTTP 200):** `shopify_app_reviews`, `app_store_us_b2b_rss`, `app_store_in_rss`, `google_play_in`, `wp_1star_reviews`, `remoteok_jobs`, `hn_algolia`, `hn_india_comments`, `devto_api`, `mozilla_amo`, `github_issues`, `stackexchange_api`, `stackexchange_india`, `wp_support_rss`, `wp_india_support_rss`.
- **Explicitly Disallowed (`allowed: false`):** `atlassian_marketplace_api` (`robots.txt` disallows `/rest/2/`), `reddit_b2b` / `reddit_india` (HTTP 403 / login), `trustpilot`, `g2`, `capterra`, `upwork`, `alternativeto`, `lobsters`, `consumer_helpline_in`.

---

## 7. Self-Improvement Layer: Google `Harness²` (Sequential `k=2`)

Integrated directly from `https://github.com/google-research/harness2` (Apache-2.0, vendored in `vendor-refs/harness2/`).

### Editable 8-Component Harness (`v7/harness/`)
`Harness²` **cannot** touch locked evaluators, judges, classifiers, or `config/v7_locks.json`. It improves only the editable research harness:
1. `c1_system_prompt.md` — Editable framing & Anti-v1..v6 Mandate.
2. `c2_guardrails.md` — Editable noise & anti-bug-tracker guardrails.
3. `c3_memory.md` — Working memory of high-WTP commercial sources.
4. `c4_skills.md` — Lane A & Lane B research playbooks.
5. `c5_tool_guidance.md` — Miner query syntax rules.
6. `c6_scripts/query_rewriter.py` — Executable script emitting `hn_comments_extra`, `shopify_apps_extra`, `gplay_india_extra` overrides into `vein_queries.json`.
7. `c7_subagents.md` — Investigator & Red-Team delegation templates.
8. `c8_plugins/purity_hook.py` — Executable `F2` middleware (`filter_mined_rows(rows)`) that must retain `>= 85%` of `on_topic` rows (over-dropping is immediately rejected with `score = -50.0`).

### Sequential `k=2` Loop & Identity Check
In each round `r = 1..k (2)`, `harness2_engine.py` executes:
- **`INV_r` (Invariant edit):** Noise/guardrail/purity-hook refinement.
- **`DOM_r` (Domain edit):** High-WTP commercial query-vein expansion (`c6_scripts/query_rewriter.py`).
- **`COMPOSED_r`:** Merges `INV_r` + `DOM_r`.
- Enforces `h2_led.assert_identity()` from `vendor-refs/harness2`: exact budget **`R = 4k = 8` rollouts**, **`P = 3k = 6` sessions**.
- Supports external **`pro` Agentic LLM Proposals** (`runs/v7_run_NNN/h2_llm_proposal.json`) as demonstrated in `v7_run_403`.
- **Non-Saturating Commercial-Spend Objective:**
  $$\text{score} = 0.40 \cdot \text{comm\_money\_rate} + 0.25 \cdot \text{on\_topic\_rate} + 0.20 \cdot \text{cluster\_readiness} + 0.15 \cdot \text{lane\_balance} + \min(0.08,\; 0.01 \cdot \text{extra\_queries})$$
- **Strict Non-Regression Selection:** Pool is shuffled anonymously; `BASE` is retained whenever no variant beats it (e.g., `v7_run_404` honestly kept `BASE` at `0.5894`, `delta = 0.0`). Adopted harnesses are archived with cue/lesson/evidence into `v7/harness_library/sequential/product_discovery/`.

---

## 8. Tamper-Proof Governance: The 12 V7 Hash-Locked Files

Stored in `config/v7_locks.json` (verified at `F0` and after every `Harness²` step):

| Locked File | Why It Is Locked |
|---|---|
| `config/v7_objective.yaml` | Prevents silent lowering of lane shares, hard limits, or quality bars |
| `tools/v7/orchestrator.py` | Protects state machine & write allowlist |
| `tools/v7/relock.py` | Prevents self-relocking without human `lock_change` approval |
| `tools/v7/evaluate.py` | Prevents reward hacking of `EVAL_VERSION 4.0` metrics |
| `tools/v7/planner.py` | Prevents disabling Beta-Thompson caps or backlog throttle |
| `tools/v7/scrubber.py` | Protects zero-PII redaction guarantees |
| `tools/v7/pii_scan.py` | Protects independent PII gate |
| `tools/v7/pain_classifier.py` | Prevents weakening praise/PR/changelog filters |
| `tools/v7/money_verifier.py` | Prevents re-introducing `"works fine"` / `"for one month"` / `₹3` FPs |
| `tools/v7/judge.py` | Protects §6.4 decision table & Commercial Spend Gate |
| `tools/v7/reaudit.py` | Protects `F0b` automatic stale-signal purging |
| `v7/gold/label_guide_v7.md` | Protects ground-truth labeling rubric |

---

## 9. Live Verified V7 Results & Phase 7 Shortlist

After `v7_run_401`–`v7_run_404` + `pro` Dossier Audit:
- **Verified Evidence Pool:** `1,160` rows | `82` confirmed buyer money quotes | **`80` commercial money quotes** | `Median Purity = 1.0`
- **V6 Leak Regression Audit:** `HTML_LEAKS = 0` | `BLK_FPS = 0` | `FEE_FPS = 0` | `PII = 0`
- **Customization & Lock Gates:** `ALL_CUSTOMIZATIONS_VALID (41 files checked)` | `v4/v5/v6/v7` all **`LOCKS_OK`**

| State | Candidate ID | Opportunity | Lane | Score / 100 | Elo | Evidence / Commercial Money | Key Artifact |
|---|---|---|---|---:|---:|---|---|
| **`RANKED`** | `V7-CAND-401-03` | Shopify Billing Tier Shock | `A_indie_b2b` | **77.0** | `1499.59` | `31` sig / `15` grp / `4` src / `4` comm | [MVP Spec](file:///c:/Users/vk7mm/Grind/startup-research/experiments/v7_mvp_specs/V7-CAND-401-03_mvp_spec.md) · [Playbook](file:///c:/Users/vk7mm/Grind/startup-research/experiments/v7_validation_kits/V7-TEST-404-02_phase7_playbook.md) |
| **`RANKED`** | `V7-CAND-402-08` | India D2C COD RTO Shipping | `B_india_consumer_smb` | **68.5** | `1522.83` | `18` sig / `7` grp / `3` src / `3` comm | [MVP Spec](file:///c:/Users/vk7mm/Grind/startup-research/experiments/v7_mvp_specs/V7-CAND-402-08_mvp_spec.md) · [Playbook](file:///c:/Users/vk7mm/Grind/startup-research/experiments/v7_validation_kits/V7-TEST-404-01_phase7_playbook.md) |
| `PARKED` | `V7-CAND-402-02` | Email Marketing Tier Shock | `A_indie_b2b` | **71.4** | — | Overlap w/ `401-03` (`12` sig, `2` comm) | [Dossier](file:///c:/Users/vk7mm/Grind/startup-research/v7/dossiers/V7-CAND-402-02.json) |
| `PARKED` | `V7-CAND-404-12` | India SMB GST Tally Billing | `B_india_consumer_smb` | **66.1** | — | `14` sig / `6` grp / `3` src / `2` comm | [Dossier](file:///c:/Users/vk7mm/Grind/startup-research/v7/dossiers/V7-CAND-404-12.json) |
| `PARKED` | `V7-CAND-404-08` | India B2B Lead Spam ROI | `B_india_consumer_smb` | **63.2** | — | `10` sig / `5` grp / `2` src / `2` comm | [Dossier](file:///c:/Users/vk7mm/Grind/startup-research/v7/dossiers/V7-CAND-404-08.json) |
| `PARKED` | `V7-CAND-403-13` | India UPI Mandate Bank Leak | `B_india_consumer_smb` | **59.3** | — | `17` sig / `9` grp / `2` src / `2` comm | [Dossier](file:///c:/Users/vk7mm/Grind/startup-research/v7/dossiers/V7-CAND-403-13.json) |
| `PARKED` | `V7-CAND-401-05` | India High Ticket OTA Dispute | `B_india_consumer_smb` | **58.8** | `1545.53` | `23` sig / `8` grp / `2` src / `8` comm | [Dossier](file:///c:/Users/vk7mm/Grind/startup-research/v7/dossiers/V7-CAND-401-05.json) |
| `KILLED` | `V7-CAND-401-04` | WP Agency Plugin Renewal Trap | `A_indie_b2b` | **48.7** | — | `P0_BUG_TRACKER_ONLY` (single `wp_1star`) | [Dossier](file:///c:/Users/vk7mm/Grind/startup-research/v7/dossiers/V7-CAND-401-04.json) |

**Master Reports:**
- [v7_phase7_validation_master_report.md](file:///c:/Users/vk7mm/Grind/startup-research/final-reports/v7_phase7_validation_master_report.md)
- [v7_product_inventory.md](file:///c:/Users/vk7mm/Grind/startup-research/final-reports/v7_product_inventory.md) & [v7_product_inventory.csv](file:///c:/Users/vk7mm/Grind/startup-research/final-reports/v7_product_inventory.csv)
- [v7_migration_log.md](file:///c:/Users/vk7mm/Grind/startup-research/audits/v7_migration_log.md)

---

## 10. Known Audit Caveats (Backlog for Future v8)

From the independent `pro` dossier audit of V7, the next engineering iteration should tighten:
1. **Vendor-reply filtering in `google_play_in_miner.py`:** 3 vendor replies slipped into `V7-CAND-404-12` (`GPIN4-006`, `GP1-007`, `GP3-005`).
2. **Post-r1 drift auditing:** `V7-CAND-401-03` grew from 18 → 31 rows after its `r1` audit; re-run `F8` whenever `len(evidence_ids)` increases.
3. **Regex edge cases in `money_verifier.py`:** Catch `"USD 2,300"` (currently missed) and block `"pay for WooCommerce] Subscription"` / `"GH-003 'subscription plan'"` plugin-name artifacts.
4. **Tighter vertical scoping:** Split `V7-CAND-402-08` (Shiprocket courier weight disputes vs BharatPe soundbox vs Razorpay holds) so each candidate tracks one coherent buyer workflow.
5. **Human-loop execution:** Real-world validation (`human/validation_results.yaml`) currently has `0` outcomes — executing `V7-TEST-404-02` (`paid_pilot`) and `V7-TEST-404-01` (`paid_preorder`) is now the highest-leverage next step before writing any MVP code.

---

## 11. Operational Commands Reference

```powershell
# Run a full V7 cycle (F0..F13)
python c:\Users\vk7mm\Grind\startup-research\tools\v7\orchestrator.py --base c:\Users\vk7mm\Grind\startup-research --run-id v7_run_405 --seed 405

# Resume a crashed cycle
python c:\Users\vk7mm\Grind\startup-research\tools\v7\orchestrator.py --base c:\Users\vk7mm\Grind\startup-research --run-id v7_run_405 --resume

# Run weekly slow loop
python c:\Users\vk7mm\Grind\startup-research\tools\v7\weekly.py --base c:\Users\vk7mm\Grind\startup-research --week 2026-W52

# Verify all 4 isolated version hash-locks (v4, v5, v6, v7)
python c:\Users\vk7mm\Grind\startup-research\tools\v4\relock.py --base c:\Users\vk7mm\Grind\startup-research --verify
python c:\Users\vk7mm\Grind\startup-research\tools\v5\relock.py --base c:\Users\vk7mm\Grind\startup-research --verify
python c:\Users\vk7mm\Grind\startup-research\tools\v6\relock.py --base c:\Users\vk7mm\Grind\startup-research --verify
python c:\Users\vk7mm\Grind\startup-research\tools\v7\relock.py --base c:\Users\vk7mm\Grind\startup-research --verify

# Validate all plugin/skill/agent YAML frontmatter
python c:\Users\vk7mm\Grind\startup-research\tools\v7\validate_customizations.py

# Run independent zero-PII scan on V7 outputs
python c:\Users\vk7mm\Grind\startup-research\tools\v7\pii_scan.py c:\Users\vk7mm\Grind\startup-research\v7
```
