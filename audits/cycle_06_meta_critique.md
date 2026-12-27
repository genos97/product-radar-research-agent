# Cycle 6 Independent Meta-Self-Critique (`cycle_06_meta_critique.md`)

## 1. Scalar Evaluation & Ratchet Status

From `evaluate_cycle_metrics.py` and `autoresearch_results.tsv`:

| Metric | Cycle 2 (Baseline) | Cycle 3 (Improved) | Cycle 4 (Regressed) | Cycle 5 (Improved) | Cycle 6 (Current) | Delta (C6 vs C5) |
|---|---:|---:|---:|---:|---:|---:|
| `total_signals` | 158 | 64 | 75 | 60 | 75 | +15 |
| `clean_buyer_complaint_pct` | 45.6% | 98.4% | 100.0% | 100.0% | **100.0%** | 0.0% |
| `distinct_sources` | 5 | 5 | 6 | 3 | **4** | +1 |
| `candidates_screened` | 12 | 12 | 12 | 11 | 12 | +1 |
| `gate_pass_count` | 4 | 4 | 5 | 4 | 4 | 0 |
| `critic_survivors` | 1 | 3 | 2 | 2 | **1** | **-1** |
| `top_score_100` | 80.1 | **84.3** | 77.3 | 82.2 | **73.6** | **-8.6** |
| `catalog_total` | 1 | 4 | 6 | 8 | 9 | +1 |
| `ratchet_status` | `BASELINE` | `IMPROVED` | `REGRESSED` | `IMPROVED` | **`REGRESSED`** | Worst `top_score_100` on record |

**Diagnosis:** Cycle 6 suffered the worst regression in the logged history of the pipeline (`top_score_100` fell `-8.6` points to `73.6`, `critic_survivors` dropped to `1`, and even that lone survivor `C6-CAND-01` received an `INVESTIGATE FURTHER` caveat rather than a clean launch verdict). Despite `100.0%` surface signal cleanliness, the upstream signal pool was flooded with low-WTP consumer/mobile app reviews and single-topic HN threads, while Phase-2 gating leaked 3 clearly non-viable candidates straight into P0 Critic rejection.

---

## 2. Measured Defects Across Pipeline Stages

### Defect 1 (#1 Bottleneck): Consumer/Prosumer Mobile App Pollution in `google_play_reviews` (53.3% of All Signals)
Inspection of `cycle_06_signals.csv` (75 rows total) shows `google_play_reviews` accounted for **40 of 75 rows (53.3%)**:
- **Consumer & low-WTP app noise:** Rows included `Video Downloader for Vimeo (5,000+)` (`C6-010`: *"very bad download 😕 ye main kabhi nhi krunga"*), `Magisto` (`C6-011`–`C6-013`), `VideoMaster: Audio Editor & EQ` (`C6-047`–`C6-049`), and `VideoVerb` (`C6-050`–`C6-052`), alongside consumer-facing mobile gripes on `Vimeo` (`C6-005`: age verification) and `Buffer`/`Hootsuite`/`Clockify` mobile UX.
- **Direct downstream casualty:** 5 of the 8 Phase-2 rejections (`C6-CAND-02`, `C6-CAND-09`, `C6-CAND-10`, `C6-CAND-11`, `C6-CAND-12`) were anchored on these mobile/prosumer clusters and immediately failed `AUTO_REJECT` (`declining_hn_velocity_without_paid_backing` or `free_core_anchor_detected_in_url`), Gate B (`$0` CapCut/Audacity/Meta Business Suite/Zoho Invoice/Clockify Free), or Gate C/E (HIPAA/GLBA regulated EHR/tax suites).

### Defect 2: `hacker_news` Query Monoculture (18 of 19 HN Rows on One PE Acquirer)
Of the 19 `hacker_news` rows (`C6-056`–`C6-074`, 25.3% of the dataset), **18 consecutive rows (`C6-057`–`C6-074`) came from `"Bending Spoons ..."` queries** (Meetup, Mailchimp, FreshBooks, Harvest, Evernote, WeTransfer).
- Repeating a single acquirer keyword across 18 rows starved other B2B switching/workaround queries (`still doing this in Excel`, `we pay someone`, `would pay for`) and failed to surface fresh B2B workflow pain.
- The main candidate derived from this cluster (`C6-CAND-06`, Flat-Rate BYO-Stripe Agency Time-Tracking & Invoicing) was **killed at P0** (`61.1/100`) because `Invoice Ninja Pro` (`$14/mo`) already ships BYO-Stripe + unlimited clients and FreshBooks HN velocity is declining (`0.41x` YoY, `AUTO_REJECT`).

### Defect 3: 75% Post-Gate P0 Kill Rate (Early-Kill Leakage)
Of the 12 screened candidates, **8 died in Phase 2 (66.7%)** and **3 of the 4 gate-passers (75.0%) died at P0** in `cycle_06_scorecard.csv`:
- `C6-CAND-05` (*Lightweight Gutenberg Quiz/Survey Plugin*, `46.5/100`): Had `0` Google Autocomplete pull (`AUTO_REJECT`) and `$0` `Forminator` native Gutenberg quiz/poll support—yet was allowed past Phase 2.
- `C6-CAND-06` (*Flat-Rate BYO-Stripe Agency Time-Tracking*, `61.1/100`): Had `0.41x` YoY HN velocity (`AUTO_REJECT`) and `$14/mo` `Invoice Ninja Pro` direct incumbent—yet passed Phase 2.
- `C6-CAND-08` (*Jira Forge Timesheet & Clean Export*, `63.8/100`): Multiple Forge-native Marketplace apps (`Advanced Timesheets & Worklogs`, `Worklogs & Timesheets`, `TimeEase`) already ship free-to-10-user XLSX/CSV timesheets—missed during Phase-2 existence check.

### Defect 4: Source Diversity & Rating-Filter Slippage (Cycle 5 Upgrades Unapplied)
- `distinct_sources` was `4` (`google_play_reviews`: 40, `hacker_news`: 19, `atlassian_marketplace_paid`: 10, `wordpress_reviews_rss`: 6), with **0 rows from Shopify App Store, Chrome Web Store, Mozilla AMO, or G2/Capterra**, meaning Cycle 5's G2/Capterra & Shopify upgrades were not executed.
- In `wordpress_reviews_rss`, `C6-044` (`Seriously Simple Podcasting`) was tagged `1-2★ review` despite its verbatim text explicitly stating **`Rating: 3 stars`**, and `C6-002`, `C6-003`, `C6-044` targeted `$0` or `$4.99/mo` plugins (`< $29/mo` paid-backing floor).

---

## 3. New Open-Source Resources Discovered (`search_web`)

1. **`omkarcloud/shopify-reviews-scraper`** + **`CleanScrape/agent-skills`** (GitHub OSS)
   - *Solves:* Cycle 6's #1 bottleneck (53.3% Google Play consumer noise and 0 Shopify/B2B marketplace coverage). `omkarcloud/shopify-reviews-scraper` extracts structured paid B2B merchant reviews without complex proxies, while `CleanScrape/agent-skills` provides modular `SKILL.md` marketplace-scraping templates.
2. **`lbj96347/compete`** (`compete/skills/compete/SKILL.md`) + **`akumar1903/AI-Powered-Market-Research-MCP-Server`** (GitHub OSS)
   - *Solves:* Cycle 6's 75% post-gate P0 kill rate (`C6-CAND-05`, `06`, `08`). `lbj96347/compete` structures multi-dimensional competitive intelligence reports, and `AI-Powered-Market-Research-MCP-Server` (Python + FastMCP + Tavily) automates live competitor pricing and feature-matrix verification before shortlisting.

---

## 4. Concrete Upgrades for Cycle 7

### Upgrade 1: Cap `google_play_reviews` & Ban Consumer/Low-WTP Apps (`mine_b2b_ecosystems.py`)
- Add a hard CLI/source cap of **`<= 15%` (`<= 10` rows)** for `google_play_reviews`, or disable it by default in favor of paid B2B ecosystems (`shopify_app_store`, `atlassian_marketplace_paid`, `wordpress_reviews_rss` paid WooCommerce/agency plugins `>= $49/yr`, and `chrome_web_store`).
- Expand `BANNED_CONSUMER_GIANTS` to block prosumer/consumer media utilities (`video downloader`, `videoverb`, `videomaster`, `magisto`, `podvio`, `vimeocreate`), and enforce `1–2★` regex filtering on `wordpress_reviews_rss` so `Rating: 3 stars` (`C6-044`) is dropped before CSV write.

### Upgrade 2: Enforce Per-Entity Diversity Cap in `mine_switching_and_spend.py`
- Add a **`max_rows_per_entity = 3`** (and `max_rows_per_query = 4`) deduplication guard in `mine_switching_and_spend.py` so a single company/acquirer (like `Bending Spoons` taking 18 of 19 HN rows in Cycle 6) cannot monopolize the switching-signal pool.
- Rotate mandatory B2B workflow queries (`still doing this in Excel`, `we pay someone`, `would pay for`, `csv export broken`, `quickbooks sync`) across HN, StackExchange, and GitHub Issues.

### Upgrade 3: Hard-Block `AUTO_REJECT` Candidates from Reaching Specialist Evaluation (`verify_trends_and_killcheck.py` / `early-kill-checker`)
- Make any `verify_trends_and_killcheck.py` `AUTO_REJECT` flag (`flat_zero`, `declining_hn_velocity_without_paid_backing`, or `free_core_anchor_detected_in_url`) a **non-overridable Phase-2 halt**—preventing zero-pull/free-anchor candidates (`C6-CAND-05`, `C6-CAND-06`) from burning specialist/critic cycles.
- Require a mandatory **3-competitor live pricing & feature-parity check** (using `AI-Powered-Market-Research-MCP-Server` or `search_web`) *before* Gate B passes, explicitly checking for `$0` native/OSS alternatives (`Forminator`, Forge timesheets) and sub-`$29/mo` incumbents (`Invoice Ninja $14/mo`).

---

## 5. Single Highest-Yield `next_cycle_focus`

**Paid B2B merchant, agency, and engineering workflow bottlenecks (`$49+/mo` proven spend) mined across `>= 5` non-mobile sources (`apps.shopify.com` paid Ops/3PL/ERP/billing apps via `omkarcloud/shopify-reviews-scraper`, `atlassian_marketplace_paid` `1–2★` non-timesheets/non-dashboard add-ons, `wordpress_reviews_rss` paid WooCommerce/agency plugins `>= $49/yr`, `chrome_web_store` B2B extensions, and entity-capped `HN`/`GitHub Issues` Excel-workaround threads)—with zero consumer Play Store noise and strict `AUTO_REJECT` enforcement.**
