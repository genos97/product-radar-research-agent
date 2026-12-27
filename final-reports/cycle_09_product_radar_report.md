# Cycle 09 — Product Radar Final Report

**Date:** 2026-12-26  
**Pipeline:** Signal Mining → 5-Gate Early Kill (`7` killed pre-shortlist) → 3-Specialist Deep Dive (`4` shortlisted) → Independent Fatal Flaw Critic (`3` P0 kills, `1` survivor) → v2/v3 Scorecard & Catalog Sync

---

## 1. Executive Summary

Out of **11 Cycle 09 candidates** (`C9-CAND-01` through `C9-CAND-11`):
- **7 candidates** (`C9-CAND-02`, `C9-CAND-03`, `C9-CAND-05`, `C9-CAND-06`, `C9-CAND-09`, `C9-CAND-10`, `C9-CAND-11`) were killed early in [cycle_09_rejected.md](file:///c:/Users/vk7mm/Grind/startup-research/opportunities/rejected/cycle_09_rejected.md) via `verify_trends_and_killcheck.py` and the 5 Mandatory Hard Gates.
- **3 shortlisted candidates** (`C9-CAND-01`, `C9-CAND-04`, `C9-CAND-08`) were **killed (`REJECT (P0)`)** by the independent Fatal Flaw Critic in [cycle_09_critic_report.md](file:///c:/Users/vk7mm/Grind/startup-research/opportunities/shortlisted/cycle_09_critic_report.md) after live verification uncovered Paid-via-Atlassian user-tier billing conflicts + prior-cycle kill (`C9-CAND-04`), saturated backup incumbents + SOC2 trust wall + `K ≈ 0` (`C9-CAND-01`), and free WordPress.org VIES/PDF defaults + Store API patch + `<$5/mo` ceiling (`C9-CAND-08`).
- **1 survivor** (`C9-CAND-07`) passed without a P0 blocker and scored **`85.1 / 100`** (`INVESTIGATE FURTHER (Pre-Code Validation Required)`), qualifying for addition to the Master Product Catalog.

---

## 2. Cycle 09 Scorecard (v2/v3 Formula)

Formula: `1.5*Dem + 1.5*Att + 1.5*Dist + 1.2*Wedge + 1.0*Sev + 1.0*Freq + 0.8*Conv + 0.5*Tech + 0.5*Price + 0.5*Time`

| ID | Concept | Verdict | Score (/100) | Confidence | Year-1 SOM (ARR) | Day-1 MoR Stack |
| :--- | :--- | :--- | :---: | :--- | :--- | :--- |
| **`C9-CAND-07`** | **Shopify B2B Wholesale Pricing & Checkout Breakage** (`Shopify Functions >3 Tiers, Zero Liquid`) | `INVESTIGATE FURTHER (Pre-Code Validation Required)` | **85.1** | `High` | `$59.9k–$119.3k` | Shopify App Store (`0% <$1M + 2.9% proc.`) |
| `C9-CAND-04` | Jira Issue/PDF/Excel Export Hard Caps & Broken Cloud Renderers | `REJECT (P0)` | `—` | `High` | `$33.7k–$67.4k` | Atlassian Marketplace (`0% <$1M Forge`) |
| `C9-CAND-01` | Jira Cloud Backup Silent Permission Gaps & Unrecoverable Deletions | `REJECT (P0)` | `—` | `Medium-High` | `$17.6k–$52.9k` | Atlassian Marketplace (`0% <$1M Forge`) |
| `C9-CAND-08` | WooCommerce EU VAT Store API Miscalculation & PDF Suite Bloat | `REJECT (P0)` | `—` | `Medium-High` | `$8.4k–$16.8k` | Paddle (`5% + $0.50`) / Polar.sh |

### `C9-CAND-07` Criterion Breakdown
- **Demand (`15%`):** `8.5` (`+12.75`) — Verified 1★ checkout-mismatch complaints on *Wholesale Pricing Discount* (`760+` reviews, `https://apps.shopify.com/wholesale-pricing-discount/reviews?ratings%5B%5D=1`), *SparkLayer* (`$49+/mo`, `https://www.sparklayer.io/`), and Shopify's 3-catalog non-Plus cap vs `$2,300/mo` Shopify Plus.
- **Crowd Attention (`15%`):** `8.0` (`+12.00`) — Clear 15s silent before/after demo showing Liquid checkout mismatch vs live Shopify Functions wholesale tier update + shareable wholesale signup portal (`K > 0`).
- **Pull Distribution (`15%`):** `9.0` (`+13.50`) — `7` Google Autocomplete hits on `shopify wholesale`, rising HN velocity on `wholesale pricing discount` (`1.33x` YoY), Shopify App Store ASO, and free Wholesale Margin & Break-Even Calculator wedge.
- **10x Wedge (`12%`):** `8.0` (`+9.60`) — Native **Shopify Functions** (`https://shopify.dev/docs/api/functions`) with zero theme-Liquid edits, zero draft-order redirects, and `>3` price lists at `$29/mo` flat.
- **Severity (`10%`):** `8.5` (`+8.50`) — Storefront-to-checkout price mismatches and lost Shop Pay directly break B2B conversions.
- **Frequency / Retention (`10%`):** `9.0` (`+9.00`) — Ongoing B2B reorders, seasonal price-list updates, and customer-tag tiers eliminate the 6-month churn cliff.
- **Self-Serve Conversion (`8%`):** `9.0` (`+7.20`) — `<3 min` Shopify App Store OAuth + tag rule creation + live checkout preview without touching theme files.
- **Technical Feasibility (`5%`):** `8.0` (`+4.00`) — ~93.0% gross margin; Shopify Functions execute at Shopify's edge with lightweight Postgres/webhook backend.
- **Pricing & MoR (`5%`):** `9.0` (`+4.50`) — `$29–$59/mo` via native Shopify App Store Billing (`0%` rev share on first `$1M`, `https://shopify.dev/docs/apps/launch/billing`).
- **Timing (`5%`):** `8.0` (`+4.00`) — Shopify Functions maturity (up to 25 active discount functions) vs legacy Liquid-hacking incumbents.

---

## 3. P0 Rejections Summary

1. **`C9-CAND-04` (Jira Issue/PDF/Excel Exporter) — `REJECT (P0)`:** Paid-via-Atlassian enforces host user-tier brackets (contradicting "zero per-seat tax"), Forge (`https://developer.atlassian.com/platform/forge/`) cannot run headless Chromium (destroying margins on flat-rate 1,000-user exports), `0` Google Autocomplete hits, `~7,750` entrenched incumbent installs (`https://www.midori-global.com/`, `https://marketplace.atlassian.com/apps/5167/com.midori.jira.plugin.pdfview?tab=reviews`, `https://marketplace.atlassian.com/apps/891368/com.xpandit.plugins.jiraxporter?tab=reviews`), and already killed in `tested_topics_memory.json`.
2. **`C9-CAND-01` (Jira Cloud Backup Permission Gaps) — `REJECT (P0)`:** *Rewind Backups* (`4.8★`, `https://marketplace.atlassian.com/apps/1226389/rewind-backups?tab=reviews`) and *ProBackup* (`https://probackup.io/`, `$2.80/mo` for 10 users) already provide granular item-level recovery; invisible cron backups have `4/10` crowd attention (`K ≈ 0`), and full-instance OAuth scopes face a SOC2 Type II trust wall.
3. **`C9-CAND-08` (WooCommerce EU VAT Store API & PDF) — `REJECT (P0)`:** Free *EU/UK VAT Manager for WooCommerce* (`https://wordpress.org/plugins/eu-vat-for-woocommerce/`) + free *PDF Invoices & Packing Slips* (`https://wordpress.org/plugins/woocommerce-pdf-invoices-packing-slips/`) solve VIES + PDFs at `$0`; *WP Overnight* (`https://wpovernight.com/`) already patched the Store API guest-checkout bug (`https://wordpress.org/support/topic/incorrect-vat-calculation-for-guest-checkout-via-woocommerce-store-api/`); `$39/yr` (`$3.25/mo`) breaches the `<$5/mo` ceiling (`$8.4k–$16.8k` SOM).

---

## 4. Recommended 7-Day Pre-Code Validation for `C9-CAND-07`

1. Ship the free **Shopify Wholesale Margin & Tiered Break-Even Calculator** (`/tools/shopify-wholesale-margin-calculator`).
2. Embed a **`$29/mo` Flat-Tier Shopify Functions Wholesale (`>3` Price Lists, Zero Liquid Edits)** early-access waitlist CTA.
3. **Pass Threshold:** `>= 40` non-Plus merchants run a calculation and `>= 8` commit `$29/mo` early-access installs within 7 days.
