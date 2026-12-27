# Cycle 14 Meta-Critique (`cycle_14_meta_critique.md`)

**Auditor:** `product-radar-meta-self-critic` (Independent Fresh-Eyes Audit)  
**Date:** 2026-12-26  
**Ratchet Status:** `REGRESSED` (`0` critic survivors, `0.0` top score; Cycle 13 had `1` survivor at `80.3`)

---

## 1. Locked Scalar Evaluator Results

Executed `evaluate_cycle_metrics.py --cycle 14`:

| Metric | Cycle 13 | Cycle 14 | Delta |
|---|---:|---:|---:|
| `total_signals` | 57 | 57 | 0 |
| `clean_buyer_complaint_pct` (script) | 100.0% | 100.0% | 0.0% |
| `distinct_sources` | 4 | 5 | +1 |
| `candidates_screened` | 11 | 11 | 0 |
| `gate_pass_count` | 5 | 3 | -2 |
| `critic_survivors` | 1 | 0 | -1 |
| `top_score_100` | 80.3 | 0.0 | -80.3 |
| `catalog_total` | 16 | 16 | 0 |
| `ratchet_status` | `IMPROVED` | `REGRESSED` | — |

---

## 2. Measured Defects (Root-Cause Audit)

### Defect 1 (#1 Bottleneck): Catalog Duplication & Exhausted Ecosystem Over-Mining (0% Shopify App Store)
- **Evidence:** `cycle_14_signals.csv` had **0 signals** from the Shopify App Store—despite Shopify producing **7 of the 16** surviving products in `master_product_catalog.csv` (`C4-CAND-09`, `C5-CAND-01`, `C5-CAND-07`, `C7-CAND-02`, `C8-CAND-05`, `C9-CAND-07`, `C10-CAND-09`).
- Instead, 40.4% of signals (`23/57`) came from `atlassian_marketplace_paid` (already mined heavily in Cycles 3, 11, and 13) and 28.1% (`16/57`) came from low-WTP `wordpress_org_reviews` / `wordpress_reviews_rss`.
- Worse, **2 of the 3** candidates that passed Phase-2 gates (`C14-CAND-05` Zephyr/Jira Test Management and `C14-CAND-11` EU Compliance/CRA) directly overlapped existing catalog entries (`C3-CAND-01` and `C11-CAND-11`) before being P0-killed by the critic.

### Defect 2: False-Positive `100.0%` Cleanliness Masking PR & Self-Promo Noise
- **Evidence:** `evaluate_cycle_metrics.py` (`is_clean_row`, L22-41) reported `100.0%` clean buyer complaints, but manual inspection of `cycle_14_signals.csv` shows **6 of 57 rows (10.5%)** are **not buyer complaints** (true clean rate = **89.5%**, `51/57`):
  - **5 GitHub PRs (`/pull/`):** `C14-SIG-005` (bugfix PR), `C14-SIG-007` (`Add Vardgo EU Pay Transparency Diagnostic` to `awesome-local-first`), `C14-SIG-008` (regulation-pack PR), `C14-SIG-009` (`Add Bandplain` to `awesome-remote-mcp-servers`), and `C14-SIG-010` (feature PR).
  - **1 HN Founder Self-Promo:** `C14-SIG-055` (`"APIKulture. An alternative to Postman/Insomnia/Bruno. To be honest, I started this because..."`).
- Because `is_clean_row` only checks `SELF_PROMO` phrases (`show hn`, `i built `, etc.) and ignores `/pull/` URLs and `"i started this"` / `"adds "` listing PRs, PR/promo noise inflated signal counts and fed shallow candidates (`C14-CAND-10`, `C14-CAND-11`).

### Defect 3: High Early-Kill Rate (`8/11 = 72.7%`) from Free-Core/OSS & Incumbent-Changelog Blindness
- **Evidence:** `cycle_14_rejected.md` shows **8 of 11** candidates died in Phase-2 gates, and **all 3** survivors (`C14-CAND-05` at 80.8, `C14-CAND-01` at 73.6, `C14-CAND-11` at 60.5) were P0-killed in Phase 3:
  - **4 candidates** (`C14-CAND-02`, `-03`, `-04`, `-07`) targeted complaints that incumbents had *already fixed* in 2025–2026 changelogs (eazyBI v8.2–v9.1 Jira 11, Rich Filters `-jira11`, Gliffy Forge/Mermaid, Space Sync v6.5.0, FOX v2.5.8).
  - **7 candidates** (`C14-CAND-01`, `-03`, `-05`, `-06`, `-07`, `-08`, `-09`, `-10`) failed **Gate B** because `$0` OSS or `$0` Forge/WP.org defaults already existed (`Playwright Results for Jira`, `Aura Table Filter`, `draw.io`, `MainWP`, `WooPayments`, `Bruno`/`Yaak`/`Hoppscotch`, `Joplin`/`Kimai`/`Invoice Ninja`).
  - **3 candidates** (`C14-CAND-04`, `-07`, `-11`) returned `0` Google Autocomplete and `0` HN velocity in `verify_trends_and_killcheck.py`.

### Defect 4: Missed High-WTP B2B Angles
- **Missed in Atlassian:** 2026 **Atlassian Data Center EOL / mandatory Cloud migration** tooling gaps and **Rovo/Forge AI credit overage** complaints, rather than legacy diagramming/table/reporting mega-addons.
- **Missed Outside Atlassian/WP:** **Shopify App Store** (`Orders & Shipping`, `Finances`, `B2B/Wholesale`), **HubSpot App Marketplace**, **Xero / QuickBooks App Store**, and **Chrome/Firefox B2B workflow extensions**.

---

## 3. New Open-Source Resources Discovered

1. **`omkarcloud/shopify-reviews-scraper`** (`https://github.com/omkarcloud/shopify-reviews-scraper`)  
   - Open-source Python scraper that extracts Shopify App Store reviews as clean JSON without API keys or proxies. Directly solves Cycle 14's #1 bottleneck (0% Shopify App Store review coverage in `cycle_14_signals.csv` because `mine_b2b_ecosystems.py` only parses Shopify search HTML listings without extracting 1–3 star review bodies).
2. **`phuryn/pm-skills` (`skills/competitor-analysis/SKILL.md`)** (`https://github.com/phuryn/pm-skills`) & **`coreyhaines31/marketingskills` (`skills/competitor-profiling/SKILL.md`)** (`https://github.com/coreyhaines31/marketingskills`)  
   - Structured agent `SKILL.md` frameworks for live competitor feature/pricing mapping and differentiation checks, directly usable to tighten Phase-2 Gate B (`$0` OSS/Forge incumbent detection) before candidates consume Phase-3 specialist tokens.

---

## 4. Concrete Upgrades for Cycle 15 (Apply Before Running Cycle 15)

1. **Patch `evaluate_cycle_metrics.py` (`is_clean_row`, L22–41):**  
   - Reject GitHub PR URLs (`"/pull/" in url`) unless the quote is an explicit user bug report, and expand `SELF_PROMO` with `("i started this", "we built ", "adds ", "check out my")`. This prevents PR listings and founder promos from inflating `clean_buyer_complaint_pct` to `100.0%`.
2. **Upgrade `mine_b2b_ecosystems.py` for Shopify 1–3★ Review Extraction + Catalog Deduplication:**  
   - Integrate review-page extraction (modeled on `omkarcloud/shopify-reviews-scraper`) for `SHOPIFY_CATEGORY_MAP` (`orders-and-shipping`, `finances`, `selling-products`, `store-management`) so Shopify yields verbatim 1–3 star buyer complaints instead of 0 rows.
   - Add a pre-shortlist filter against `master_product_catalog.csv` keywords (`Jira Test Management`, `CRA`, `SBOM`, `Epic Templates`, `Rollup`, `Wholesale`, `Returns`) so `C3-CAND-01` / `C11-CAND-11` duplicates are dropped in Phase 1 before scoring.
3. **Add `<=30%` WordPress Cap & Mandatory Changelog Pre-Check in Phase 2:**  
   - Cap `wordpress_org_reviews` + `wordpress_reviews_rss` at `<=15%` of total signals (down from `28.1%` in Cycle 14) due to chronic `$0` WP.org/free-core Gate B failures.
   - Require `product-radar-early-kill-checker` to verify `2025-2026` incumbent release notes *before* candidate shortlisting, and drop any candidate with `0` autocomplete + `0` HN hits immediately unless backed by `>=3` paid-app 1–2★ reviews from the last 90 days.

---

## 5. Single Highest-Yield `next_cycle_focus`

**`Shopify App Store 1-3★ Paid App Review Mining (Orders/Fulfillment, Finances/Tax/Reconciliation, B2B/Wholesale) + HubSpot/Xero B2B App Ecosystem Gaps — excluding all 16 cataloged slots and capping WordPress <=15%.`**
