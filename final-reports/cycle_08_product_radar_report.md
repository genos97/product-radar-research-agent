# Cycle 08 — Product Radar Final Report

**Date:** 2026-12-26  
**Pipeline:** Signal Mining → 5-Gate Early Kill (`8` killed pre-shortlist) → 3-Specialist Deep Dive (`4` shortlisted) → Independent Fatal Flaw Critic (`3` P0 kills, `1` survivor) → v2/v3 Scorecard & Catalog Sync

---

## 1. Executive Summary

Out of **12 Cycle 08 candidates** (`C8-CAND-01` through `C8-CAND-12`):
- **8 candidates** (`C8-CAND-01`, `C8-CAND-02`, `C8-CAND-04`, `C8-CAND-07`, `C8-CAND-08`, `C8-CAND-09`, `C8-CAND-11`, `C8-CAND-12`) were killed early in [cycle_08_rejected.md](file:///c:/Users/vk7mm/Grind/startup-research/opportunities/rejected/cycle_08_rejected.md) via `verify_trends_and_killcheck.py` and the 5 Mandatory Hard Gates.
- **3 shortlisted candidates** (`C8-CAND-03`, `C8-CAND-06`, `C8-CAND-10`) were **killed (`REJECT (P0)`)** by the independent Fatal Flaw Critic in [cycle_08_critic_report.md](file:///c:/Users/vk7mm/Grind/startup-research/opportunities/shortlisted/cycle_08_critic_report.md) after live verification uncovered native ShipHero Automation Rules/Operator Holds, `Sumtracker` (`$59/mo` BOMs) + `Prediko` (`$49/mo`, `4.9★`), and `Link My Books` (`$21/mo`) + `A2X` (`$29/mo`, `4.9★`) + `$0` native QBO/Xero connectors.
- **1 survivor** (`C8-CAND-05`) passed without a P0 blocker and scored **`81.9 / 100`** (`INVESTIGATE FURTHER (Pre-Code Validation Required)`), qualifying for addition to the Master Product Catalog (absorbing `C8-CAND-06`'s `$0/backorder` positioning as a tier differentiator).

---

## 2. Cycle 08 Scorecard (v2/v3 Formula)

Formula: `1.5*Dem + 1.5*Att + 1.5*Dist + 1.2*Wedge + 1.0*Sev + 1.0*Freq + 0.8*Conv + 0.5*Tech + 0.5*Price + 0.5*Time`

| ID | Concept | Verdict | Score (/100) | Confidence | Year-1 SOM (ARR) | Day-1 MoR Stack |
| :--- | :--- | :--- | :---: | :--- | :--- | :--- |
| **`C8-CAND-05`** | **Post-Sage Inventory Forecasting & Stocky Sunset Replacement** (`Flat-Tier + $0/Backorder`) | `INVESTIGATE FURTHER (Pre-Code Validation Required)` | **81.9** | `High` | `$98.4k–$196.8k` | Shopify App Store (`0% <$1M + 2.9% proc.`) |
| `C8-CAND-03` | 3PL/WMS Order Guardrail & Sync Firewall (`ShipHero` wedge) | `REJECT (P0)` | `—` | `Medium-High` | `$36.8k–$73.6k` | Shopify App Store (`0% <$1M`) |
| `C8-CAND-06` | Zero-Backorder-Tax & BOM/Bundle Forecasting (`Fabrikatör` wedge) | `REJECT (P0)` | `—` | `Medium-High` | `$58.0k–$115.1k` | Shopify App Store (`0% <$1M`) |
| `C8-CAND-10` | QBO/Synder/A2X Payout & Tax-Code Ledger Sync | `REJECT (P0)` | `—` | `High` | `$122.1k–$244.3k` | Shopify App Store (`0% <$1M`) |

### `C8-CAND-05` Criterion Breakdown
- **Demand (`15%`):** `8.5` (`+12.75`) — Verified **Stocky** Aug 31, 2026 sunset (`https://apps.shopify.com/stocky`), **Inventory Planner by Sage** `$120–$250+/mo` quote-only pricing backlash (`https://apps.shopify.com/inventory-planner/reviews?ratings%5B%5D=1`), and active spend on **Prediko** (`271` reviews, `4.9★`, `https://apps.shopify.com/prediko`) & **Fabrikatör** (`113` reviews, `4.8★`, `https://apps.shopify.com/fabrikator`).
- **Crowd Attention (`15%`):** `7.0` (`+10.50`) — Clear 15s Stocky-sunset/Sage-price-hike before/after PO demo, tempered by declining HN velocity (`0.50x` YoY).
- **Pull Distribution (`15%`):** `8.5` (`+12.75`) — Strong Shopify App Store ASO pull (`stocky alternative`, `inventory planner alternative`, `6` Google Autocomplete queries) + free Stockout & Dead-Stock Cash Calculator wedge.
- **10x Wedge (`12%`):** `8.0` (`+9.60`) — Flat-tier (`$49–$99/mo`, zero GMV ladder, `$0/backorder`) + 1-click Stocky CSV/PO migration vs Sage's `$245+/mo` floor and Prediko/Fabrikatör GMV/backorder escalators.
- **Severity (`10%`):** `8.0` (`+8.00`) — Stockouts and cash-locked overstock directly hit DTC working capital.
- **Frequency / Retention (`10%`):** `8.5` (`+8.50`) — Weekly PO replenishment runs and daily low-stock alerts; zero 6-month churn cliff.
- **Self-Serve Conversion (`8%`):** `8.5` (`+6.80`) — 1-click Shopify OAuth + ~45s 12-month sales velocity ingestion → live draft PO in `<3 min`.
- **Technical Feasibility (`5%`):** `7.5` (`+3.75`) — ~92.0% gross margin; CPU-bound statistical/time-series forecasting with zero heavy LLM COGS.
- **Pricing & MoR (`5%`):** `9.0` (`+4.50`) — `$49–$99/mo` via native Shopify App Store Billing (`0%` rev share on first `$1M`, `https://shopify.dev/docs/apps/launch/billing`).
- **Timing (`5%`):** `9.5` (`+4.75`) — Forced migration window created by Shopify's **August 31, 2026** Stocky sunset (`https://www.shopify.com/pos/pricing`) + Sage post-acquisition price hikes.

---

## 3. P0 Rejections Summary

1. **`C8-CAND-03` (ShipHero Order Firewall) — `REJECT (P0)`:** ShipHero (`https://apps.shopify.com/shiphero`, `https://www.shiphero.com/pricing`) connects natively to Shopify via its own app/webhooks, making an external "webhook proxy" impossible without replacing ShipHero's connector; ShipHero already ships native Automation Rules, Operator Holds, Warehouse Locks, and Non-US MWA routing, and distribution scored `13/30` (`K ≈ 0`).
2. **`C8-CAND-06` (Fabrikatör/Prediko BOM & Backorder Wedge) — `REJECT (P0)`:** **Sumtracker** (`https://www.sumtracker.com/`, `$59/mo`) already handles Shopify bundle/raw-material BOM deductions and **Prediko** (`https://www.prediko.io/pricing`, `$49/mo`, `4.9★`) covers forecasting. Declining HN velocity (`0.39x–0.67x` YoY) and `1–2` autocomplete queries leave insufficient standalone pull; fold `$0/backorder` into `C8-CAND-05`.
3. **`C8-CAND-10` (QBO/Synder/A2X Ledger Sync) — `REJECT (P0)`:** **Link My Books** (`https://linkmybooks.com/`, `$21/mo`), **A2X** (`https://www.a2xaccounting.com/pricing`, `$29/mo`, `4.9★`), and `$0` native **Shopify Connector by QuickBooks** (`https://apps.shopify.com/quickbooks-online`) + Xero/Amaka connectors already saturate the low-price wedge, and `C5-CAND-07` is already in the Master Catalog.

---

## 4. Recommended 7-Day Pre-Code Validation for `C8-CAND-05`

1. Ship the free **Shopify Stockout & Dead-Stock Cash Calculator** (`/tools/shopify-stockout-calculator`) with 1-click Stocky CSV import preview.
2. Embed a **`$49/mo` Flat-Tier (Zero GMV Tax, `$0/Backorder`) Stocky Refugee Early-Access** pre-order CTA.
3. **Pass Threshold:** `>= 50` merchants run a live CSV calculation and `>= 10` commit `$49/mo` pre-order/design-partner installs within 7 days.
