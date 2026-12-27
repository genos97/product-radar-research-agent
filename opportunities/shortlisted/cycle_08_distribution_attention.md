# Cycle 8 Distribution & Crowd Attention Analysis

**Ranking (Zero-Ad-Budget Distribution Potential):**
1. **C8-CAND-05 (Post-Acquisition Inventory Forecasting Price Hikes & Sync Breakage — Inventory Planner by Sage / Stocky Aug 2026 Sunset): 25/30**
2. **C8-CAND-10 (QuickBooks Online Price Tripling, Paywalled Tax-Code Mapping & Broken Ecommerce Ledger Sync — QBO / Synder / A2X): 22/30**
3. **C8-CAND-06 (Backorder Usage Taxes, Bundle Forecasting & Raw-Material PO Gaps — Fabrikatör / Prediko): 21/30**
4. **C8-CAND-03 (3PL/WMS Unauthorized Order Edits, Cancellations & Non-US Sync Corruption — ShipHero): 13/30**

| Candidate | Crowd Attention | Pull Distribution | Self-Serve Conversion | Total | Primary Bottleneck |
| :--- | :---: | :---: | :---: | :---: | :--- |
| **C8-CAND-05** | 7/10 | 9/10 | 9/10 | **25/30** | `inventory planner` HN velocity is declining (`0.50x` YoY); requires capturing Stocky-sunset and Sage-churned Shopify merchants via App Store ASO and agency referrals |
| **C8-CAND-10** | 7/10 | 8/10 | 7/10 | **22/30** | Dual-OAuth setup (Shopify + QBO/Xero) and chart-of-accounts / tax-code confirmation add friction to `<3 min` onboarding |
| **C8-CAND-06** | 7/10 | 7/10 | 7/10 | **21/30** | Low incumbent search volume (`1` autocomplete suggestion for `fabrikator`, `2` for `prediko`; declining HN velocity); manual BOM ratio entry slows first-run setup |
| **C8-CAND-03** | 4/10 | 5/10 | 4/10 | **13/30** | Invisible backend webhook/sync firewall (low 15s visual drama), zero external `K > 0` artifact, and dual Shopify + ShipHero API setup friction |

---

## C8-CAND-05: Post-Acquisition Inventory Forecasting Price Hikes & Sync Breakage (Inventory Planner by Sage)

- **Wedge:** Flat-tier Shopify demand forecasting & automated PO replenishment for `<$5M` brands priced out by Sage (`$245+/mo`) and orphaned by Stocky's Aug 2026 sunset.

### 15-Second Silent Demo Script
- **Shot 1 (0–5s — Before):** Split screen of incumbent pain: Inventory Planner by Sage billing banner reads `"$245+/mo"` next to a `"Sync Failed: Variant Stock Mismatch"` toast, while a Shopify Stocky deprecation notice reads `"Stocky Sunset: August 2026"`.
- **Shot 2 (5–10s — 1-Click Action):** Merchant installs the app, clicks `"Import 12-Month Shopify Sales"`, and clicks `"Generate Replenishment PO"` on flagged red SKUs.
- **Shot 3 (10–15s — After):** Clean SKU runway dashboard shows `"14 SKUs Stocking Out in <10 Days"`, auto-drafts a supplier Purchase Order PDF, and stamps `"Flat-Tier Pricing • Zero Sage Markup"`.

### Growth Loop Diagram & Bottleneck
- **Loop:** `[Merchant generates weekly replenishment Purchase Order] -> [Emails PO PDF or hosted supplier confirmation link to external vendor/manufacturer] -> [Supplier opens PO link showing "PO #1042 generated via [App] — Confirm Lead Time"] -> [Vendor/ops peer or multi-store brand searches Shopify App Store & installs]`
- **Bottleneck:** Single-store merchants only email a handful of repeat suppliers, capping direct supplier-to-merchant `K > 0` conversion. Adding a shareable `"Stockout & Cash-Locked Report"` link for fractional COOs and Shopify agencies multiplies multi-store adoption.

### Primary Pull Channel + Free-Tool Wedge
- **Marketplace ASO & Trend Evidence (`verify_trends_and_killcheck.py`):**
  - `"inventory planner"` returns `6` Google Autocomplete suggestions (`"inventory planner alternatives"`, `"inventory planner pricing"`, `"sage inventory planner pricing"`, plus role/salary queries) with **declining** HN velocity (`195` hits last 12m vs `392` prior 12m, `0.50x` YoY).
  - Target channels: **Shopify App Store ASO** (`inventory planner alternative`, `stocky alternative`, `shopify demand forecasting`, `purchase order replenishment`) and Google Search capturing the **Stocky Aug 2026 sunset** migration wave.
- **Free-Tool Wedge:** **Shopify Stockout & Dead-Stock Cash Calculator** (`/tools/shopify-stockout-calculator`) — upload a Shopify inventory/sales CSV to see exact `$` trapped in overstock and the top 10 SKUs hitting zero in 14 days in `<15s` with no app install.
- **Programmatic SEO & ORB Targets:** `/alternatives/inventory-planner-sage-pricing`, `/alternatives/shopify-stocky-sunset-replacement`, `/guides/shopify-po-replenishment-under-5m`. Launch on `r/shopify`, Shopify Community Forums, and DTC ops newsletters.

### `<3 Min` Self-Serve Onboarding Path
1. **Click 1 (0:30):** Click `"Install"` on the Shopify App Store and approve read/write inventory & PO scopes via OAuth.
2. **Click 2 (1:15):** Wait ~45s for automatic 12-month order velocity & lead-time ingestion (zero CSV uploads required).
3. **Click 3 (2:15):** Click `"Create Draft PO"` on the top stockout-risk SKUs to preview quantities and download/send a live supplier PO.

- **Crowd Attention Score:** `7/10`
- **Pull Distribution Score:** `9/10`
- **Self-Serve Conversion Score:** `9/10`

---

## C8-CAND-10: QuickBooks Online Price Tripling, Paywalled Tax-Code Mapping & Broken Ecommerce Ledger Sync (QBO / Synder / Bold / A2X / Finaloop)

- **Wedge:** All-inclusive Shopify-to-QBO/Xero payout reconciliation & native tax-code mapping without per-channel add-on taxes or dropped transfers.

### 15-Second Silent Demo Script
- **Shot 1 (0–5s — Before):** Incumbent connector screen shows an unreconciled QBO clearing balance (`"-$1,420.50 Dropped Transfer"`) blocked by an upsell modal: `"Upgrade Plan to Unlock Tax-Code Mapping & Multi-Channel Sync"`.
- **Shot 2 (5–10s — 1-Click Action):** Merchant connects Shopify + QuickBooks Online/Xero and clicks `"Auto-Map Payouts & Tax Codes"`.
- **Shot 3 (10–15s — After):** Summary journal entry matches the exact bank deposit (`"$14,820.15 = Gross Sales - Fees - Refunds + Sales Tax"`) with a green `"Penny-Exact Bank Match • Tax Codes Included"` badge.

### Growth Loop Diagram & Bottleneck
- **Loop:** `[Merchant reconciles Shopify payouts to QBO/Xero] -> [Invites external bookkeeper, CPA, or fractional CFO to review monthly close / tax-code journal entries] -> [Bookkeeper sees clean zero-discrepancy payout breakdown stamped with [App] partner badge] -> [Bookkeeper rolls out [App] across 10–50 ecommerce clients]`
- **Bottleneck:** Merchants rarely share accounting screens publicly on social media; virality depends almost entirely on **bookkeeper/CPA multi-client referrals**, requiring a frictionless `"Invite My Bookkeeper"` read/review link and partner console.

### Primary Pull Channel + Free-Tool Wedge
- **Marketplace ASO & Trend Evidence (`verify_trends_and_killcheck.py`):**
  - `"a2x"` returns `8` Google Autocomplete suggestions (`"a2x alternatives"`, `"a2x pricing"`, `"a2x pricing uk"`, `"a2x pricing plans"`, `"a2x accounting pricing"`, `"a2x xero pricing"`, `"a2x amazon pricing"`, `"a2x cost"`), with `1.16x` YoY HN hit ratio (`34,782` vs `30,051`, note: 3-char token includes HN substring noise).
  - `"synder"` returns `5` Google Autocomplete suggestions (`"snyder alternatives"`, `"synder pricing"`, etc.), with `1.21x` YoY HN hit ratio (`7,321` vs `6,059`).
  - Target channels: **Shopify App Store ASO** (`a2x alternative`, `synder alternative`, `shopify quickbooks sync`, `shopify xero reconciliation`), QuickBooks App Store, and Xero App Store.
- **Free-Tool Wedge:** **Shopify Payout-to-Bank Reconciliation Checker** (`/tools/shopify-payout-reconciler`) — upload one Shopify Payout CSV and enter the bank deposit amount to get an instant fee/refund/tax journal breakdown without connecting QBO.
- **Programmatic SEO & ORB Targets:** `/alternatives/a2x-pricing-vs-all-inclusive`, `/alternatives/synder-tax-mapping-paywall`, `/guides/reconcile-shopify-payouts-quickbooks-online`. Launch on `r/Bookkeeping`, `r/ecommerce`, `r/shopify`, and QuickBooks ProAdvisor / Xero partner groups.

### `<3 Min` Self-Serve Onboarding Path
1. **Click 1 (0:30):** Install from Shopify App Store and authorize Shopify OAuth.
2. **Click 2 (1:30):** Connect QuickBooks Online or Xero via OAuth and accept auto-detected Sales, Fees, Refunds, and Sales Tax accounts.
3. **Click 3 (2:30):** Click `"Dry-Run Last 3 Payouts"` to verify penny-exact bank deposit matching before posting live journal entries.

- **Crowd Attention Score:** `7/10`
- **Pull Distribution Score:** `8/10`
- **Self-Serve Conversion Score:** `7/10`

---

## C8-CAND-06: Backorder Usage Taxes, Bundle Forecasting & Raw-Material PO Gaps (Fabrikatör / Prediko)

- **Wedge:** Zero-backorder-tax (`$0/backorder` vs `$0.75/backorder`) bundle/kit & raw-material BOM forecasting and PO planning on transparent flat tiers.

### 15-Second Silent Demo Script
- **Shot 1 (0–5s — Before):** Incumbent Fabrikatör/Prediko billing screen flashes `"Usage Fee: $0.75 / Backorder ($1,125/mo Extra)"` next to a bundle warning: `"Kit Stock Unknown — Missing Raw-Material BOM"`.
- **Shot 2 (5–10s — 1-Click Action):** Merchant selects a 3-SKU Bundle + Raw-Material BOM and clicks `"Forecast Components & Draft PO"`.
- **Shot 3 (10–15s — After):** Bundle demand explodes automatically into exact component quantities (`"500x Glass Jar, 500x Lid, 250x Box"`), creates supplier POs, and displays `"$0/Backorder • Flat Monthly Tier"`.

### Growth Loop Diagram & Bottleneck
- **Loop:** `[DTC ops manager generates component/raw-material PO or co-packer assembly order] -> [Sends BOM Purchase Order PDF / portal link to contract manufacturer or packaging supplier] -> [Supplier views structured kit-to-component spec with "Generated by [App]"] -> [Co-packer/brand referral to Shopify App Store]`
- **Bottleneck:** Addressable audience is narrower (brands running multi-SKU bundles, kitting, or light manufacturing + backorders) than general inventory replenishment, limiting raw referral volume.

### Primary Pull Channel + Free-Tool Wedge
- **Marketplace ASO & Trend Evidence (`verify_trends_and_killcheck.py`):**
  - `"fabrikator"` returns `1` Google Autocomplete suggestion (`"fabrikator pricing"`) and **declining** HN velocity (`44` hits last 12m vs `66` prior 12m, `0.67x` YoY).
  - `"prediko"` returns `2` Google Autocomplete suggestions (`"prediko alternatives"`, `"prediko pricing"`) and **declining** HN velocity (`20,812` hits last 12m vs `52,970` prior 12m, `0.39x` YoY).
  - Target channels: **Shopify App Store ASO** (`fabrikator alternative`, `prediko alternative`, `shopify bundle forecasting`, `raw material bom purchase order`, `shopify backorder app`).
- **Free-Tool Wedge:** **Backorder Tax & Bundle BOM Margin Calculator** (`/tools/backorder-tax-calculator`) — input monthly backorders and bundle SKUs to calculate annual Fabrikatör `$0.75/backorder` fees and identify the limiting component SKU.
- **Programmatic SEO & ORB Targets:** `/alternatives/fabrikator-backorder-fee`, `/alternatives/prediko-bundle-bom-gaps`, `/guides/shopify-raw-material-bom-forecasting`. Launch on `r/shopify`, CPG/beauty/supplement founder communities, and Shopify Plus ops Slack groups.

### `<3 Min` Self-Serve Onboarding Path
1. **Click 1 (0:30):** Install from Shopify App Store via OAuth; auto-import SKUs, variants, and Shopify Bundles.
2. **Click 2 (1:45):** Confirm or assign raw-material component ratios on 1 flagship bundle SKU (or import CSV BOM).
3. **Click 3 (2:45):** Click `"Run Component Forecast"` to view limiting raw-material stockout dates and 1-click component POs.

- **Crowd Attention Score:** `7/10`
- **Pull Distribution Score:** `7/10`
- **Self-Serve Conversion Score:** `7/10`

---

## C8-CAND-03: 3PL/WMS Unauthorized Order Edits, Cancellations & Non-US Sync Corruption (ShipHero)

- **Wedge:** Shopify-to-WMS Order Guardrail & Sync Firewall blocking unauthorized WMS order edits, cancellations/refunds, and non-US order syncs before inventory corruption.

### 15-Second Silent Demo Script
- **Shot 1 (0–5s — Before):** ShipHero/WMS sync log flashes red alerts: `"Unauthorized Order #4812 Cancelled by WMS"` and `"Non-US Order Synced to US Warehouse — Inventory Corrupted"`.
- **Shot 2 (5–10s — 1-Click Action):** Ops manager toggles `"Block WMS Cancellations"` and `"Quarantine Non-US Orders"` in the firewall rule panel and clicks `"Enable Guardrail"`.
- **Shot 3 (10–15s — After):** Incoming bad WMS mutation is intercepted in the Quarantine Queue (`"Blocked: WMS Refund Attempt on #4819 — Shopify Inventory Protected"`).

### Growth Loop Diagram & Bottleneck
- **Loop:** `[Ops manager enables WMS sync firewall] -> [Internal warehouse/ops team inspects blocked-mutation quarantine log] -> [No external customer, supplier, or accountant touchpoint]`
- **Bottleneck:** Purely internal backend middleware between Shopify and a 3PL/WMS; produces **zero external artifacts** (`K ≈ 0`) and cannot be visually appreciated in 15s unless a merchant is actively experiencing ShipHero sync corruption (`<= 4/10` Crowd Attention).

### Primary Pull Channel + Free-Tool Wedge
- **Marketplace ASO & Trend Evidence (`verify_trends_and_killcheck.py`):**
  - `"shiphero"` returns `10` Google Autocomplete suggestions (`"shiphero alternatives"`, `"shiphero cost"`, `"shiphero pricing"`, `"shiphero pricing reddit"`, `"shiphero pricing per month"`, `"shiphero wms pricing"`, `"shiphero 3pl pricing"`, `"shiphero software pricing"`) with **rising** HN velocity (`1,200` hits last 12m vs `846` prior 12m, `1.42x` YoY).
  - Target channels: **Shopify App Store ASO** (`shiphero sync fix`, `3pl order guardrail`, `prevent wms order cancel`, `shopify shiphero alternative`) and Google Search for `"shiphero pricing reddit"` / `"shiphero sync issues"`.
- **Free-Tool Wedge:** **Shopify-to-3PL Order Diff & Corruption Auditor** (`/tools/3pl-sync-auditor`) — upload a Shopify Orders CSV and a ShipHero/3PL Export CSV to detect mismatched cancellations, address edits, and non-US routing leaks in `<20s`.
- **Programmatic SEO & ORB Targets:** `/guides/stop-shiphero-cancelling-shopify-orders`, `/guides/block-non-us-orders-3pl-sync`, `/alternatives/shiphero-wms-sync-issues`. Launch on `r/shopify`, `r/FulfillmentByAmazon`, and 3PL/ecommerce ops communities.

### `<3 Min` Self-Serve Onboarding Path
1. **Click 1 (0:30):** Install from Shopify App Store via OAuth.
2. **Click 2 (2:00):** Paste ShipHero/3PL API key + webhook endpoint to sit between Shopify and WMS.
3. **Click 3 (3:00+):** Toggle default safety rules (`Block WMS Cancellations`, `US-Only Routing`) and view live intercepted webhook dry-runs.

- **Crowd Attention Score:** `4/10`
- **Pull Distribution Score:** `5/10`
- **Self-Serve Conversion Score:** `4/10`
