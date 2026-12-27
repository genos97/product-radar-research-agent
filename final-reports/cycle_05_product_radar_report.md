# Product Radar v3 — Cycle 05 Final Report

**Date:** 2026-12-26  
**Formula:** `Total_100 = 1.5*Dem + 1.5*Att + 1.5*Dist + 1.2*Wedge + 1.0*Sev + 1.0*Freq + 0.8*Conv + 0.5*Tech + 0.5*Price + 0.5*Time`  
**Funnel:** 11 mined candidates -> 7 killed in Phase 2 early gate/changelog checks (`C5-CAND-04`, `05`, `06`, `08`, `09`, `10`, `11`) -> 4 shortlisted -> 2 killed at P0 by independent Fatal Flaw Critic (`C5-CAND-02`, `C5-CAND-03`) -> **2 survivors (`>= 70/100`)**.

---

## Executive Scorecard

| Rank | ID | Concept | Verdict | Score / 100 | Confidence | Est. Year-1 SOM | Day-1 MoR Stack |
|---:|---|---|---|---:|---|---|---|
| **1** | **C5-CAND-01** | **Shopify Returns & RMA Flat-Rate BYO-Carrier Portal** | `INVESTIGATE FURTHER (Pre-Code Validation)` | **82.2** | `High` | `$263,736–$527,472 ARR` | Shopify App Store Billing (`0% <$1M`, `$49–$99/mo`) |
| **2** | **C5-CAND-07** | **Shopify-to-QBO/Xero Deterministic Zero-Drop Sync** | `INVESTIGATE FURTHER (Pre-Code Validation)` | **71.5** | `Medium-High` | `$210,000–$420,000 ARR` | Shopify Billing (`0% <$1M`) / Paddle (`$39–$89/mo`) |
| — | **C5-CAND-03** | Shopify Returns Default Opt-In Coverage & Tax Math | `REJECT (P0)` | `64.7` | `High` | `$0 (Killed P0)` | N/A |
| — | **C5-CAND-02** | Shopify Returns Label Cancellation-in-Transit & MCF Sync | `REJECT (P0)` | `61.0` | `Medium-High` | `$0 (Killed P0)` | N/A |

---

## Survivor 1: `C5-CAND-01` — Shopify Returns & RMA Flat-Rate BYO-Carrier Portal (**82.2 / 100**)

- **10x Wedge:** Flat-rate (`$49–$99/mo`) Shopify returns & exchange portal that lets brands plug in their own negotiated **Canada Post, Shippo, or EasyPost** accounts in `<3 min` with zero *Ship by Loop* carrier lock-in, zero per-return software markup, and carrier-scan-safe label protection—undercutting Loop's `$340+/mo` Returns Plan ([apps.shopify.com/loop-returns](https://apps.shopify.com/loop-returns), [loopreturns.com](https://www.loopreturns.com/)) by ~85%.
- **Score Breakdown:** `Dem=9`, `Att=8`, `Dist=8`, `Wedge=6.5`, `Sev=9`, `Freq=9`, `Conv=8`, `Tech=8`, `Price=9`, `Time=8` -> **`82.2 / 100` (`High` confidence)**.
- **Distribution & `<3 Min` Aha:**
  - **Pull:** Shopify App Store ASO (`loop returns alternative`, `byo carrier returns`, `canada post returns shopify`) + `7` high-intent Google Autocomplete queries for `"loop returns"`.
  - **Free-Tool Wedge:** Loop Pricing & Carrier Markup Savings Calculator (`/tools/loop-savings-calculator`).
  - **Onboarding:** 1-click Shopify OAuth -> Sandbox Carrier Mode / API key paste -> live RMA & exchange portal preview in `<3 min`.
- **Critic Risks & 7-Day Pre-Code Test:**
  - **Key P1 Risks:** Crowded `$19–$29/mo` Layer 2 apps (**Return Prime** `$19.99/mo` + BYO carrier at [apps.shopify.com/return-prime](https://apps.shopify.com/return-prime), **Rich Returns** `$19–$39/mo` at [apps.shopify.com/rich-returns](https://apps.shopify.com/rich-returns), **ParcelPanel/CWILL** `$29/mo` at [cwill.com/solutions/post-purchase/](https://www.cwill.com/solutions/post-purchase/)) plus Shopify's Dec 1, 2026 Customer Account API mandate ([help.shopify.com](https://help.shopify.com/en/)).
  - **7-Day Test:** Launch savings calculator + flat-rate `$49/mo` BYO-carrier pilot page; require `>= 10` qualified Shopify merchants (`>100` orders/mo) to commit before building the full label engine.

---

## Survivor 2: `C5-CAND-07` — Shopify-to-QBO/Xero Deterministic Zero-Drop Sync (**71.5 / 100**)

- **10x Wedge:** Idempotent, zero-drop Shopify-to-QBO/Xero order, line-item, tax, and refund sync at a flat **`$39–$89/mo`** with zero duplicate-sync quota burn and included tax-code mapping—eliminating **Synder's** transaction-quota/paywall traps (`$52–$275/mo`; [apps.shopify.com/synder](https://apps.shopify.com/synder)) and **Intuit Official QBO Connector's** missing-order/tax-override failures ([apps.shopify.com/quickbooks-online](https://apps.shopify.com/quickbooks-online)).
- **Score Breakdown:** `Dem=8`, `Att=4`, `Dist=6`, `Wedge=8.5`, `Sev=9`, `Freq=9`, `Conv=6`, `Tech=7`, `Price=8`, `Time=8` -> **`71.5 / 100` (`Medium-High` confidence)**.
- **Distribution & `<3 Min` Aha:**
  - **Pull:** Shopify, QuickBooks, and Xero App Store ASO + e-commerce bookkeeper/CPA communities.
  - **Free-Tool Wedge:** Read-only Shopify-to-QBO/Xero Payout & Order Drop CSV Reconciler (`/tools/shopify-payout-reconciler`).
- **Critic Risks & 7-Day Pre-Code Test:**
  - **Key P1 Risks:** `0` Google Autocomplete pull, `K ≈ 0` storefront virality (`Att=4`), `$21–$29/mo` entrenched summary-sync tools (**Link My Books** at [linkmybooks.com](https://linkmybooks.com/), **A2X** at [a2xaccounting.com](https://www.a2xaccounting.com/)), and high ledger-bug liability.
  - **7-Day Test:** Release free CSV Payout & Order Drop Reconciler on `r/Bookkeeping` and `r/shopify`; require `>= 15` real payout/QBO uploads showing dropped orders and `>= 5` beta commitments at `$39/mo`.

---

## P0 Critic Kills (Excluded from Master Catalog)

1. **`C5-CAND-03` (`REJECT (P0)`, `64.7/100`):** Redo's `$0/mo` core software ([apps.shopify.com/redo](https://apps.shopify.com/redo), [redo.com](https://redo.com/)) and Shopify Native Returns (`$0/mo`; [help.shopify.com](https://help.shopify.com/en/)) create an insurmountable `$0`-price anchor cliff; pass-through tax accounting is solved by a 5-minute QBO clearing liability account.
2. **`C5-CAND-02` (`REJECT (P0)`, `61.0/100`):** Negligible switching pull (`0` alternative autocomplete suggestions, `0.01x` HN YoY trend, `4.9★` ReturnGO at [apps.shopify.com/returngo](https://apps.shopify.com/returngo), [returngo.ai](https://returngo.ai/)), `<3 min` onboarding failure on Amazon SP-API/MCF setup, and narrow edge-case trigger.

---

## Verified Reference URLs (HTTP 200 Checked)
- [apps.shopify.com/loop-returns](https://apps.shopify.com/loop-returns) | [loopreturns.com](https://www.loopreturns.com/)
- [apps.shopify.com/return-prime](https://apps.shopify.com/return-prime) | [apps.shopify.com/rich-returns](https://apps.shopify.com/rich-returns) | [cwill.com/solutions/post-purchase/](https://www.cwill.com/solutions/post-purchase/)
- [apps.shopify.com/returngo](https://apps.shopify.com/returngo) | [returngo.ai](https://returngo.ai/)
- [apps.shopify.com/redo](https://apps.shopify.com/redo) | [redo.com](https://redo.com/)
- [apps.shopify.com/synder](https://apps.shopify.com/synder) | [apps.shopify.com/quickbooks-online](https://apps.shopify.com/quickbooks-online)
- [a2xaccounting.com](https://www.a2xaccounting.com/) | [linkmybooks.com](https://linkmybooks.com/)
- [shopify.dev/docs/apps/launch/billing](https://shopify.dev/docs/apps/launch/billing) | [help.shopify.com/en/](https://help.shopify.com/en/) | [paddle.com/pricing](https://www.paddle.com/pricing) | [polar.sh](https://polar.sh/)
