# Cycle 10 Meta-Critique (`cycle_10_meta_critique.md`)

**Evaluator Verdict:** `REGRESSED` — `top_score_100` dropped **-10.5 points** (`85.1` in Cycle 9 → `74.6` in Cycle 10), `clean_buyer_complaint_pct` slipped from `100.0%` (Cycles 4–9) to `98.5%`, and `gate_pass_count` hit a series low of `3 / 11` (`27.3%`).

---

## 1. Scalar Metrics & Trend (`evaluate_cycle_metrics.py` + `autoresearch_results.tsv`)

| Metric | Cycle 9 | Cycle 10 | Delta / Status |
|---|---|---|---|
| `total_signals` | 59 | 68 | +9 |
| `clean_buyer_complaint_pct` | 100.0% | 98.5% | **-1.5 pp (regressed)** |
| `distinct_sources` | 7 | 4 | **-3 sources (regressed)** |
| `candidates_screened` | 11 | 11 | 0 |
| `gate_pass_count` | 4 | 3 | **-1 (27.3% pass rate)** |
| `critic_survivors` | 1 | 1 | 0 (`C10-CAND-09` only, `INVESTIGATE FURTHER`) |
| `top_score_100` | 85.1 | 74.6 | **-10.5 pts (`REGRESSED`)** |
| `catalog_total` | 12 | 13 | +1 |

---

## 2. Measured Defects Across Cycle 10

### Defect 1 (#1 Bottleneck): Pre-Mining Pricing & Platform-Native Blindness (90.9% Total Kill Rate)
- **Evidence (`cycle_10_rejected.md`, `cycle_10_scorecard.csv`):** `8 / 11` candidates (`72.7%`) were killed in Phase 2 (`AUTO_REJECT` or `Gate B`), and `2 / 3` remaining candidates (`C10-CAND-04` Easy Bundles, `C10-CAND-08` Boxify) were killed at Critic P0 for the exact same structural reasons.
- **Root Cause:** `product-radar-signal-miner` scraped 1★ reviews of Shopify apps **without** first checking incumbent pricing tiers or Shopify native capabilities:
  - `C10-CAND-01` (Quote Snap): `$0` Free plan, `$16.99/mo` paid.
  - `C10-CAND-02` (Simple Bundles): `$0` Free plan, `$14–$24/mo` paid, plus `$0` native `Shopify Bundles`.
  - `C10-CAND-03` (Bundler / Fast Bundle): `$0` Free plan, `$9.99/mo` / `$19/mo` paid.
  - `C10-CAND-04` (Easy Bundles): Critic P0 killed because incumbent `Bundler` already sells Mix & Match + unlimited orders at `$9.99/mo` + `$0` Free tier.
  - `C10-CAND-05` (PreOrder Now): `$0` Free plan, `$19.95/mo` paid, plus `$0` native "Continue selling when out of stock".
  - `C10-CAND-06` (Minmaxify / OrderLogic): `$4.99–$10/mo` paid, plus `$0` native `Shopify B2B Catalogs` & Cart Validation Function API.
  - `C10-CAND-07` (Exemptify): `$4.99/mo` paid, plus `$0` native `Shopify Tax` EU VAT/VIES validation.
  - `C10-CAND-08` (Boxify): Critic P0 killed because `Boxify` has a `$19/mo` Starter tier and Shopify Product API lacks `L×W×H` fields.

### Defect 2: Severe Platform Monoculture (85.3% Single-Storefront Concentration)
- **Evidence (`cycle_10_signals.csv`):**
  - `shopify_app_store`: **58 / 68 signals (`85.3%`)** — and `9 / 11` candidates.
  - `atlassian_marketplace_paid`: `5` signals (`7.4%`).
  - `stackexchange_stackoverflow`: `4` signals (`5.9%`).
  - `wordpress_reviews_rss`: `1` signal (`1.5%`) — single WPClever support ticket (`C10-SIG-003`), killed by Gate D (`Single-Anecdote Trap`).
- `distinct_sources` collapsed from `7` (Cycle 9) to `4` (Cycle 10), starving the pipeline of higher-ACV B2B ecosystems (DevOps/CI, B2B SaaS G2/Capterra, Chrome/Workspace, cloud billing/compliance).

### Defect 3: Stale Signals (35.3% Pre-2025) & Non-Buyer StackOverflow Noise
- **Evidence (`cycle_10_signals.csv`):**
  - **24 / 68 signals (`35.3%`) are dated `2024` or earlier**, reaching back **13 years**:
    - `C10-SIG-010`: `2013-05-03` (Magento checkout tax SO question, `engagement:0`)
    - `C10-SIG-036`: `2017-01-19` (Minmaxify 1★ review)
    - `C10-SIG-008`: `2018-11-02` (Virto Commerce SO question, `engagement:0`)
    - `C10-SIG-007`: `2019-06-28` (B2C/B2B quote SO question, `engagement:0`)
    - `C10-SIG-040`: `2020-02-10` (OrderLogic 1★ review)
    - Plus 19 more rows from `2021–2024`.
  - All 4 `stackexchange_stackoverflow` rows (`C10-SIG-007` to `C10-SIG-010`) have `engagement:0` and `rating_or_score:question` — developer implementation questions, not 2025–2026 buyer spend complaints.

### Defect 4: Repeat-Topic Memory Leak (`Backbone Work Sync`)
- **Evidence (`cycle_10_signals.csv`, `cycle_10_rejected.md`):** `C10-SIG-002` mined `Backbone Work Sync for Jira`, which was **already rejected in Cycle 9 (`C9-CAND-05`)**. `tested_topics_memory.json` was not checked before mining/clustering `C10-CAND-11`.

### Defect 5: Zero Google Autocomplete Hits Across All 10 Rejected Candidates
- **Evidence (`cycle_10_rejected.md`):** Every single candidate run through `verify_trends_and_killcheck.py` (`C10-CAND-01` through `C10-CAND-08`) returned `0 Google Autocomplete hits`. Either queries passed to the script are over-specified candidate titles rather than 2–3 word buyer search terms, or the pipeline is picking sub-scale micro-niches with no search pull.

---

## 3. New Open-Source Resources Discovered

1. **`comparedge/price-watch-mcp`** (GitHub — SaaS Price-Change History & Watch-Log MCP Server)
   - Exposes `biggest_increases` and category price-change sweeps over time, letting miners target **verified >=$49/mo B2B SaaS pricing rug-pulls** instead of `$0–$19/mo` Shopify widgets.
2. **`usernam3/shopify-app-store-scraper` & `omkarcloud/g2-scraper`** (GitHub — Structured Marketplace Pricing + Review Scrapers)
   - `usernam3/shopify-app-store-scraper` extracts **pricing plan tiers + feature matrices** alongside reviews so we can enforce a hard `min_paid_price >= $29/mo` & `no_free_core_tier` pre-filter *before* emitting signals; `omkarcloud/g2-scraper` unlocks higher-ACV B2B SaaS categories outside Shopify.

---

## 4. Concrete Upgrades for Cycle 11

1. **Enforce Pre-Mining Pricing & Recency Hard Filters (Signal Miner + Validator):**
   - Reject any signal dated `< 2025-01-01` at ingestion (eliminating the 35.3% stale 2013–2024 backlog) and reject `stackexchange_stackoverflow` rows with `engagement:0` unless tied to a paid SaaS deprecation/rug-pull.
   - Require `product-radar-signal-miner` to extract the incumbent's **lowest paid tier** and **free tier scope** *before* creating a candidate; drop any incumbent with `min_paid_tier < $29/mo` or a `$0` unlimited-core free plan.
2. **Enforce `tested_topics_memory.json` Deduplication & Source Diversity Quota:**
   - Cross-check every mined app/topic against `tested_topics_memory.json` prior to clustering (preventing Cycle 9 → Cycle 10 repeats like `Backbone Work Sync`).
   - Cap any single storefront (`shopify_app_store`) at **<=35% of total signals** (max ~20 rows) and require **>=6 distinct sources** (adding G2/Capterra B2B SaaS, GitHub/DevOps/CI, Chrome/Workspace, and cloud/API billing complaints).
3. **Fix `verify_trends_and_killcheck.py` Query Formulation:**
   - Pass **2–3 word buyer-intent search phrases** (e.g., `"shopify shipping rules"`, `"jira asset management"`) alongside the candidate label so Google Autocomplete measures real buyer search demand rather than returning `0` on 8-word internal candidate titles.

### Highest-Yield `next_cycle_focus` for Cycle 11
**High-ACV (`$49+/mo`) B2B SaaS & DevOps/Cloud-Ops Pricing Rug-Pulls and Compliance/Audit Automation** (mined via G2/Capterra, Atlassian Cloud Enterprise, GitHub Issues/Marketplace, and `price-watch` style pricing-hike signals — capped at <=35% Shopify).
