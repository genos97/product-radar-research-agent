# Cycle 10 Distribution & Crowd Attention Analysis

**Ranking (Zero-Ad-Budget Distribution Potential):**
1. **C10-CAND-04 (Shopify Custom Bundle Builder Paywalled Essentials & Workflow Lockout): 26/30**
2. **C10-CAND-08 (Shopify Dimensional Box-Packing Rate Inaccuracy & Idle Plan Billing): 21/30**
3. **C10-CAND-09 (Shopify High-Volume Shipping Rules Predatory Re-Pricing & Feed Conflicts): 21/30**

| Candidate | Crowd Attention | Pull Distribution | Self-Serve Conversion | Total | Primary Bottleneck |
| :--- | :---: | :---: | :---: | :---: | :--- |
| **C10-CAND-04** | 9/10 | 8/10 | 9/10 | **26/30** | `0` Google Autocomplete hits on `shopify bundle builder` templates; intense Shopify App Store keyword competition in `bundles` requires differentiation on native Cart Transform + zero cart-button hijacking |
| **C10-CAND-08** | 7/10 | 7/10 | 7/10 | **21/30** | `0` Google Autocomplete hits on `shopify box packing` / `boxify shopify`; onboarding requires SKU `L×W×H` dimensions and Shopify Carrier-Calculated Shipping (CCS) |
| **C10-CAND-09** | 5/10 | 8/10 | 8/10 | **21/30** | Backend shipping rules & GMC feed parity lack strong 15s visual drama on social feeds (`5/10`) and produce zero shopper-facing `K > 0` artifacts |

---

## C10-CAND-04: Shopify Custom Bundle Builder Paywalled Essentials & Workflow Lockout ($99/mo)

- **Wedge:** Shopify Cart Transform Function + native Theme App Extension BYOB/gift-box builder with transparent parent-page pricing, zero cart-button hijacking, ADA-compliant UI, and flat predictable pricing without bundle-count caps.

### 15-Second Silent Demo Script
- **Shot 1 (0–5s — Before):** Split screen of storefront pain: a legacy Bundle Builder app hijacks `"Add to Cart"`, shows a broken `$0.00` parent price, and pops a `"$99/mo Upgrade Required"` paywall for basic styling and bundle-count limits.
- **Shot 2 (5–10s — 1-Click Action):** Merchant drags the native Theme App Extension BYOB block into the Shopify Theme Editor, toggles `"Transparent Parent Price + ADA Keyboard Nav"`, and activates the Cart Transform Function in 1 click.
- **Shot 3 (10–15s — After):** Shopper picks 3 items into a live Build-Your-Own-Box -> parent-page price updates live (`"$54.00 Bundle"`), native checkout displays exploded SKU inventory, and a green badge stamps `"Flat Pricing • Unlimited Bundles • Zero Cart Hijacking"`.

### Growth Loop Diagram & Bottleneck
- **Loop:** `[Merchant publishes live BYOB / Gift-Box storefront page] -> [Shoppers build custom gift boxes & share bundle links or send curated boxes to recipients] -> [Visiting D2C founders & Shopify theme agencies inspect the clean ADA-compliant widget / optional subtle attribution] -> [Search Shopify App Store & install]`
- **Bottleneck:** Most D2C brands disable visible `"Powered by"` badges on their storefront, so `K > 0` relies on shareable `"Send as Gift Box / Share Custom Box"` URLs and Shopify agency/theme-developer standardization.

### Primary Pull Channel + Free-Tool Wedge
- **Marketplace ASO & Trend Evidence (`verify_trends_and_killcheck.py`):**
  - `"shopify bundle builder"` returned `0` Google Autocomplete suggestions on the 4 standard query templates (`alternative`, `pricing`, `best ... tool`, `how to automate`), with declining HN velocity (`1` hit last 12m vs `5` prior 12m, `0.2x` YoY), confirming demand is concentrated inside **Shopify App Store ASO** rather than broad Google Suggest.
  - Target channels: **Shopify App Store ASO** (`bundle builder`, `build your own box`, `custom gift box`, `cart transform bundle`, `unlimited bundles`) and Shopify Community threads complaining about cart-button hijacking and `$99/mo` paywalls.
- **Free-Tool Wedge:** **Shopify Bundle Margin & Cart-Transform Readiness Calculator** (`/tools/shopify-bundle-margin-calculator`) — enter component SKU costs, retail prices, and target bundle discounts to calculate net margin after Shopify fees and check Cart Transform compatibility without installing an app.
- **Programmatic SEO & ORB Targets:** `/alternatives/bundle-builder-shopify-99-paywall`, `/guides/shopify-cart-transform-bundles-without-cart-hijacking`, `/guides/ada-compliant-shopify-byob-bundles`. Launch on `r/shopify`, `r/ecommerce`, Shopify Community Forums, and Shopify agency newsletters.

### `<3 Min` Self-Serve Onboarding Path
1. **Click 1 (0:30):** Install from the Shopify App Store and approve Products + Cart Transform OAuth scopes.
2. **Click 2 (1:30):** Click `"Create BYOB Bundle"`, select eligible collections/SKUs, and set a flat or tiered bundle discount.
3. **Click 3 (2:30):** Click `"Add to Theme"` (deep-links directly into the Shopify Theme Editor App Block) and test live in storefront checkout with zero Liquid edits.

- **Crowd Attention Score:** `9/10`
- **Pull Distribution Score:** `8/10`
- **Self-Serve Conversion Score:** `9/10`

---

## C10-CAND-08: Shopify Dimensional Box-Packing Rate Inaccuracy & Idle Plan Billing ($100-$250/mo)

- **Wedge:** Deterministic 3D multi-box cartonization + Shopify CarrierService API app that shows box-split previews and exact carrier-verified rates without forced carrier overrides or idle-month billing.

### 15-Second Silent Demo Script
- **Shot 1 (0–5s — Before):** Cart with 4 mixed-size items triggers a single oversized box quote (`"$48.00 Overcharged"`) alongside a forced carrier override error and a `"$150/mo Idle Month Invoice (0 Orders)"` billing screen.
- **Shot 2 (5–10s — 1-Click Action):** Merchant uploads SKU dimensions (`L×W×H`), clicks `"Run 3D Cartonization Preview"`, and connects their own carrier rates without forced overrides.
- **Shot 3 (10–15s — After):** Interactive 3D wireframe box-split preview renders exact 2-box packing (`Box A + Box B`) and updates live checkout to `"$24.50 Exact Carrier Rate"` with a `"$0/mo Idle Months"` badge.

### Growth Loop Diagram & Bottleneck
- **Loop:** `[Merchant configures 3D box catalog & CarrierService] -> [Exports or shares interactive 3D Pack Plan / Warehouse Packing Slip links with 3PLs & fulfillment staff] -> [3PLs & fulfillment consultants working across multiple Shopify brands see deterministic 3D box-split diagrams] -> [Recommend & install across client stores]`
- **Bottleneck:** Checkout shipping calculations are invisible to shoppers as a third-party app; `K > 0` depends on 3PL/warehouse packing-slip sharing and agency referrals rather than consumer-facing loops.

### Primary Pull Channel + Free-Tool Wedge
- **Marketplace ASO & Trend Evidence (`verify_trends_and_killcheck.py`):**
  - `"shopify box packing"` (`1` vs `1` HN hits, `1.0x` YoY stable) and `"boxify shopify"` (`0` vs `0` HN hits, `flat_zero`) both returned `0` Google Autocomplete suggestions on the 4 standard templates, showing search demand is concentrated in **Shopify App Store ASO** and niche shipping/fulfillment forums.
  - Target channels: **Shopify App Store ASO** (`boxify alternative`, `3d box packing`, `dimensional shipping`, `multi box shipping rates`, `smart box packing`).
- **Free-Tool Wedge:** **3D Box-Packing & DIM Weight Simulator** (`/tools/3d-box-packing-dim-calculator`) — paste item `L×W×H` dimensions and available box sizes to render an instant browser 3D packing diagram and UPS/FedEx DIM weight comparison with zero store install.
- **Programmatic SEO & ORB Targets:** `/alternatives/boxify-shopify-pricing`, `/guides/shopify-multi-box-dimensional-shipping`, `/guides/avoid-idle-month-shipping-app-billing`. Launch on `r/shopify`, `r/fulfillment`, `r/ecommerce`, and 3PL operator communities.

### `<3 Min` Self-Serve Onboarding Path
1. **Click 1 (0:30):** Install from the Shopify App Store (requires Shopify Carrier-Calculated Shipping enabled).
2. **Click 2 (1:30):** Bulk-import SKU `L×W×H` dimensions via CSV (or apply category presets) and select standard box sizes.
3. **Click 3 (2:30):** Click `"Test 3D Pack Preview"` on a multi-item sample cart to verify exact box splits and live carrier quotes before enabling at checkout.

- **Crowd Attention Score:** `7/10`
- **Pull Distribution Score:** `7/10`
- **Self-Serve Conversion Score:** `7/10`

---

## C10-CAND-09: Shopify High-Volume Shipping Rules Predatory Re-Pricing & Feed Conflicts

- **Wedge:** Fast Shopify Delivery Customization Functions + CarrierService rule engine with flat order-volume pricing, Google Channel shipping-feed parity, and zero reinstall price hikes or support paywalls.

### 15-Second Silent Demo Script
- **Shot 1 (0–5s — Before):** Split screen of merchant pain: an Intuitive Shipping / ShipperHQ tier-jump invoice + `"Support Paywall"` sits next to a red Google Merchant Center `"Shipping Mismatch Disapproval"` banner.
- **Shot 2 (5–10s — 1-Click Action):** Merchant clicks `"Import Rules + Sync Google Shipping Feed"` powered by native Shopify Delivery Customization Functions.
- **Shot 3 (10–15s — After):** Checkout rates load sub-100ms, Google Merchant Center status flips green (`"Shipping Parity Verified"`), and pricing displays `"Flat Volume Pricing • Zero Reinstall Hikes"`.

### Growth Loop Diagram & Bottleneck
- **Loop:** `[Merchant or PPC agency configures conditional shipping rules + GMC parity] -> [Exports "Shipping Rule & GMC Parity Audit Report" for client or Google Shopping team] -> [Shopify Plus agencies & PPC managers adopt the app across client accounts to prevent GMC disapprovals]`
- **Bottleneck:** Zero shopper-facing artifact; `K > 0` relies strictly on B2B agency/PPC-consultant word-of-mouth and shareable GMC-audit exports.

### Primary Pull Channel + Free-Tool Wedge
- **Marketplace ASO & Trend Evidence (`verify_trends_and_killcheck.py`):**
  - `"shipperhq"` returned `4` Google Autocomplete suggestions (`"shipperhq alternatives"`, `"alternative or alternatives"`, `"alternatives to kast"`, `"shipperhq pricing"`), with `0` vs `156` HN hits (`0.0x` YoY).
  - `"intuitive shipping"` returned `4` Google Autocomplete suggestions (including `"intuitive shipping pricing"`), with `94` vs `52` HN hits (`1.81x` YoY, though partially inflated by generic `"intuitive"` + `"shipping"` terms).
  - `"shopify shipping rules"` returned `0` Google Autocomplete suggestions (`2` vs `5` HN hits, `0.4x` YoY).
  - Target channels: **High-intent Competitor Search + Shopify App Store ASO** (`shipperhq alternative`, `shipperhq pricing`, `intuitive shipping pricing`, `shopify shipping rules`, `delivery customization functions`).
- **Free-Tool Wedge:** **Shopify-to-Google Merchant Center Shipping Parity Checker** (`/tools/shopify-gmc-shipping-audit`) — enter Shopify shipping rules/zones to flag mismatches against Google Merchant Center shipping requirements before product feeds get disapproved.
- **Programmatic SEO & ORB Targets:** `/alternatives/intuitive-shipping-pricing`, `/alternatives/shipperhq-shopify-alternative`, `/guides/fix-google-merchant-center-shipping-mismatch-shopify`. Launch on `r/shopify`, `r/PPC`, and Shopify Plus partner communities.

### `<3 Min` Self-Serve Onboarding Path
1. **Click 1 (0:30):** Install from the Shopify App Store and approve Delivery Customization Function + Shipping scopes.
2. **Click 2 (1:30):** Pick a 1-click rule template (e.g., `"Free Shipping Over $75 Except Heavy/Hazmat"`) or import existing shipping zones.
3. **Click 3 (2:30):** Click `"Verify Checkout + GMC Feed Parity"` to simulate checkout rates and download the matching Google Merchant Center shipping table.

- **Crowd Attention Score:** `5/10`
- **Pull Distribution Score:** `8/10`
- **Self-Serve Conversion Score:** `8/10`
