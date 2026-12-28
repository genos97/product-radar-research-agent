# Full Context for Claude: Product Radar (V7 to V8) & Celera Timeline Maker

> **Purpose:** Self-contained technical & product briefing for Claude inside [`genos97/product-radar-research-agent`](https://github.com/genos97/product-radar-research-agent). It documents: (1) what the user asked for in the pivot prompt (`Prompt 42` & `Prompt 43`), (2) everything built in the **Timeline Maker & Celera Studio** ([`timeline-maker/`](https://github.com/genos97/product-radar-research-agent/tree/main/timeline-maker)), (3) everything changed from **V7 to V8** ([`tools/v8/`](https://github.com/genos97/product-radar-research-agent/tree/main/tools/v8), [`v8/`](https://github.com/genos97/product-radar-research-agent/tree/main/v8)), (4) live V8 benchmark results (`v8_run_501` to `v8_run_503`), and (5) the **honest bugs & free-default reality gaps** where we want Claude's strategic and architectural critique.

---

## 1. What the User Asked For (Previous Prompts & Strategic Pivot)

### Prompt 42 (Strategic Reset)
The user pointed out two things after reviewing their own real-world product launch vs. prior V1 to V7 research outputs:
1. **What actually worked when the user used human judgment:** The user spotted a live short-form trend (exporting Google Maps `Timeline.json` into an animated 9:16 year-in-review reel), built **Celera Timeline Studio** (`account.celera.cc/timeline`), used a free-hook + paid-unlock model (`1` free video with `"Created by Celera Studio"` end-card -> paid Pro / INR 50), posted a silent captioned reel, and got **1,000 YouTube Shorts views** on their first validation test.
2. **What the user wanted the research agent to become (instead of V1 to V7 B2B ticket scraping):**
   - Inspect the user's 3–4 Celera / Timeline conversations and repo to understand the mechanics that actually get human attention and willingness to pay.
   - Find open-source agents / tools that discover **30-day to 100-day trending waves** where regular people face high manual DIY friction and will use/pay for a focused free-hook tool.
   - **Strict Anti-Anchoring Rule:** Never circle back around `"google maps timeline"`, `"timeline.json"`, `"map reel"`, or `"location history map"`. Abstract the pattern across *all* industries instead of cloning the example.
   - **Brutally Honest Critique:** Filter out useless toys — test whether people actually post/use the output, whether CapCut/Canva/free tools already solve it in 1 tap, and whether users will genuinely pay.

### Prompt 43 (Build & Test V8)
> *"According to the things, just make our agent stronger and test it on V8 and find out if you make any progress on V8."*

---

## 2. What Was Built in the Timeline Maker (`timeline-maker/` in This Repo)

All source code from the 3 Timeline Maker workstreams is in [`timeline-maker/`](https://github.com/genos97/product-radar-research-agent/tree/main/timeline-maker) (with secrets `.env`, caches, `node_modules`, and `>15 MB` video renders excluded):

### A. [`timeline-maker/timeline-reel-2026/`](https://github.com/genos97/product-radar-research-agent/tree/main/timeline-maker/timeline-reel-2026) (Local 32s Reference Reel Pipeline)
- **Files:** [`SPEC.md`](https://github.com/genos97/product-radar-research-agent/blob/main/timeline-maker/timeline-reel-2026/SPEC.md), [`STORYLINES.md`](https://github.com/genos97/product-radar-research-agent/blob/main/timeline-maker/timeline-reel-2026/STORYLINES.md), [`REVIEW.md`](https://github.com/genos97/product-radar-research-agent/blob/main/timeline-maker/timeline-reel-2026/REVIEW.md), [`scripts/prepare-timeline.py`](https://github.com/genos97/product-radar-research-agent/blob/main/timeline-maker/timeline-reel-2026/scripts/prepare-timeline.py), [`scripts/bake-timeline-map.py`](https://github.com/genos97/product-radar-research-agent/blob/main/timeline-maker/timeline-reel-2026/scripts/bake-timeline-map.py), [`scripts/bake-timeline-map.mjs`](https://github.com/genos97/product-radar-research-agent/blob/main/timeline-maker/timeline-reel-2026/scripts/bake-timeline-map.mjs), [`compositions/`](https://github.com/genos97/product-radar-research-agent/tree/main/timeline-maker/timeline-reel-2026/compositions), [`hyperframes.json`](https://github.com/genos97/product-radar-research-agent/blob/main/timeline-maker/timeline-reel-2026/hyperframes.json), [`assets/audio/sfx/`](https://github.com/genos97/product-radar-research-agent/tree/main/timeline-maker/timeline-reel-2026/assets/audio/sfx).
- **What it built:** Turned raw Google Maps `Timeline.json` (26,675 km across India in 2026) into a `1080x1920`, `30 fps` HyperFrames + pre-baked Esri dark satellite/reference map reel with a 25 km camera dead-zone, Gaussian-smoothed gimbal follow, mode-coded trails (Motorcycle `#FF2E7E`, Train `#FB923C`, Flight `#38BDF8`, Ferry `#FACC15`), live odometer HUD, and `2026 TIMELINE WRAPPED` finale card (`9,989 km TRAIN`, `7,075 km MOTORCYCLE`, `5,110 km 6 FLIGHTS`, `17 TRIPS`, `316 DAYS`). Enforced zoom `<= 8.2` privacy cap (city/region names only).

### B. [`timeline-maker/celera-timeline-ad/`](https://github.com/genos97/product-radar-research-agent/tree/main/timeline-maker/celera-timeline-ad) (Silent Captioned Promo Ad for `@celera.cc`)
- **Files:** [`compositions/`](https://github.com/genos97/product-radar-research-agent/tree/main/timeline-maker/celera-timeline-ad/compositions) (`scene-01-hook.html` to `scene-05-outro.html`), [`scripts/build-world-demo.py`](https://github.com/genos97/product-radar-research-agent/blob/main/timeline-maker/celera-timeline-ad/scripts/build-world-demo.py), [`index.html`](https://github.com/genos97/product-radar-research-agent/blob/main/timeline-maker/celera-timeline-ad/index.html), [`hyperframes.json`](https://github.com/genos97/product-radar-research-agent/blob/main/timeline-maker/celera-timeline-ad/hyperframes.json), [`package.json`](https://github.com/genos97/product-radar-research-agent/blob/main/timeline-maker/celera-timeline-ad/package.json).
- **What it built:** Multi-continent demo route (Europe rail -> Americas -> Singapore -> Japan) and silent captioned Instagram/Shorts ad selling the core value prop: *"Your first video is FREE · No upload · Instant 1080x1920 MP4"*.

### C. [`timeline-maker/celera-web-studio/`](https://github.com/genos97/product-radar-research-agent/tree/main/timeline-maker/celera-web-studio) (Live SaaS App + Billing + Analytics)
- Extracted from [`account-web/`](https://github.com/genos97/product-radar-research-agent/tree/main/timeline-maker/celera-web-studio/account-web) + [`supabase/`](https://github.com/genos97/product-radar-research-agent/tree/main/timeline-maker/celera-web-studio/supabase) (`account.celera.cc/timeline`, `account.celera.cc/ops-studio-7x9k`, Vitest suite in [`tests/`](https://github.com/genos97/product-radar-research-agent/tree/main/timeline-maker/celera-web-studio/account-web/tests)):
  - **100% Client-Side Parsing & Rendering ([`parser.ts`](https://github.com/genos97/product-radar-research-agent/blob/main/timeline-maker/celera-web-studio/account-web/src/timeline/parser.ts), [`renderer.ts`](https://github.com/genos97/product-radar-research-agent/blob/main/timeline-maker/celera-web-studio/account-web/src/timeline/renderer.ts), [`main.ts`](https://github.com/genos97/product-radar-research-agent/blob/main/timeline-maker/celera-web-studio/account-web/src/timeline/main.ts)):** Parses Android `semanticSegments`, iOS direct-array exports, and legacy Takeout `E7` JSON formats entirely in-browser without uploading personal GPS history. Renders `1080x1920` H.264 MP4s via WebCodecs + `mp4-muxer` with bounded `TileCache` (`100` tiles max), compact memory model, stop-dwell spotlights, and a mandatory **2.5s `"Created by Celera Studio"` outro** for viral output attribution. Removed all in-studio audio controls so uploaders attach trending native IG/YT audio directly. Added contextual `Timeline.json` export help modal & uploaded-file card UX.
  - **Server-Side Quota & Razorpay Gate ([`billing.ts`](https://github.com/genos97/product-radar-research-agent/blob/main/timeline-maker/celera-web-studio/account-web/src/timeline/billing.ts), [`timeline-billing/`](https://github.com/genos97/product-radar-research-agent/tree/main/timeline-maker/celera-web-studio/supabase/functions/timeline-billing), [`0007_timeline_reel.sql`](https://github.com/genos97/product-radar-research-agent/blob/main/timeline-maker/celera-web-studio/supabase/migrations/0007_timeline_reel.sql)):** Mandatory Supabase auth + atomic `consume_timeline_export(uuid)` RPC granting **1 free export** then paywalling unless active `pro` entitlement exists (`billing-checkout` + Razorpay INR 50 / Pro plans).
  - **Private Owner Live Dashboard ([`ops-studio-7x9k/index.html`](https://github.com/genos97/product-radar-research-agent/blob/main/timeline-maker/celera-web-studio/account-web/ops-studio-7x9k/index.html), [`src/ops/main.ts`](https://github.com/genos97/product-radar-research-agent/blob/main/timeline-maker/celera-web-studio/account-web/src/ops/main.ts), [`analytics.ts`](https://github.com/genos97/product-radar-research-agent/blob/main/timeline-maker/celera-web-studio/account-web/src/timeline/analytics.ts), [`timeline-analytics-ingest/`](https://github.com/genos97/product-radar-research-agent/tree/main/timeline-maker/celera-web-studio/supabase/functions/timeline-analytics-ingest), [`timeline-analytics-stats/`](https://github.com/genos97/product-radar-research-agent/tree/main/timeline-maker/celera-web-studio/supabase/functions/timeline-analytics-stats), [`0008_timeline_analytics.sql`](https://github.com/genos97/product-radar-research-agent/blob/main/timeline-maker/celera-web-studio/supabase/migrations/0008_timeline_analytics.sql)):** Tracks real vs. test reels (`page_view`, `upload_click`, `timeline_extracted`, `extract_failed`, `reel_generated`, `reel_downloaded`, `button_click`) restricted strictly to `analytics_owners` via `service_role`.

---

## 3. Everything Done From V7 to V8 (`tools/v8/`, `v8/`)

### A. Step 0 Forensic Diagnosis of Why V7 Fell Short (`audits/v8_step0_report.md`)
- Confirmed **`A1`:** V7's `tools/v7/semantic_cluster.py` forced every row into `16` hard-coded vertical tuples, stranding **`418` of `595` `on_topic` rows (`70.3%`)** and **`52` of `80` commercial money quotes (`65.0%`)** in an unused pool (`scratch/v7_unmatched_pool.jsonl`).
- Confirmed **`A2`, `A3`, `A11`:** `weak_signals.jsonl` was write-only; purity & assignment used the exact same `tfidf_cosine >= 0.06` function; `v7/judge.py` compared raw counts rather than market reality.
- Confirmed **`H2` & `A24`/`A26`:** V7's `Harness2` replaced upstream `ANSWER_FREE_SELECT` with a scalar proxy score; V7's `phase7_validator.py` ran `WEIGHTS_12` *after* `F9` ranking; `planner.py` had a test-ID vs `candidate_id` throttle mismatch.
- Verified legal/market blocks via live `search_web`: DGCA gives zero cash delay compensation, BCI Rules 20/21 ban advocate contingency fees, FinRight/Kustodian already monetize EPFO rejections, and GoKwik/Shiprocket/Shopify Billing crowd V7's top two ranked items.

### B. V8 Code & Pipeline Architecture (`tools/v8/`)
1. **5 Active Discovery Modes + `M5` Demand Priors (`tools/v8/miners/`, `settings/mode_packs.json`):**
   - `M1` Shifts (`m1_shifts_miner.py`): US Federal Register API, India RBI RSS, SEBI RSS.
   - `M3` Labour & Service Spend (`m3_labour_miner.py`): Greenhouse boards, Ashby boards, RemoteOK ops hiring.
   - `M4` Self-Built Workarounds (`m4_workarounds_miner.py`): GitHub Search, npm registry search, StackOverflow voted automation questions.
   - `M7` Commercial Complaints (`m7_complaints_miner.py`): Shopify 1-to-2 star reviews, US B2B iOS App Store RSS, India Google Play Store.
   - `M8` Viral DIY & Trend-Wave Freemium + `M5` (`m8_viral_diy_miner.py`): YouTube outlier DIY search via `yt-dlp`, Hacker News `search_by_date` workaround queries, plus `M5` Google Trends US & IN RSS saved strictly to `v8/demand_priors.json` (`0` evidence rows). Enforces `anti_anchoring_banned_seeds` from `config/v8_objective.yaml` (`"google maps timeline"`, `"timeline.json"`, `"map reel"`, `"location history map"`).
2. **Problem-Atom Extractor & Weighted Money (`F3`, `tools/v8/extractor.py`):**
   - Extracts `problem_atom` (`buyer_role`, `task_verb`, `object_noun`, `jurisdiction_or_platform`) and normalized `workflow_key`.
   - Scores `money_weight` (`self_built_workaround=5.0`, `pays_person=5.0`, `quantified_loss_or_spend=4.0`, `switched_tools=3.0`, `feature_request=2.0`, `generic_complaint=1.0`, `price_only_complaint=0.5`) plus `costs_time` & `payer_present`.
3. **Open SVD Semantic Clustering (`F4`, `tools/v8/open_cluster.py`):**
   - Completely retires the 16 fixed verticals. Uses pure-`numpy` TF-IDF + truncated SVD (`cosine >= 0.34` with `+0.14` `workflow_key` & `+0.22` specific `object_noun` boosts).
   - Scores `novelty_score` against the old 16 prototype vectors and promotes clusters with `>= 2` discovery modes (including `>= 1` non-shift mode) and `>= 3` signals to `LEAD`.
4. **Cross-Cluster Synthesis, Market Reality, Blind Red Team & Multiplicative Judge (`F4c`–`F9b`):**
   - `synthesizer.py`: Unites `>= 3` clusters sharing an `object_noun` (`F4c`), deduplicates at `0.80` cosine, checks `v8/past_verdicts.json` priors, and fills the `(buyer_type x pain_mechanism x business_model)` MAP-Elites grid (`v8/archive/map_elites.json`).
   - `market_reality.py`: Evaluates `T1`–`T12` ceilings (`hobby < $1M`, `lifestyle $1M-$10M`, `venture > $10M`) plus the **5-Gate Viral Freemium Critic** including `FREEMIUM_CAPCUT_1TAP_KILL`.
   - `redteam.py` & `auditor.py`: Blinded F7a 6-point assumption decomposition, F7b gap check, F8 quote-in-snapshot verification.
   - `judge.py`: Multiplicative score (`M_size * (Intensity * Frequency) * ExistingSpend * Distribution * Multipliers`), Part 6.5 strict state rules (`RANKED`, `STAIR-STEP`, `PARKED`, `KILLED`), order-swapped tournament (Elo never mutates state), and `F9b` `EV-INVERT` evolution children.
   - `harness2_engine.py`, `planner.py`, `evaluate.py`: Upstream `ANSWER_FREE_SELECT` (`sequential k=2`, `R=8, P=6`), 14-day reality throttle (`max_unrun = 3`), `EVAL_VERSION 5.0`. Upgraded `product-radar` plugin & `SKILL.md` to `8.0.0`.
5. **Runtime Fixes Applied During `v8_run_501`–`503` Debugging:**
   - `fetch.py`: Unconditional `pii_scan.SCAN_RULES` sanitization across JSON `str`/`int`/`float` (`internal_job_id`, `searchScore`) and non-JSON regex sub (instead of line-dropping XML).
   - `synthesizer.py`: Replaced `2025–2026` hyphenated year literal in `why_now` (`PHONE_NUM` false positive) with `_safe_str(...)` and `2025/2026`.
   - `phases.py`: Incremented `rev` on F3 so `stage_and_commit_jsonl` persists `problem_atom`, `workflow_key`, and `money_weight`.
   - `open_cluster.py`: Stripped miner boilerplate prefixes and excluded `group_key` from SVD text so modes actually merge into multi-mode `LEAD`s.
   - `m8_viral_diy_miner.py`: Switched HN query to `search_by_date` (avoiding future-epoch `0`-hit filtering on a `2026-12-28` host clock) and replaced dead `"shopify"` Greenhouse board with `"datadog"`.
   - `harness2_engine.py`: Added `"BASE"` and `"SELECT_FINAL"` rollouts so `sequential-2` satisfies `R=8, P=6`.

---

## 4. Live V8 Benchmark Results & Key Files (`v8_run_501` to `v8_run_503`)

All final verification gates passed: `ALL_CUSTOMIZATIONS_VALID (41 files checked)`, `LOCKS_OK` across `v4` to `v8`, and `pii_scan.py` `total_findings: 0` across `284` files in `v8/`, `runs/v8_run_501..503`, `final-reports/v8_*`, and `audits/v8_*`.

- **Progress Benchmark:** [`final-reports/v8_progress_benchmark.md`](https://github.com/genos97/product-radar-research-agent/blob/main/final-reports/v8_progress_benchmark.md)
- **Blind 10-Pair Test (Stripped of Version/ID/Mode Labels):** [`final-reports/v8_vs_v7_blind_comparison.md`](https://github.com/genos97/product-radar-research-agent/blob/main/final-reports/v8_vs_v7_blind_comparison.md) (Answer key: [`runs/v8_run_503/blind_key.json`](https://github.com/genos97/product-radar-research-agent/blob/main/runs/v8_run_503/blind_key.json))
- **Living Thesis Inventory & Per-Thesis Live-Search Audits:** [`final-reports/v8_thesis_inventory.md`](https://github.com/genos97/product-radar-research-agent/blob/main/final-reports/v8_thesis_inventory.md), [`final-reports/v8_thesis_inventory.csv`](https://github.com/genos97/product-radar-research-agent/blob/main/final-reports/v8_thesis_inventory.csv), and [`v8/theses/`](https://github.com/genos97/product-radar-research-agent/tree/main/v8/theses) (`9` theses checked live via `search_web`).

| Metric | V7 (`v7_run_404`) | V8 (`v8_run_503` Latest) | Honest Interpretation |
|---|---:|---:|---|
| **Unique Evidence Rows** | `1,160` | `170` (`340` append-only lines) | Smaller sample (`6.8x` fewer rows than V7) |
| **Active Signal Modes** | `1` (`M7` + `7` jobs) | **`5` (`M1=24, M3=13, M4=24, M7=88, M8=21`) + `M5` priors** | Major V8 win |
| **Open Clusters / Multi-Mode Leads** | `8` curated in `16` buckets | **`34` clusters / `14` leads (`41.18%` rate)** | **`100%` novel** outside old 16 buckets (`novelty_mean=0.9276`) |
| **Explicit `money.basis_quote`** | `82 / 1,160` (`7.07%`) | `27 / 170` (`15.88%`: `13` M3 `'hiring'` + `14` buyer spend/loss) | Direct customer spend/loss = `8.24%` (`14/170`) vs V7 `6.38%` (`74/1,160`) |
| **Anti-Anchoring Check** | N/A | **`0` map/timeline hits** | Zero circling around map/timeline reels |
| **`FREEMIUM_CAPCUT_1TAP_KILL`** | None | **Fired (`6` theses killed)** | Caught `3` real YouTube Canva/CapCut tutorials |
| **Live-Search `pro` Thesis Audits** | `8` dossiers | `9` audited -> **`0` unconditional PASS** | Free defaults (`Watchdog`, `Zoho Invoice`, `Shopify Protect`, `FFmpeg`) compressed almost all raw V8 theses |

---

## 5. Exact Remaining Bugs & What We Want Claude to Help Solve

An independent `pro` live-search audit (`v8/theses/*_audit.json` & `final-reports/v8_progress_benchmark.md`) exposed **9 concrete V8 bugs / market-reality gaps**:
1. **Free-Default Compression Killed `8/9` Audited Theses:** Live web checks found `$0` free defaults (`Watchdog: App Spend Audit`, `Shopify Subscriptions`, `Shopify Email`, `Judge.me`, `Zoho Invoice`, `PDFix Lite`, `Chargeflow $0/mo`, `FFmpeg CLI`). Only **`V8-THESIS-v8_run_503-006-EV-INVERT`** survived conditionally (`3/5 BORDERLINE_PASS_AS_PAID_TOOL_NOT_CONSUMER_VIRAL`) when narrowed specifically to post-migration double-billing + free-native switch audits for Shopify stores/agencies.
2. **Stale `f8_audits.json` Parking Bug:** `tools/v8/judge.py` defaults any thesis missing from the current run's `f8_audits.json` to `audit="fail"`, flipping `12` carried-over `501/502` theses to `PARKED` in `503` even though their `v8/audit/*.json` files say `verdict: "pass"`.
3. **Hardcoded TAM Table Drives `RANKED` vs `STAIR-STEP`:** `synthesizer.py` assigns `1,200,000 * $12 = $14.4M/yr` (`venture`) to `consumer_viral_freemium/saas` vs `$8.1M/yr` (`lifestyle`) to `prosumer_creator/viral_freemium` on the *identical* evidence set (`503-004` `RANKED` vs `503-003` `STAIR-STEP`, `0/17` explicit money quotes).
4. **`money_weight=5.0` Inflation on `M4`/`M8`:** `open_cluster_summary.json` claims `100%` (`71/71`) money attachment by counting `44` `self_built_workaround` rows that have **zero** explicit `money.basis_quote`.
5. **Cross-Mode Domain Conflation:** `M1` US Federal Register notices (FDA debarment, HUD HRSD, GENIUS Act stablecoin) and `M3` GitLab jobs merged into Shopify billing, GST, and refund clusters; Shopify billing complaints were mislabelled `leads_crm`.
6. **Generic `F4c` Templates:** Titles (`"Cross-Sector <Noun> Automation & Proof Engine"`), wedges, and channels are templated rather than extracted from the specific free-hook / workflow pain.
7. **Deterministic Judge & Templated Red Team:** `order_swap_consistency=1.0` uses Python tuple comparisons (`ka > kb`), not live LLM semantic swap or live free-competitor web search in `F7a`.
8. **Silent `0`-Row Sources & Future Clock:** `6` allowed sources (`india_rbi_rss`, `sebi_rss`, `ashby_boards`, `github_repos`, `app_store_in_rss`, `hn_algolia`) emitted `0` rows across `501` to `503`; the host Windows clock (`2026-12-28`) also requires date-safe API queries.
9. **Pending Human Blind Calibration (`owner_agreement: null`):** Scoring `final-reports/v8_vs_v7_blind_comparison.md` will populate `human/taste_*.yaml` and unlock `Harness2` `ANSWER_FREE_SELECT`.

### Questions for Claude
1. Given what actually worked in `timeline-maker/` (`1` free browser export w/ end-card viral loop -> paid unlock, vs. zero-demand B2B tickets), how should V8.1 discover **30–100 day rising consumer/prosumer viral DIY tools AND underserved B2B tools** that cannot be 1-tapped for free by CapCut, Canva, FFmpeg, or native platform features?
2. How should V8.1 enforce **bottom-up TAM/pricing, explicit buyer spend (`basis_quote`), and live free-default elimination** *before* synthesis (`F4c`) so `RANKED` contains only real buildable bets?
3. Inspect `final-reports/v8_vs_v7_blind_comparison.md` — which candidates actually win blind, and what V8.1 code/prompt changes give the highest leverage?
