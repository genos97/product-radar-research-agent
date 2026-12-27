# Product Radar v8 — Step 0 Forensic Verification Report

> [!IMPORTANT]
> **STATUS:** `COMPLETE — AWAITING OWNER REVIEW BEFORE STEP 1`
> **CRITICAL CONTRADICTIONS & BINDING CONSTRAINTS FOUND IN STEP 0:**
> 1. **Missing Workspace Files (`not found`):** `v8_research/` (`A..E` notes), `BIG_IDEAS.md`, `IDEAS_FROM_EVIDENCE.md`, `RUNS_1_6_REVIEW.md`, and `NEW_PROBLEMS_REVIEW.md` do **not** exist on disk in `c:\Users\vk7mm\Grind\`.
> 2. **65.0% of V7's Commercial Money Quotes Are Stranded:** `52` of `80` commercial money quotes (`418` of `595` `on_topic` rows, `70.3%`) sit unused in the unmatched pool because `F4` can only assign to the 16 hard-coded verticals.
> 3. **Bet 1 (OTA/DGCA Claims) Binding Legal & Regulatory Constraints:** DGCA CAR Section 3 Series M Part IV awards **zero cash compensation for flight delays** (only cancellations `<24h` & denied boarding); Indian domestic claims go passenger-direct via **AirSewa**, not third-party agencies; **Bar Council of India Rules (Rule 20/21)** strictly ban contingency fees for advocates.
> 4. **Cross-Family Jury Constraint (`0e`):** `invoke_subagent` only supports Gemini model tiers — no native Claude/OpenAI model family is invokable without an external API key or human-owner bridge.
> 5. **`A24` & `A26` Partially Contradicted:** `"Score / 100"` *is* defined in `phase7_validator.py` (just runs post-ranking at `F10c`); `planner.py`'s backlog throttle currently sees `unrun_count = 1 <= 3` (not 2) and has an ID-mismatch bug (`target` test ID vs `candidate_id`).

---

## 0a. Code-Level Verification (`file:line` Citations)

| ID | Claim in `PRODUCT_RADAR_V8_DIAGNOSIS_AND_PLAN.md` | Verdict | Exact Code Evidence (`startup-research/`) |
|---|---|---|---|
| **A1** | 16-vertical assignment fixes outputs in advance | **`confirmed`** | `tools/v7/semantic_cluster.py:32–108` (`VERTICALS` defines 16 fixed tuples); `semantic_cluster.py:128–146` (`classify_vertical()` returns only slugs from `VERTICALS`; unmatched rows go to `unmatched_no_general_allowed`). |
| **A2** | Nothing reads `weak_signals.jsonl` | **`confirmed`** | `tools/v7/semantic_cluster.py:319` writes `weak_signals.jsonl`; only `tools/v7/orchestrator.py:142` reads it to count lines in `rebuild_context_from_disk()`. |
| **A3** | Shared TF-IDF function for assignment and purity | **`confirmed`** | `tools/v7/semantic_cluster.py:128–186`: `classify_vertical()`, `matches_candidate()`, and `compute_cluster_purity()` all use `tfidf_cosine(ctx_text, proto) >= 0.06` against the same `VERTICALS` prototype strings. |
| **A11** | Judge's comparator compares counts, not market quality | **`confirmed`** | `tools/v7/judge.py:14–27` (`score_pair_deterministic` compares `(commercial_money_count, confirmed_money_count, cluster_purity, independent_signals, distinct_sources, cand_id)`), `77–98` (`run_judge`). |
| **A24** | `"Score / 100"` is undefined and disagrees with Elo/State | **`partially contradicted`** | **Defined in code:** `tools/v7/phase7_validator.py:13–57` (`WEIGHTS_12`, `compute_weighted_score` using `pro` dossier `scorecard_12` or count heuristics). **Confirmed** that it runs at `F10c` *after* `F9` ranking and disagrees with Elo/State. |
| **H2** | `Harness²` selection replaced upstream `ANSWER_FREE_SELECT` with weighted proxy score + `keep BASE` | **`confirmed`** | Upstream `vendor-refs/harness2/harness2/core/prompts.py:47–55` defines `ANSWER_FREE_SELECT` (*"There is no rubric, grading criteria, answer key, reference solution or score anywhere in your context"*). `tools/v7/harness2_engine.py:203, 316–326` replaces it with a fixed scalar proxy formula + `max(valid_pool)` + `keep BASE` tie-break. |
| **A26** | Backlog throttle condition (`2` unrun tests vs `> 3` bar) | **`partially contradicted`** | `tools/v7/planner.py:20–34` sets `backlog_throttled = unrun_count > max_unrun` (`max_unrun = 3`). `human/approvals.yaml` has **1** `experiment_budget` (`TEST-102-01`), not 2 (`APR-002` is `lock_change`), AND `planner.py:23–24` compares `a.get("target")` (test ID) against `r.get("candidate_id")` (candidate ID) — an ID-mismatch bug. |
| **Docs** | `v8_research/`, `BIG_IDEAS.md`, `IDEAS_FROM_EVIDENCE.md`, `RUNS_1_6_REVIEW.md`, `NEW_PROBLEMS_REVIEW.md` | **`not found`** | Searched `c:\Users\vk7mm\Grind` (depth 3); none of these files/folders exist on disk in this workspace. |

---

## 0b. V7 Unmatched Pool Export & Top 20 Themes

- **Exact Pool Counts (`v7/evidence.jsonl` vs `v7/candidates.jsonl`):**
  - Total verified rows: **`1,160`** | Total `on_topic`: **`595`** | Total commercial money quotes: **`80`**
  - Attached to 8 candidates: **`177`** IDs (`28` commercial money quotes)
  - **Stranded in unmatched pool (`scratch/v7_unmatched_pool.jsonl`):** **`418` `on_topic` rows (`70.3%`)** and **`52` commercial money quotes (`65.0%`)**!
  - Unmatched commercial money by source: `google_play_in: 16`, `shopify_app_reviews: 12`, `remoteok_jobs: 7`, `app_store_us_b2b_rss: 6`, `app_store_in_rss: 4`, `devto_api: 4`, `hn_algolia: 3`.

- **Top 20 Recurring Problem Themes in Unmatched Pool (Extracted by `flash` subagent):**
  1. **Indian Travel OTA Cancellations, Stuck Refunds & AI-Bot Loops** — 51 rows, 7 mq (`google_play_in`: 33, `app_store_in_rss`: 18)
  2. **SaaS & E-Com App Billing Traps, Tier Jumps & Post-Uninstall Charges** — 47 rows, 10 mq (`shopify_app_reviews`: 35, `wp_1star_reviews`: 6, `app_store_us_b2b_rss`: 5, `hn_algolia`: 1)
  3. **US B2B Mobile Companion Apps Buggy & Feature-Stripped** — 40 rows, 0 mq (`app_store_us_b2b_rss`: 40)
  4. **Indian Fintech & Society App Crashes & Notification Failures** — 30 rows, 0 mq (`google_play_in`: 23, `app_store_in_rss`: 6, `app_store_us_b2b_rss`: 1)
  5. **Payment Gateway & UPI Fee Surprises, Missing Settlements & Misrouted Refunds** — 28 rows, 5 mq (`google_play_in`: 19, `app_store_in_rss`: 5, `app_store_us_b2b_rss`: 4)
  6. **Unexplained Account Freezes, KYC Loops & Payout/Fund Holds** — 28 rows, 1 mq (`google_play_in`: 18, `app_store_in_rss`: 8, `shopify_app_reviews`: 2)
  7. **Shopify App Storefront Breakage, Failed Migrations & Sync Bugs** — 26 rows, 4 mq (`shopify_app_reviews`: 26)
  8. **Indian SMB Ledger, Accounting & Broker Portfolio UX/Reporting Gaps** — 21 rows, 0 mq (`google_play_in`: 15, `app_store_in_rss`: 6)
  9. **India B2B Lead-Gen Platforms: Fake Leads & Unstoppable ECS Auto-Debits** — 19 rows, 3 mq (`google_play_in`: 13, `app_store_in_rss`: 6)
  10. **Broken Auth, Missing OAuth/2FA & Forced Session Logouts** — 19 rows, 2 mq (`app_store_us_b2b_rss`: 11, `app_store_in_rss`: 5, `shopify_app_reviews`: 2, `google_play_in`: 1)
  11. **Unsolicited Spam Calls, Ad Bloat & Forced Permission Dark Patterns** — 17 rows, 1 mq (`google_play_in`: 13, `app_store_in_rss`: 4)
  12. **WordPress Plugin Updates Breaking Sites & Paywalling Free Features** — 17 rows, 0 mq (`wp_1star_reviews`: 17)
  13. **Indian Travel OTA Ghost Bookings, Double Deductions & Promo Failures** — 16 rows, 3 mq (`google_play_in`: 16)
  14. **Indian Home-Services & Marketplace Fulfillment/Refund Disputes** — 13 rows, 0 mq (`google_play_in`: 9, `app_store_in_rss`: 4)
  15. **Manual Back-Office Payroll, Revenue Ops & PDF Invoice Workflows** — 10 rows, 10 mq (**100%**, `remoteok_jobs`: 7, `devto_api`: 3)
  16. **D2C Logistics Courier Non-Pickup, Fake Delivery Attempts & RTO Loops** — 9 rows, 2 mq (`google_play_in`: 6, `app_store_in_rss`: 2, `wp_india_support_rss`: 1)
  17. **DevOps, Multi-Agent & LLM Reliability / Inference Unit-Economics** — 9 rows, 1 mq (`devto_api`: 5, `hn_algolia`: 2, `mozilla_amo`: 2)
  18. **Security Breaches, Unauthorized Charges & Silent Account Mutations** — 7 rows, 1 mq (`shopify_app_reviews`: 3, `wp_1star_reviews`: 2, `google_play_in`: 2)
  19. **Indian Payment App UI Regressions & Support Escalation Dead-Ends** — 5 rows, 0 mq (`app_store_in_rss`: 4, `google_play_in`: 1)
  20. **Payment Chargebacks, Friendly Fraud & Dispute-Reserve Holds** — 2 rows, 2 mq (**100%**, `devto_api`: 1, `hn_algolia`: 1)

---

## 0c. Live Web Verification of 4 Best Bets + V7's 2 `RANKED` Items

1. **Bet 1 — OTA/DGCA Compensation Claims as Paisa Wapas Wedge (`confirmed` with 3 binding constraints):**
   - **DGCA CAR Section 3 Series M Part IV:** **No direct cash compensation for flight delays** (meals >=2h, refund/alternate >=6h, hotel for overnight). Cash compensation applies ONLY to **denied boarding** (200% fare up to ₹10k within 24h; 400% up to ₹20k >24h) and **<24h cancellations** (up to ₹5k–₹10k by block time), with *force majeure* exemptions.
   - **Third-Party Claim Agencies vs Airlines:** Global agencies (AirHelp) pursue EU261/UK261 claims on EU/UK departures, NOT domestic Indian DGCA flights; domestic redress routes passenger-direct via **AirSewa (`airsewa.gov.in`)** and Airline Nodal Officers + Consumer Forums.
   - **Bar Council of India (BCI) Contingency Ban:** Advocates Act 1961 & BCI Rules (Part VI, Ch II, Sec II, Rules 20–21) **strictly prohibit advocates from contingency ("no win, no fee") fees** (void under Section 23, Indian Contract Act). *Implication:* Only fixed-fee self-serve documentation/evidence-packet tools for overdue refunds (`7` days CC / `14–21` working days OTA), cancellations, and denied boarding are compliant.
2. **Bet 2 — `PF Doctor` (`confirmed`):**
   - Real pain: **21%–27%** of all EPF claims rejected (**30%–34%** on final settlements) due to Aadhaar/PAN/UAN mismatches, missing Date of Exit, and KYC errors.
   - Real paid competitors: **FinRight** and **Kustodian.life** charge ~₹499 initial forensic audit + effort-based fixed/split fees.
3. **Bet 3 — `ClaimScore` Appeal Packs (`confirmed`):**
   - Real paid competitors: **Insurance Samadhan** (post-rejection disputes, success fee), **ClaimBuddy** (hospitalization claim assistance), **BimaPlan** (embedded API, different segment).
   - **Free alternative constraint:** **Bima Bharosa (IRDAI)** + **Insurance Ombudsman (up to ₹50L)** are **100% free** for policyholders.
4. **Bet 4 + V7's #2 (`V7-CAND-402-08`) — Seller Courier-Accountability / India D2C COD RTO (`confirmed` crowding):**
   - **GoKwik** (checkout + RTO risk scoring), **Shiprocket** (aggregator + `fastrr` + Weight Freeze), **ClickPost** (enterprise), and **NimbusPost** already cover checkout, NDR, and shipping aggregation; D2C brands already record **packing videos** for weight disputes. An independent cross-aggregator weight-dispute & courier-SLA proof layer is narrower than general COD/RTO.
5. **V7's #1 (`V7-CAND-401-03`) — Shopify Billing Tier Shock (`confirmed` crowding/native overlap):**
   - **Shopify** has a native unified Billing dashboard; **Klaviyo** auto-upgrades tiers and Shopify apps like **ListSweep** already do inactive-profile suppression; **Zylo**, **Spendflo**, and **Substly** cover internal SaaS spend management.

---

## 0d. V1–V8 Source Verification Protocol (New M1, M3, M4 Sources)

| Mode | Source ID | V1 `robots.txt` | V5 HTTP | V3 Key | V2 Docs / Licence | Result |
|---|---|---|---|---|---|---|
| **M1** | `us_federal_register` | `True` | `200` | No | `federalregister.gov/developers/documentation/api/v1` (US Gov Public Domain) | **PASS** |
| **M1** | `india_rbi_rss` | `True` | `200` | No | `rbi.org.in/` (RBI Public RSS, 100KB) | **PASS** |
| **M1** | `sebi_rss` | `True` | `200` | No | `sebi.gov.in/` (SEBI Public RSS, 17KB) | **PASS** |
| M1 | `uk_legislation_feed` | `True` | `202` | No | `legislation.gov.uk/developer` | FAIL (async 202) |
| M1 | `india_pib_rss` | `True` | `403` | No | `pib.gov.in/` | FAIL (403) |
| **M3** | `greenhouse_stripe` | `True` | `200` | No | `developers.greenhouse.io/job-board.html` (450KB) | **PASS** |
| **M3** | `ashby_linear` | `True` | `200` | No | `developers.ashbyhq.com/docs/public-job-posting-api` (432KB) | **PASS** |
| M3 | `lever_plaid` / `atlassian` | `True` | `404` | No | `github.com/lever/postings-api` | FAIL (404) |
| **M4** | `github_repos` | `True` | `200` | No | `docs.github.com/en/rest/search/search` (10 rpm unauth) | **PASS** |
| **M4** | `npm_registry_search` | `True` | `200` | No | `github.com/npm/registry/blob/main/docs/REGISTRY-API.md` | **PASS** |
| **M4** | `stackexchange_questions` | `True` | `200` | No | `api.stackexchange.com/docs` (CC BY-SA) | **PASS** |
| M4 | `wp_plugin_dir` | **`False`** | skipped | No | `codex.wordpress.org/WordPress.org_API` | FAIL (`robots.txt`) |
| M4 | `n8n_templates` | **`False`** | skipped | No | `n8n.io/workflows/` | FAIL (`robots.txt`) |

*(All passing sources have `>= 2` verified entries per mode: M1=3, M3=2 + `remoteok_jobs`, M4=3; all store zero raw PII and require `>= 1.5s` domain delay.)*

---

## 0e. Antigravity Platform Capabilities

- **Model families in `invoke_subagent`:** Gemini model tiers only (`pro`, `flash`, `flash_lite`, Neon/Carbon/Helium/Hydrogen/Orchestrator). **No non-Gemini model family (Claude/OpenAI)** is directly invokable via `invoke_subagent` — a true cross-family jury in v8 Step 6 will require either an external API call or human-owner review.
- **Web search & browsing:** `search_web` tool + `obscura` MCP (headless Rust+V8) + `browser` subagent + `noca-desktop` MCP.
- **Execution & parallelism:** `run_command` (10s sync wait + async background tasks), `run_workflow` Python orchestration (`parallel`, `pipeline`, `agent`), parallel tool calls & parallel `invoke_subagent` fan-out.
