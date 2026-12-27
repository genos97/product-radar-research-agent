# Cycle 7 Independent Meta-Self-Critique (`cycle_07_meta_critique.md`)

## 1. Scalar Evaluation & Ratchet Status

From `evaluate_cycle_metrics.py` and `autoresearch_results.tsv`:

| Metric | Cycle 2 (Baseline) | Cycle 3 | Cycle 4 | Cycle 5 | Cycle 6 | Cycle 7 (Current) | Delta (C7 vs C6) |
|---|---:|---:|---:|---:|---:|---:|---:|
| `total_signals` | 158 | 64 | 75 | 60 | 75 | 60 | -15 |
| `clean_buyer_complaint_pct` | 45.6% | 98.4% | 100.0% | 100.0% | 100.0% | **100.0%** | 0.0% |
| `distinct_sources` | 5 | 5 | 6 | 3 | 4 | **7** | **+3** |
| `candidates_screened` | 12 | 12 | 12 | 11 | 12 | 12 | 0 |
| `gate_pass_count` | 4 | 4 | 5 | 4 | 4 | 4 | 0 |
| `critic_survivors` | 1 | 3 | 2 | 2 | 1 | **1** | 0 |
| `top_score_100` | 80.1 | **84.3** | 77.3 | 82.2 | 73.6 | **71.3** | **-2.3 (All-Time Low)** |
| `catalog_total` | 1 | 4 | 6 | 8 | 9 | 10 | +1 |
| `ratchet_status` | `BASELINE` | `IMPROVED` | `REGRESSED` | `IMPROVED` | `REGRESSED` | `IMPROVED` *(false positive)* | — |

**Diagnosis:** Although `evaluate_cycle_metrics.py` logged `IMPROVED` (because `clean_pct` stayed `100.0%` and `critic_survivors` stayed `1`) and `distinct_sources` rose from `4` to `7`, Cycle 7 actually hit an **all-time low `top_score_100` of `71.3`**, barely clearing the `70.0` survivor floor. The lone survivor (`C7-CAND-02`: *Shopify Supplier & POS Inventory Sync*) received an `INVESTIGATE FURTHER (Pre-Code Validation Required)` verdict with weak differentiation (`att_15 = 5.0`, `dist_15 = 6.0`, `wedge_12 = 6.0`). Meanwhile, **11 of 12 candidates (91.7%) were killed**—8 at Phase-2 Early Kill and 3 at Critic P0.

---

## 2. Measured Defects Across Pipeline Stages

### Defect 1 (#1 Bottleneck): Zero-Pull / Free-Tier / OSS Noise Flooding the Signal Pool (66.7% Early Kill Rate)
Of 12 screened candidates in `cycle_07_rejected.md`, **8 failed Phase 2**, and **7 of those 8 triggered `AUTO_REJECT` in `verify_trends_and_killcheck.py`** (`0` Google Autocomplete suggestions and `0/0` or declining HN hits):
- **OSS GitHub Issues with zero proven spend (8 of 60 rows = 13.3%):** `C7-SIG-33` through `C7-SIG-40` (`github_issues`) are 0–1 comment open-source feature requests and parser bugs (`PDF/UA Remediation`, `European Accessibility Act`, `Tencent/WeKnora`, `QwenLM/Qwen-Agent`). `C7-SIG-36` (`storytold/designcraft/issues/3838`) is literally a ChatGPT-generated feature proposal (*"This proposal was prepared with the assistance of OpenAI's ChatGPT"*), not a buyer complaint. These directly produced `C7-CAND-05` and `C7-CAND-06`, both `AUTO_REJECT`ed.
- **Free/consumer mobile & Chrome extension gripes (14 of 60 rows = 23.3%):** `C7-SIG-25`–`C7-SIG-29` (`Smallpdf`, `Acrobat Reader` on `google_play_reviews`) and `C7-SIG-49`–`C7-SIG-57` (`Table Capture` at `$12/yr`, `PDF Table to Excel`, `WCAG Color contrast checker`, `HubSpot Sales` `$0` free extension on `chrome_web_store`). Every resulting candidate (`C7-CAND-10`, `C7-CAND-11`, `C7-CAND-12`) failed `Gate B` (`$0` free alternatives like `PDFgear`, `Instant Data Scraper`, `Tabula`, `Chrome DevTools`) and `Gate D` (`< $29/mo` paid-backing floor).
- **In-app/support-tier non-B2B WP/Atlassian clusters:** `C7-CAND-04` (Equalize Digital `$15.83/mo`, Elementor Ally `$8/mo`), `C7-CAND-08` (Comala/Space Sync killed by native Confluence Cloud Page Approvals), and `C7-CAND-09` (draw.io `$0` for 1–10 users, 170+ releases in 2026) all failed `AUTO_REJECT` + `Gate B` / `Incumbent Changelog Kill`.

### Defect 2: 75% Post-Gate P0 Kill Rate from Unchecked Layer-2 Competitors & Sub-Scale SOM
Of the 4 candidates that passed Phase 2, **3 (75.0%) were killed at P0** in `cycle_07_scorecard.csv`:
- **`C7-CAND-01` (Shopify Bulk CSV/Metafield Ops — Matrixify Wedge):** Exact wedge preempted by `DataEase` (`$9/mo` flat, unlimited rows) and `Altera`, plus a 1–4 week one-off migration churn cliff and `0` vs `7` declining HN velocity.
- **`C7-CAND-03` (WordPress Woo/ACF CSV/XML Exporter — WP All Import Wedge):** Saturated by `WP Ultimate CSV Importer` (`$199–$299` lifetime) and `WebToffee`, with sub-scale Year-1 SOM (`$41.7k–$83.3k` at `$79/yr` ARPU).
- **`C7-CAND-07` (Atlassian Forge PDF/Word Exporter):** Exact Forge-native 1/3rd-price wedge already preempted by `Pressmark` (`$1.15/user/mo` vs Midori `$3.49/user/mo`), plus Atlassian Forge's 25s UI resolver timeout blocking 1,000+ issue compliance PDFs.

### Defect 3: `evaluate_cycle_metrics.py` Blind Spots (Inflated `100.0%` Cleanliness & False `IMPROVED` Ratchet)
Inspection of `startup-research/tools/evaluate_cycle_metrics.py` reveals two metric bugs:
1. **`is_clean_row()` misses OSS/consumer noise:** It only filters `BANNED_GIANTS`, `SELF_PROMO`, `vertexaisearch`, and `len(quote) < 25`. Thus, ChatGPT-authored GitHub feature proposals (`C7-SIG-36`), 0-comment OSS bugs (`C7-SIG-38`–`40`), and `$0` Chrome/Play Store consumer complaints (`Smallpdf`, `Acrobat Reader`, `HubSpot Sales`) all scored `100.0%` clean.
2. **Ratchet ignores `top_score_100`:** Line 89 (`elif clean_pct >= prev_clean and (survivors >= prev_surv or clean_pct >= prev_clean + 15.0): ratchet = "IMPROVED"`) marked Cycle 7 as `IMPROVED` even though `top_score_100` dropped `-2.3` points to an all-time low (`71.3`).

### Defect 4: Cycle 6 Upgrades Partially Unapplied
Cycle 6's critique recommended banning consumer/prosumer utilities in `google_play_reviews` and enforcing a 3-competitor live pricing check before Gate B. In Cycle 7, `google_play_reviews` dropped to 5 rows (`Smallpdf`, `Acrobat Reader`), which was better, **but** the same consumer/free-tier leak simply shifted into `chrome_web_store` (9 rows) and `github_issues` (8 rows), and Layer-2 competitors (`DataEase`, `Pressmark`, `WP Ultimate CSV Importer`) were still missed until Critic P0.

---

## 3. New Open-Source Resources Discovered (`search_web`)

1. **`comparedge/price-watch-mcp`** (GitHub OSS — ComparEdge)
   - *What it does:* An MCP server exposing verified SaaS price-change logs, historical tier metrics, and packaging shifts across hundreds of B2B tools.
   - *Solves:* Cycle 7's 75% post-gate P0 kill rate and missed Layer-2 pricing/packaging checks (`DataEase $9/mo`, `Pressmark $1.15/user/mo`, `Equalize Digital $15.83/mo`), enabling Phase-2 `early-kill-checker` to verify `>= $29/mo` incumbent pricing and tier shifts before shortlisting.
2. **`cotdp/scraper-mcp`** + **`phuryn/pm-skills`** (`pm-market-research/skills/competitor-analysis/SKILL.md`) (GitHub OSS)
   - *What they do:* `cotdp/scraper-mcp` is a context-optimized web scraping MCP server (70–90% token reduction via server-side HTML/CSS filtering to markdown); `phuryn/pm-skills` provides a structured `competitor-analysis` `SKILL.md` for direct/indirect feature-matrix and pricing audits.
   - *Solves:* Shallow Layer-2 competitor existence checks during `early-kill-checker` and `competitor-wedge`, preventing already-preempted wedges (`C7-CAND-01`, `03`, `07`) from consuming specialist turns.

---

## 4. Concrete Upgrades for Cycle 8

### Upgrade 1: Fix `evaluate_cycle_metrics.py` Cleanliness & Ratchet Logic
- In `is_clean_row()`: reject `github_issues` rows that lack explicit commercial/spend markers (`$`, `pricing`, `subscription`, `paid`, `enterprise`, `invoice`, `license`, `contract`) or contain LLM-proposal boilerplate (`assisted by chatgpt`, `prepared with the assistance of`), and expand `BANNED_GIANTS` / free-extension filters to drop `acrobat reader`, `smallpdf`, `hubspot sales`, and `wcag color contrast`.
- In `main()`: update the ratchet condition so `IMPROVED` requires `top_score_100 >= prev_top_score` (or `survivors > prev_surv`) when `clean_pct` is already `>= 95.0%`, preventing a score drop (`73.6 -> 71.3`) from logging `IMPROVED`.

### Upgrade 2: Enforce `$29/mo` Paid-Backing & Non-Zero Demand Pre-Filter in `mine_b2b_ecosystems.py`
- Require every `chrome_web_store` and `wordpress_reviews_rss` target to have a verified paid tier `>= $29/mo` (or `>= $290/yr`) **at signal-collection time**—dropping `$0` extensions (`HubSpot Sales`, `WCAG Color contrast checker`) and `$12/yr` micro-utilities (`Table Capture`) before they enter `cycle_08_signals.csv`.
- Drop `google_play_reviews` and non-commercial `github_issues` from default mining; reallocate those slots to **G2 / Capterra / TrustRadius B2B SaaS categories**, **Shopify App Store paid Ops/ERP/3PL/B2B-wholesale apps (`$49+/mo`)**, and **Atlassian Marketplace paid Cloud add-ons (`>= $3/user/mo`)**.

### Upgrade 3: Mandatory Layer-2 Preemption & `>= $100k` SOM Check Before Critic (`early-kill-checker`)
- Wire `comparedge/price-watch-mcp` + `cotdp/scraper-mcp` (or targeted `search_web`) into Phase 2 to run a **3-query Layer-2 preemption check** (`"<category> alternative"`, `"<incumbent> cheaper alternative"`, `"<platform> <workflow> app pricing"`) and reject any candidate where a direct Layer-2 challenger already undercuts at `<=$15/mo` (e.g., `DataEase`, `Pressmark`) or Year-1 SOM falls below `$100k ARR`.

---

## 5. Single Highest-Yield `next_cycle_focus`

**High-ARPU (`$49–$299/mo`) B2B recurring workflow bottlenecks in Shopify Plus / 3PL / B2B wholesale Ops, NetSuite/QuickBooks/Xero accounting reconciliation, and Atlassian/HubSpot/Salesforce admin governance—mined exclusively from paid B2B storefronts (`apps.shopify.com`, `marketplace.atlassian.com`, `G2/Capterra`) and commercial `HN` switching threads, with `$0` consumer extensions, `google_play_reviews`, and zero-spend GitHub OSS issues excluded.**
