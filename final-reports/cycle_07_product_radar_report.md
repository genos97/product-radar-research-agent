# Cycle 07 — Product Radar Final Report

**Date:** 2026-12-26  
**Pipeline:** Signal Mining → 5-Gate Early Kill (`8` killed pre-shortlist) → 3-Specialist Deep Dive (`4` shortlisted) → Independent Fatal Flaw Critic (`3` P0 kills, `1` survivor) → v2/v3 Scorecard & Catalog Sync

---

## 1. Executive Summary

Out of **12 Cycle 07 candidates** (`C7-CAND-01` through `C7-CAND-12`):
- **8 candidates** (`C7-CAND-04`–`C7-CAND-06`, `C7-CAND-08`–`C7-CAND-12`) were killed early in [cycle_07_rejected.md](file:///c:/Users/vk7mm/Grind/startup-research/opportunities/rejected/cycle_07_rejected.md) via `verify_trends_and_killcheck.py` and the 5 Mandatory Hard Gates.
- **3 shortlisted candidates** (`C7-CAND-01`, `C7-CAND-03`, `C7-CAND-07`) were **killed (`REJECT (P0)`)** by the independent Fatal Flaw Critic in [cycle_07_critic_report.md](file:///c:/Users/vk7mm/Grind/startup-research/opportunities/shortlisted/cycle_07_critic_report.md) after live verification uncovered preempted Layer 2 competitors (`DataEase`, `Altera`, `WP Ultimate CSV Importer`, `Pressmark`), Forge timeout constraints, and high one-off migration churn.
- **1 survivor** (`C7-CAND-02`) passed without a P0 blocker and scored **`71.3 / 100`** (`INVESTIGATE FURTHER (Pre-Code Validation Required)`), qualifying for addition to the Master Product Catalog.

---

## 2. Cycle 07 Scorecard (v2/v3 Formula)

Formula: `1.5*Dem + 1.5*Att + 1.5*Dist + 1.2*Wedge + 1.0*Sev + 1.0*Freq + 0.8*Conv + 0.5*Tech + 0.5*Price + 0.5*Time`

| ID | Concept | Verdict | Score (/100) | Confidence | Year-1 SOM (ARR) | Day-1 MoR Stack |
| :--- | :--- | :--- | :---: | :--- | :--- | :--- |
| **`C7-CAND-02`** | **Shopify Supplier & POS Inventory Sync** (`Dry-Run + Rollback`) | `INVESTIGATE FURTHER (Pre-Code Validation Required)` | **71.3** | `Medium` | `$117.6k–$234.4k` | Shopify App Store (`0% <$1M + 2.9% proc.`) |
| `C7-CAND-01` | Shopify Bulk CSV/Metafield Ops (`Matrixify` wedge) | `REJECT (P0)` | `—` | `Medium-High` | `$107.6k–$217.6k` | Shopify App Store (`0% <$1M`) |
| `C7-CAND-07` | Atlassian Forge PDF/Word Exporter (`Better PDF`/`Xporter` wedge) | `REJECT (P0)` | `—` | `High` | `$79.8k–$157.5k` | Atlassian Forge (`0% <$1M`) |
| `C7-CAND-03` | WordPress Woo/ACF CSV/XML Exporter (`WP All Import` wedge) | `REJECT (P0)` | `—` | `High` | `$41.7k–$83.3k` | Paddle / Polar.sh / Dodo |

### `C7-CAND-02` Criterion Breakdown
- **Demand (`15%`):** `8.0` (`+12.0`) — Stock Sync (`950+` reviews, `4.7★`, `https://apps.shopify.com/stock-sync`), Trunk (`$35–$89/mo`, `https://trunkinventory.com/`), Inventory Source (`https://www.inventorysource.com/`), and rising HN velocity (`2.6x–3.0x` YoY).
- **Crowd Attention (`15%`):** `5.0` (`+7.5`) — Backend cron sync has low visual drama unless anchored on the interactive dry-run diff table.
- **Pull Distribution (`15%`):** `6.0` (`+9.0`) — Shopify App Store ASO + forums, tempered by `0` Google Autocomplete switching queries.
- **10x Wedge (`12%`):** `6.0` (`+7.2`) — Mandatory deterministic dry-run diff + strict tag exclusion + 1-click rollback + Square POS & supplier feed unification (no price wedge vs Stock Sync's `$5–$10/mo` entry at `https://www.stock-sync.com/pricing`).
- **Severity (`10%`):** `8.5` (`+8.5`) — Overselling and silent catalog wipeouts cause direct revenue loss.
- **Frequency / Retention (`10%`):** `9.0` (`+9.0`) — Continuous hourly/daily sync; zero 6-month churn cliff.
- **Self-Serve Conversion (`8%`):** `7.0` (`+5.6`) — 1-click Shopify OAuth + Square POS/CSV feed + `<3 min` dry-run diff preview.
- **Technical Feasibility (`5%`):** `7.5` (`+3.75`) — ~89.1% gross margin; requires careful two-way webhook/race-condition handling.
- **Pricing & MoR (`5%`):** `9.5` (`+4.75`) — `$25–$59/mo` via native Shopify App Store Billing (`0%` rev share on first `$1M`, `https://shopify.dev/docs/apps/launch/billing`).
- **Timing (`5%`):** `8.0` (`+4.0`) — Rising HN velocity (`2.6x–3.0x` YoY) and persistent lack of native free Shopify-Square POS sync.

---

## 3. P0 Rejections Summary

1. **`C7-CAND-01` (Matrixify Wedge) — `REJECT (P0)`:** Preempted by **DataEase** (`https://dataease.app/`, `$9/mo` flat unlimited items, Matrixify-compatible CSVs, Metafields/Metaobjects + AI Export Assistant) and **Altera** (`https://getaltera.com/`), plus Shopify's free native Store Importer and high 1–4 week migration churn.
2. **`C7-CAND-03` (WP All Import Wedge) — `REJECT (P0)`:** Saturated Layer 2 where **WP Ultimate CSV Importer** (`https://www.smackcoders.com/`) already offers WooCommerce + ACF + chunking + rollback on lifetime pricing (`$199–$299` vs WP All Import's `$169–$299/yr` at `https://wpallimport.com/pricing/`), alongside **WebToffee** (`https://www.webtoffee.com/`). Sub-scale Year-1 SOM (`$41.7k–$83.3k`) and high PHP hosting support drag.
3. **`C7-CAND-07` (Better PDF / Xporter Wedge) — `REJECT (P0)`:** Exact Forge-native, zero-egress PDF/Word/Excel + 1/3rd-price wedge is already preempted by **Pressmark** (`https://pressmarkhq.com/`, `$1.15/user/mo` vs Midori's `$3.49/user/mo` at `https://www.midori-global.com/`), while Atlassian Forge (`https://developer.atlassian.com/platform/forge/`) enforces a 25s UI timeout and 180s outbound request limit.

---

## 4. Recommended 7-Day Pre-Code Validation for `C7-CAND-02`

Before writing production sync infrastructure, validate willingness to pay and switching pull:
1. Ship the free **Shopify Supplier & Square SKU Diff Checker** (`/tools/sku-diff-checker`) as a static/client-side CSV diff tool.
2. Embed a `$25/mo` pre-order / design-partner CTA for **Zero-Oversell Square POS + Supplier Sync (with Mandatory Dry-Run & 1-Click Rollback)**.
3. **Pass Threshold:** `>= 50` merchants run a live CSV diff and `>= 10` commit `$25/mo` pre-order/design-partner installs within 7 days.
