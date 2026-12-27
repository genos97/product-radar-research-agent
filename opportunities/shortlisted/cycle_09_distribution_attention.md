# Cycle 9 Distribution & Crowd Attention Analysis

**Ranking (Zero-Ad-Budget Distribution Potential):**
1. **C9-CAND-07 (Shopify B2B Wholesale Pricing & Checkout Breakage): 26/30**
2. **C9-CAND-04 (Jira Issue/PDF/Excel Export Hard Caps & Broken Cloud Renderers): 24/30**
3. **C9-CAND-08 (WooCommerce EU VAT Store API Miscalculation & PDF Suite Bloat): 22/30**
4. **C9-CAND-01 (Jira Cloud Backup Silent Permission Gaps & Unrecoverable Deletions): 18/30**

| Candidate | Crowd Attention | Pull Distribution | Self-Serve Conversion | Total | Primary Bottleneck |
| :--- | :---: | :---: | :---: | :---: | :--- |
| **C9-CAND-07** | 8/10 | 9/10 | 9/10 | **26/30** | Competitive Shopify App Store keyword bidding on `shopify wholesale`; must differentiate on native Shopify Functions (zero Liquid edits) and bypassing the `$2,300/mo` Plus gate |
| **C9-CAND-04** | 7/10 | 8/10 | 9/10 | **24/30** | `0` Google Autocomplete hits on `jira pdf exporter` / `jira xporter` templates; pull relies heavily on Atlassian Marketplace internal search and external PDF footer loops |
| **C9-CAND-08** | 7/10 | 7/10 | 8/10 | **22/30** | `0` Google Autocomplete hits on `woocommerce eu vat` / `booster for woocommerce` templates; discovery depends on WordPress.org ASO and WP/Woo support forum migration threads |
| **C9-CAND-01** | 4/10 | 6/10 | 8/10 | **18/30** | Invisible backend backup/cron nature caps 15s visual drama (`<= 4/10` per rubric) and yields near-zero external `K > 0` artifacts |

---

## C9-CAND-07: Shopify B2B Wholesale Pricing & Checkout Breakage

- **Wedge:** Shopify Functions-native B2B wholesale pricing and `>3` price-list tiers without theme-Liquid checkout breakage or `$2,300/mo` Shopify Plus upgrade (bypassing Shopify's 3-catalog non-Plus cap and legacy `$29.99–$49.99/mo` app breakage).

### 15-Second Silent Demo Script
- **Shot 1 (0–5s — Before):** Split screen of merchant pain: a Shopify non-Plus store hits a `"3-Catalog Limit Reached — Upgrade to Shopify Plus ($2,300/mo)"` wall next to a legacy Liquid wholesale app showing `"Cart Total Mismatch"` at checkout.
- **Shot 2 (5–10s — 1-Click Action):** Merchant installs the app, clicks `"Create Wholesale Tier (VIP 30% Off)"`, and assigns `>3` price lists to customer tags using native Shopify Functions.
- **Shot 3 (10–15s — After):** Live Shopify checkout screen updates prices natively in real time (`"$140.00 -> $98.00 Wholesale Tier"`) with a green `"Native Shopify Functions • Zero Liquid Edits • No Plus Required"` badge.

### Growth Loop Diagram & Bottleneck
- **Loop:** `[Merchant launches wholesale portal & tiered price lists] -> [External B2B retailers/stockists log into branded wholesale signup form or receive wholesale quote/order link] -> [B2B buyer (often a fellow Shopify merchant or agency) sees "Wholesale Portal powered by [App]"] -> [Searches Shopify App Store & installs]`
- **Bottleneck:** Single-merchant wholesale stores onboard a fixed set of repeat stockists; maximizing `K > 0` requires a shareable `"Apply for Wholesale Account"` hosted/embedded portal and downloadable wholesale line-sheet PDFs with subtle attribution.

### Primary Pull Channel + Free-Tool Wedge
- **Marketplace ASO & Trend Evidence (`verify_trends_and_killcheck.py`):**
  - `"shopify wholesale"` returns `7` Google Autocomplete suggestions (`"shopify wholesale pricing"`, `"shopify wholesale pricing app"`, `"shopify wholesale pricing discount"`, `"shopify bulk pricing"`, `"shopify wholesale cost"`, `"shopify b2b wholesale pricing"`, `"shopify wholesale and retail pricing"`) with **stable** HN velocity (`3` hits last 12m vs `3` prior 12m, `1.0x` YoY).
  - `"wholesale pricing discount"` shows rising HN velocity (`4` vs `3` hits, `1.33x` YoY).
  - Target channels: **Shopify App Store ASO** (`shopify wholesale pricing`, `wholesale pricing discount`, `b2b wholesale tiers`, `shopify functions wholesale`) and Google Search capturing non-Plus merchants blocked by the 3-catalog cap.
- **Free-Tool Wedge:** **Shopify Wholesale Margin & Tiered Break-Even Calculator** (`/tools/shopify-wholesale-margin-calculator`) — enter unit COGS, retail price, and 5 target wholesale discount tiers to instantly export a margin-safe price list CSV without installing an app.
- **Programmatic SEO & ORB Targets:** `/alternatives/wholesale-pricing-discount-checkout-fix`, `/guides/shopify-b2b-wholesale-without-plus`, `/guides/bypass-shopify-3-catalog-limit`. Launch on `r/shopify`, `r/ecommerce`, Shopify Community Forums, and Shopify agency newsletters.

### `<3 Min` Self-Serve Onboarding Path
1. **Click 1 (0:30):** Click `"Install"` on the Shopify App Store and approve Shopify Functions & customer-tag OAuth scopes.
2. **Click 2 (1:30):** Click `"Create Price Tier"` and pick a flat % or SKU-level override for `wholesale-gold` / `wholesale-silver` tags (no theme Liquid injection).
3. **Click 3 (2:30):** Click `"Test in Live Checkout"` to preview the native Shopify Functions discount applied in the cart and checkout.

- **Crowd Attention Score:** `8/10`
- **Pull Distribution Score:** `9/10`
- **Self-Serve Conversion Score:** `9/10`

---

## C9-CAND-04: Jira Issue/PDF/Excel Export Hard Caps & Broken Cloud Renderers

- **Wedge:** Flat-rate async Jira Cloud PDF/Word/Excel template exporter with zero `350`-issue cap and zero per-seat Jira-wide tax (vs `$69.80–$349+/mo` Better PDF Exporter and Xporter, and native Jira Cloud raw CSV / `<150`-item Word limits).

### 15-Second Silent Demo Script
- **Shot 1 (0–5s — Before):** Native Jira Cloud export throws `"Export Limit: Max 150/350 Issues"` alongside a garbled Word HTML dump and an Xporter / Better PDF Exporter invoice showing `"$349/mo Per-Seat Jira Tax"`.
- **Shot 2 (5–10s — 1-Click Action):** User selects `1,200` issues in a Jira JQL filter, picks `"Executive Status PDF"` or `"Formatted Excel"`, and clicks `"Async Export"`.
- **Shot 3 (10–15s — After):** Progress bar completes in seconds and opens a crisp, branded multi-page PDF & Excel workbook stamped `"1,200/1,200 Issues Exported • Flat-Rate Pricing"`.

### Growth Loop Diagram & Bottleneck
- **Loop:** `[PM/Ops lead exports 1,000+ issue PDF or Excel report from Jira] -> [Emails or shares exported PDF/Excel file with external clients, auditors, or execs] -> [Recipients see clean report layout with subtle removable footer/metadata ("Generated via [App] for Jira")] -> [External stakeholders or sister teams search Atlassian Marketplace & install]`
- **Bottleneck:** Enterprise security teams often disable external footers on client-facing PDFs. Offering a hosted `"Interactive Audit/Release Note Link"` option alongside raw PDF/Excel preserves `K > 0` sharing even when footers are stripped.

### Primary Pull Channel + Free-Tool Wedge
- **Marketplace ASO & Trend Evidence (`verify_trends_and_killcheck.py`):**
  - `"jira pdf exporter"` (`6` vs `5` HN hits, `1.2x` YoY rising) and `"jira xporter"` (`2` vs `0` HN hits, emerging) both returned `0` Google Autocomplete suggestions on the standard query templates, confirming search demand is concentrated inside **Atlassian Marketplace ASO** rather than broad Google Suggest.
  - Target channels: **Atlassian Marketplace ASO** (`jira pdf export`, `jira excel export`, `xporter alternative`, `better pdf exporter alternative`, `export over 1000 issues jira`) and Atlassian Community answers on the `350`/`1000` issue export limit threads.
- **Free-Tool Wedge:** **Jira Raw CSV-to-Clean-PDF/Excel Formatter** (`/tools/jira-csv-to-pdf`) — upload Jira's native raw CSV export to instantly generate a styled executive PDF summary and pivot-ready `.xlsx` in `<15s` with zero Marketplace install.
- **Programmatic SEO & ORB Targets:** `/alternatives/better-pdf-exporter-flat-rate`, `/alternatives/jira-xporter-cloud-pricing`, `/guides/export-more-than-1000-jira-issues-pdf-excel`. Launch on `r/jira`, Atlassian Community Forums, and Agile/PM newsletters.

### `<3 Min` Self-Serve Onboarding Path
1. **Click 1 (0:30):** Install from Atlassian Marketplace via 1-click Forge/Connect authorization.
2. **Click 2 (1:15):** Open any Jira Issue Navigator / JQL filter and click `"Export with [App]"`.
3. **Click 3 (2:15):** Choose a built-in PDF or Excel template and click `"Download"` to receive the full async export with zero issue-count truncation.

- **Crowd Attention Score:** `7/10`
- **Pull Distribution Score:** `8/10`
- **Self-Serve Conversion Score:** `9/10`

---

## C9-CAND-08: WooCommerce EU VAT Store API Miscalculation & PDF Suite Bloat

- **Wedge:** Lightweight WooCommerce Block-Checkout / Store API EU VAT + real-time VIES validator and clean PDF invoice plugin without 140-module Booster v10 bloat.

### 15-Second Silent Demo Script
- **Shot 1 (0–5s — Before):** WooCommerce Block Checkout guest enters a valid EU B2B VAT ID, yet Store API still charges `20% VAT`; split screen shows Booster v10's cluttered 140-module dashboard with a `"Compatibility Error"` notice.
- **Shot 2 (5–10s — 1-Click Action):** Store owner activates the single-purpose plugin (`<2MB`) and toggles `"Block Checkout VIES VAT + Clean PDF Invoices"`.
- **Shot 3 (10–15s — After):** Guest enters EU VAT ID in Block Checkout -> instant green `"VIES Verified • 0% Reverse Charge"` badge updates total live and generates a clean EU-compliant PDF VAT invoice.

### Growth Loop Diagram & Bottleneck
- **Loop:** `[WooCommerce store fulfills EU B2B order] -> [Automated reverse-charge PDF VAT invoice emailed to business buyer] -> [B2B buyer / EU accountant inspects clean PDF invoice & WordPress footer/header or asks agency how Store API VAT was fixed] -> [Agencies & EU merchants install from WordPress.org]`
- **Bottleneck:** PDF invoices to B2B buyers rarely carry loud branding, so `K > 0` relies on **WooCommerce agencies and EU accountants** standardizing on one lightweight Store API-compatible plugin across client sites.

### Primary Pull Channel + Free-Tool Wedge
- **Marketplace ASO & Trend Evidence (`verify_trends_and_killcheck.py`):**
  - `"woocommerce eu vat"` (`1` vs `0` HN hits, emerging) and `"booster for woocommerce"` (`1` vs `0` HN hits, emerging) returned `0` Google Autocomplete suggestions on the standard query templates, showing demand is concentrated in **WordPress.org Plugin Directory ASO** and WooCommerce support threads rather than broad consumer search.
  - Target channels: **WordPress.org Plugin Directory ASO** (`woocommerce eu vat`, `woocommerce block checkout vat`, `vies vat number`, `booster alternative`, `woocommerce pdf invoice`) and WooCommerce GitHub/Support threads on Store API guest VAT bugs.
- **Free-Tool Wedge:** **EU VIES VAT Number & Reverse-Charge Checker** (`/tools/eu-vies-vat-checker`) — instant single or bulk CSV VIES validation + reverse-charge invoice wording generator with zero WordPress install.
- **Programmatic SEO & ORB Targets:** `/alternatives/booster-for-woocommerce-v10-bloat`, `/guides/fix-woocommerce-store-api-guest-vat`, `/guides/woocommerce-block-checkout-eu-vat-compliance`. Launch on `r/woocommerce`, `r/WordPress`, and European ecommerce/WP agency communities.

### `<3 Min` Self-Serve Onboarding Path
1. **Click 1 (0:30):** Search and click `"Install Now"` -> `"Activate"` inside WordPress Plugins (`wp-admin`).
2. **Click 2 (1:15):** Select your store's base EU country and toggle `"Enable Block Checkout Store API VIES Validation"`.
3. **Click 3 (2:15):** Place a test guest checkout with an EU VAT ID to see live `0%` reverse-charge recalculation and download the generated PDF invoice.

- **Crowd Attention Score:** `7/10`
- **Pull Distribution Score:** `7/10`
- **Self-Serve Conversion Score:** `8/10`

---

## C9-CAND-01: Jira Cloud Backup Silent Permission Gaps & Unrecoverable Deletions

- **Wedge:** Automated Jira Cloud backup with pre-flight permission-gap auditing and granular item-level point-in-time recovery, undercutting Atlassian native Backup & Restore (`$7,000+/yr` site-only snapshots) and fixing Rewind's (`$40–$52+/mo`) silent onboarding permission gaps.

### 15-Second Silent Demo Script
- **Shot 1 (0–5s — Before):** Red alert screen: `"Rewind Backup Complete"` hides `"14 Restricted Projects Silently Skipped"` while an accidental project deletion shows `"Native Jira Restore: Site-Wide Overwrite Only ($7,000+/yr)"`.
- **Shot 2 (5–10s — 1-Click Action):** Admin runs `"Pre-Flight Permission Scan"`, grants the 2 flagged project scopes, and clicks `"Restore Deleted Issue #PROJ-412"` from yesterday's snapshot.
- **Shot 3 (10–15s — After):** Green audit shield shows `"100% Scope Coverage • 0 Silent Gaps"` and restores `#PROJ-412` with attachments and comments intact.

### Growth Loop Diagram & Bottleneck
- **Loop:** `[Jira Admin runs weekly backup & pre-flight permission audit] -> [Exports internal SOC 2 / ISO 27001 backup coverage report for security/compliance team] -> [Compliance auditor or sister-team admin sees report] -> [Adopts for other Atlassian sites]`
- **Bottleneck:** **Near-zero external `K > 0` artifact.** Backups and restores happen invisibly in the background for internal IT/admins; unlike wholesale portals, PDF exports, or B2B invoices, normal usage never touches external customers or buyers. Additionally, invisible backend cron nature caps 15-second visual crowd attention (`4/10` per rubric).

### Primary Pull Channel + Free-Tool Wedge
- **Marketplace ASO & Trend Evidence (`verify_trends_and_killcheck.py`):**
  - `"jira backup"` returns `3` Google Autocomplete suggestions (`"jira backup pricing"`, `"jira backup and restore pricing"`, `"jira free plan limitations"`) with **rising** HN velocity (`18` hits last 12m vs `13` prior 12m, `1.38x` YoY).
  - `"rewind backups"` returns `2` Google Autocomplete suggestions (`"rewind backups pricing"`, `"rewind reviews"`) with **stable** HN velocity (`17` hits vs `16`, `1.06x` YoY).
  - Target channels: **Atlassian Marketplace ASO** (`jira backup`, `jira backup and restore`, `rewind alternative`, `jira item level restore`) and Google Search on `"jira backup pricing"` / `"rewind backups pricing"`.
- **Free-Tool Wedge:** **Jira Cloud Backup Permission-Gap & Coverage Auditor** (`/tools/jira-backup-audit`) — read-only OAuth check that lists every Jira project, custom field, and attachment scope currently invisible to standard backup tokens in `<30s`.
- **Programmatic SEO & ORB Targets:** `/alternatives/rewind-backups-jira-permission-gaps`, `/alternatives/atlassian-backup-and-restore-pricing`, `/guides/jira-cloud-item-level-restore`. Launch on `r/jira`, `r/sysadmin`, and Atlassian Community Admins group.

### `<3 Min` Self-Serve Onboarding Path
1. **Click 1 (0:30):** Install from Atlassian Marketplace and authorize Jira Cloud OAuth.
2. **Click 2 (1:30):** Run automatic 30-second `"Pre-Flight Permission-Gap Audit"` (immediate "Aha!" showing any hidden/restricted projects).
3. **Click 3 (2:30):** Click `"Start First Verified Snapshot"` and test a 1-click dry-run restore of a single Jira issue.

- **Crowd Attention Score:** `4/10`
- **Pull Distribution Score:** `6/10`
- **Self-Serve Conversion Score:** `8/10`
