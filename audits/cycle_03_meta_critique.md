# Independent Meta-Self-Critique of Cycle 3 (`cycle_03_meta_critique.md`)

**Reviewer Mindset:** Cold, fresh-eyes audit treating Cycle 3 as an external contractor's submission. Zero attachment to prior effort.

## 1. Locked Scalar Evaluation (`evaluate_cycle_metrics.py` + `autoresearch_results.tsv`)

| Metric | Cycle 2 (Baseline) | Cycle 3 | Delta |
|---|---:|---:|---:|
| `total_signals` | 158 | 64 | -94 (-59.5%) |
| `clean_buyer_complaint_pct` | 45.6% | 98.4% | +52.8 pp |
| `distinct_sources` | 5 | 5 | 0 |
| `candidates_screened` | 12 | 12 | 0 |
| `gate_pass_count` | 4 | 4 | 0 |
| `critic_survivors` | 1 | 3 | +2 |
| `top_score_100` | 80.1 | 84.3 | +4.2 |
| `catalog_total` | 1 | 4 | +3 |
| `ratchet_status` | `BASELINE` | `IMPROVED` | — |

While the top-line ratchet improved (`clean_buyer_complaint_pct = 98.4%`, `critic_survivors = 3`, `top_score_100 = 84.3`), inspecting the raw CSV, early rejections, and scorecard exposes **4 structural defects** that wasted 75% of screened candidates (9/12 killed).

---

## 2. Measured Defects in Cycle 3

| # | Defect | Measured Evidence | Impact on Output Quality |
|---|---|---|---|
| 1 | **#1 Bottleneck — 66.7% Phase-2 Kill Rate from Freemium WordPress & Confluence Parity** | 8 of 12 candidates died in Phase 2 (`cycle_03_rejected.md`) + 1 P0 kill in Phase 3 (`C3-CAND-08`) = **9/12 (75%) dead**. Specifically, **5 of 6 WordPress-derived candidates (`C3-CAND-08` to `C3-CAND-12`) were killed** because `wordpress_reviews_rss` mined massive 1M–10M+ install freemium plugins (`Elementor`, `Yoast SEO`, `Jetpack`, `WPForms`, `Site Kit`, `Complianz`, `Easy Digital Downloads`) where $0 free alternatives (`Forminator`, `Fluent Forms`, `Rank Math`, `Simply Static`, `Product Feed PRO`) trigger Gate B immediately. | Nearly half of all mined signals (`30/64 = 46.9%` WordPress RSS) yielded only 1 survivor (`C3-CAND-07`), burning screening and critic cycles on $0-parity ecosystems. |
| 2 | **Severe 2-Source Concentration (87.5%) & Missing High-WTP Storefronts** | Out of 64 signals, `atlassian_marketplace_paid` (26 rows, 40.6%) + `wordpress_reviews_rss` (30 rows, 46.9%) account for **56/64 (87.5%)**. `hacker_news` has 5 rows, `google_play_reviews` has 3 rows, and `mozilla_amo_reviews` has **1 row** (`C3-SIG-017`). **0 rows** came from Shopify App Store (despite being listed in `mine_b2b_ecosystems.py` docstring), Chrome Web Store, G2/Capterra, or GitHub Issues. | Narrow ecosystem coverage; `distinct_sources = 5` is inflated by 1-row/3-row token inclusions rather than deep multi-source corroboration. |
| 3 | **Stale 2022–2024 Reviews & Non-Complaint Leakage (`cycle_03_signals.csv`)** | **1 webinar promo** leaked in (`C3-SIG-023`: *"XWiki and OpenProject are hosting a webinar..."*), accounting for the 1.6% non-complaint gap. **8 WordPress/Atlassian rows (12.5%)** are stale 2022–2024 reviews (`C3-SIG-028`, `029`, `030`, `043`, `047`, `049`, `050`, `051` — up to 4.7 years old, e.g. `2022-03-10`). Several Atlassian rows (`C3-SIG-002`, `004`) are feature how-to questions rather than acute churn/WTP pain. | Old bugs may already be patched; non-complaints and support questions dilute true switching-spend signal density. |
| 4 | **HN-Biased Demand Verification (`verify_trends_and_killcheck.py`)** | `verify_trends_and_killcheck.py` relies on Google Autocomplete + HN Algolia `nbHits`, which returned `0` suggestions / `flat_zero` for most WordPress/Atlassian B2B workflows (`C3-CAND-05`, `08`, `09`, `12`). It does not automatically check paid marketplace competitors' pricing tiers or G2/Shopify review velocity. | False negatives on non-HN B2B buyers (Shopify/WooCommerce merchants, Jira QA/PM admins) and late detection of cheap $8–$10/mo incumbents (e.g., `C3-CAND-08` surviving to Phase 3 before P0 kill). |

---

## 3. New Open-Source Resources Discovered (for Cycle 4)

1. **`omkarcloud/shopify-reviews-scraper`** (`https://github.com/omkarcloud/shopify-reviews-scraper`) & **`usernam3/shopify-app-store-scraper`** (`https://github.com/usernam3/shopify-app-store-scraper`)
   - **Solves:** #1 Bottleneck (WordPress $0-freemium waste & 0 Shopify App Store rows). Extracts 1–3★ paid B2B Shopify merchant reviews and app pricing tiers cleanly into JSON, shifting mining toward merchants with proven recurring SaaS spend ($19–$299/mo apps).
2. **`omkarcloud/g2-scraper`** (`https://github.com/omkarcloud/g2-scraper`) & **`utkarshsinghlaw/saas-and-ecommerce-skills` (`saas-market-research` `SKILL.md`)** (`https://github.com/utkarshsinghlaw/saas-and-ecommerce-skills`)
   - **Solves:** Competitor/Gate-B pre-filtering and HN-only verification bias. Extracts structured G2 3★ review gaps, pricing tiers, and feature matrices before Phase 2/3 so $0/cheap incumbents are caught upstream.

---

## 4. Concrete Upgrades to Apply Before Cycle 4

1. **Enforce Recency & Freemium-Bloat Filters in `mine_b2b_ecosystems.py`:**
   - Add a `--max-age-days 540` (18-month) cutoff on review `date` parsing across `mine_atlassian`, WordPress RSS, and AMO so 2022–2024 stale reviews (`C3-SIG-049`–`051`, etc.) are dropped at ingestion.
   - Add a `BANNED_FREEMIUM_WP_SLUGS` / `max_installs_cap` filter (or require paid-tier/WooCommerce-transactional tags) to skip 1M–10M+ horizontal freemium WordPress plugins (`elementor`, `wordpress-seo`, `jetpack`, `wpforms-lite`, `google-site-kit`, `complianz-gdpr`) where Gate B kills 83% of concepts.
2. **Wire Direct Shopify App Store 1–2★ Review Mining in `mine_b2b_ecosystems.py`:**
   - Complete the Shopify App Store miner (currently stubbed/0 rows in Cycle 3) using server-rendered `ratings[]=1&ratings[]=2` review pages (or `omkarcloud/shopify-reviews-scraper` pattern) targeting paid B2B merchant workflows (B2B wholesale, ERP/accounting sync, returns/chargebacks, multi-location inventory).
3. **Filter Marketing/Webinar Noise in `mine_switching_and_spend.py`:**
   - Reject HN items containing promotional/event patterns (`webinar`, `join us`, `hosting a`, `register now`, `Show HN`) so rows like `C3-SIG-023` never enter `cycle_04_signals.csv`.
4. **Upgrade `verify_trends_and_killcheck.py` with Marketplace/G2 Competitor Pricing Check:**
   - Add a `--competitor-urls` pricing/plan parser (and WordPress/Atlassian/Shopify `cost=free` parity check) so Gate B ($0 free alternatives) is flagged deterministically *before* candidates enter Phase 2/3.

---

## 5. Highest-Yield `next_cycle_focus` for Cycle 4

**Shopify App Store Paid B2B Merchant Workflows & Chrome/VS Code Paid Developer/Ops Extensions** — specifically targeting **$29–$199/mo Shopify B2B/ops apps** (chargeback/dispute automation, B2B wholesale invoicing/NET terms, multi-warehouse/ERP sync) and **paid Chrome/Atlassian workflow gaps** with zero $0-freemium WordPress bloat.
