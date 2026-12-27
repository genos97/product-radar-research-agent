# Cycle 12 Product Radar Report (`Product Radar v3`)

**Date:** 2026-12-26  
**Scope:** Independent Fatal Flaw teardown and v2/v3 scoring of Cycle 12 shortlisted candidates (`C12-CAND-01`, `C12-CAND-09`).  
**Catalog Qualification:** **0 candidates** met the `>=70/100` threshold and non-REJECT bar for `master_product_catalog`.

---

## Executive Summary & Scorecard

| ID | Concept | Verdict | Score (/100) | Confidence | Est. Y1 SOM ARR | Day-1 MoR Stack | Catalog Status |
|---|---|---|---:|---|---|---|---|
| **C12-CAND-09** | Xero Multi-Entity Consolidation Latency & Accuracy (`Syft / Joiin / Fathom`) | `INVESTIGATE FURTHER (Pre-Code Validation Required)` | **57.6** | `High` | `$180k–$360k` | Paddle (`5% + $0.50`) | **Excluded (`<70`)** |
| **C12-CAND-01** | Shopify Subscriptions Rev-Share & Contract Lock-In (`Recharge`) | `REJECT (P0)` | **0.0** | `High` | `$0` | Shopify App Store Billing | **Killed (`P0`)** |

---

## 1. `C12-CAND-01` — Shopify Subscriptions Rev-Share & Contract Lock-In (`REJECT (P0)`)

### Why It Was Killed
1. **P0 — Incumbent Already Shipped It Cheaper/Free:** **Appstle Subscriptions** ([apps.shopify.com/subscriptions-by-appstle](https://apps.shopify.com/subscriptions-by-appstle), [appstle.com](https://www.appstle.com/)) already offers **0% transaction fees** across all tiers (`$0–$100/mo`, `9,000+` ~5.0★ reviews), **complimentary white-glove Recharge migration**, build-a-box, and retention flows. **Seal Subscriptions** ([apps.shopify.com/seal-subscriptions](https://apps.shopify.com/seal-subscriptions)) likewise offers `0%` tx fees (`$0–$199/mo`, `3,200+` ~4.9★ reviews).
2. **P0 — Native Platform Parity:** Native **Shopify Subscriptions** ([apps.shopify.com/shopify-subscriptions](https://apps.shopify.com/shopify-subscriptions)) is `$0/mo` (`0%` tx fee) and **already supports anchor-date billing** alongside skip/pause/cancel customer portals—disproving the dossier's claim that anchor-date billing was missing.
3. **P0 — `<3 Min` Self-Serve Token Migration Impossible:** PCI/gateway vault rules prevent exporting raw PANs or payment tokens from Recharge ([apps.shopify.com/subscription-payments](https://apps.shopify.com/subscription-payments)) via a read-only API key. Same-gateway token migration requires processor coordination or Shopify Plus PAN migration, plus phased cohort cutovers.

---

## 2. `C12-CAND-09` — Xero Multi-Entity Consolidation (`57.6 / 100` — Below Catalog Bar)

### Scoring Breakdown (`Total_100 = 1.5*Dem + 1.5*Att + 1.5*Dist + 1.2*Wedge + 1.0*Sev + 1.0*Freq + 0.8*Conv + 0.5*Tech + 0.5*Price + 0.5*Time`)

| Criterion | Weight | Raw (0–10) | Weighted | Rationale |
|---|---:|---:|---:|---|
| **Demand (`Dem`)** | `1.5` | `6` | `9.0` | `4.92M` Xero orgs with real multi-entity spend (`$59–$450/mo` Fathom), but narrower `AC=5` search pull. |
| **Attention (`Att`)** | `1.5` | `5` | `7.5` | Financial consolidation tables have modest silent-demo drama; closed board-pack sharing (`K ≈ 0`). |
| **Distribution (`Dist`)** | `1.5` | `5` | `7.5` | `0` Google Autocomplete hits on `"xero consolidation"`; `"joiin"` queries carry noise; strong incumbents in Xero App Store. |
| **10x Wedge (`Wedge`)** | `1.2` | `4` | `4.8` | **Joiin** ([apps.xero.com/us/app/joiin](https://apps.xero.com/us/app/joiin), 4.7–4.8★) already ships flat-rate (`$28–$45/mo`), Account+Contact eliminations, API/Zapier, and a **native MCP server**—undercutting a `$79–$149/mo` newcomer. |
| **Severity (`Sev`)** | `1.0` | `7` | `7.0` | Month-end close delays, intercompany mismatches, and Xero's 2026 multi-org discount removal create real TCO pain. |
| **Frequency (`Freq`)** | `1.0` | `8` | `8.0` | Recurring monthly/quarterly close + weekly cash rollups; no fix-once churn cliff. |
| **Conversion (`Conv`)** | `0.8` | `6` | `4.8` | Xero OAuth is fast, but real-world Chart of Accounts mapping and tie-out verification take longer than `<3 min`. |
| **Tech Feasibility (`Tech`)** | `0.5` | `4` | `2.0` | Xero's March 2026 API pricing ([developer.xero.com](https://developer.xero.com/)) locks **Journals** & **Bulk Connections** behind the **`~AUD $1,445/mo` Advanced tier** + security assessment, plus strict AI training bans. |
| **Pricing / MoR (`Price`)** | `0.5` | `6` | `3.0` | **Paddle** ([paddle.com/pricing](https://www.paddle.com/pricing), `5% + $0.50`) or **Polar.sh** ([polar.sh](https://polar.sh/)) works cleanly after XASS retirement, but Joiin anchors the category at `$28–$45/mo`. |
| **Timing (`Time`)** | `0.5` | `8` | `4.0` | Xero's 2026 multi-org discount removal, Syft acquisition/bundling ([syftanalytics.com](https://www.syftanalytics.com/), [apps.xero.com/us/app/syft](https://apps.xero.com/us/app/syft)), and March 2026 API/egress shift. |
| **Total** | | | **57.6** | **Below 70/100 catalog threshold.** |

### Pre-Code Validation Next Step (If Pursued)
Run a 7-day concierge test in `r/xero` and fractional CFO groups offering a Trial Balance CSV intercompany mismatch auditor + `$79/mo` pre-order. Only build if `>=5` active **Joiin** or **Syft** users pay `$79` upfront for elimination accuracy/speed that Joiin lacks.

---

## Verified Reference URLs (HTTP 200 Checked)
- [apps.shopify.com/subscriptions-by-appstle](https://apps.shopify.com/subscriptions-by-appstle) (`200 OK`)
- [www.appstle.com](https://www.appstle.com/) (`200 OK`)
- [apps.shopify.com/seal-subscriptions](https://apps.shopify.com/seal-subscriptions) (`200 OK`)
- [apps.shopify.com/shopify-subscriptions](https://apps.shopify.com/shopify-subscriptions) (`200 OK`)
- [apps.shopify.com/subscription-payments](https://apps.shopify.com/subscription-payments) (`200 OK`)
- [shopify.dev/docs/apps/launch/billing](https://shopify.dev/docs/apps/launch/billing) (`200 OK`)
- [apps.xero.com/us/app/joiin](https://apps.xero.com/us/app/joiin) (`200 OK`)
- [apps.xero.com/us/app/syft](https://apps.xero.com/us/app/syft) (`200 OK`)
- [www.syftanalytics.com](https://www.syftanalytics.com/) (`200 OK`)
- [www.fathomhq.com](https://www.fathomhq.com/) (`200 OK`)
- [developer.xero.com](https://developer.xero.com/) (`200 OK`)
- [www.paddle.com/pricing](https://www.paddle.com/pricing) (`200 OK`)
- [polar.sh](https://polar.sh/) (`200 OK`)
