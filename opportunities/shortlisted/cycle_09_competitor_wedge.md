# Cycle 09 — Competitor & 10x Wedge Analysis

**Analyst Role:** `product-radar-competitor-wedge`
**Date:** 2026-12-26
**Scope:** 3-Layer Competitive Existence Check & 10x Switching Wedge Verification for `C9-CAND-01`, `C9-CAND-04`, `C9-CAND-07`, and `C9-CAND-08`.

---

## Executive Summary & Wedge Ranking

| Rank | Candidate ID | Name | Primary 10x Axis | Wedge Score | Confidence | Verdict |
| :--- | :--- | :--- | :--- | :---: | :---: | :--- |
| 1 | `C9-CAND-07` | Shopify B2B Wholesale Pricing & Checkout Breakage | **Newly Unlocked Capability + 10x Zero-Glue** (Shopify Functions checkout parity + >3 price lists without `$2,300/mo` Plus) | **8.0 / 10** | **High** | **Strongest wedge.** Legacy Liquid/tag apps (`Wholesale Pricing Discount`, `Wholesale Gorilla`) break at checkout or desync variants; Shopify non-Plus caps native B2B at 3 catalogs; Functions-native pricing solves checkout parity cleanly. |
| 2 | `C9-CAND-04` | Jira Issue/PDF/Excel Export Hard Caps & Broken Cloud Renderers | **1/5th Price / Zero Seat-Tax** (Flat-rate site pricing vs `$349+/mo` Jira-wide seat tax + no 350-issue cap) | **7.5 / 10** | **High** | **Strong pricing wedge.** `Better PDF Exporter` (`$349/mo` @ 100 users) and `Xporter` tax every Jira seat even when only 3–10 people export; Xporter's 350-issue timeout/cap and Jira's 150-item Word limit create real bulk-export pain. |
| 3 | `C9-CAND-01` | Jira Cloud Backup Silent Permission Gaps & Unrecoverable Deletions | **10x Zero-Glue + 1/5th Price** (Pre-flight permission-gap auditing + flat-rate vs `$7,000+/yr` native) | **6.5 / 10** | **Medium-High** | **Moderate wedge.** `Rewind` (4.8★, `$40–$52+/mo` progressive), `Revyz`, `GitProtect`, and `Backrightup` already do automated granular restores. Pre-flight permission-gap auditing is a real differentiator, but backup buyers have high SOC2/trust friction. |
| 4 | `C9-CAND-08` | WooCommerce EU VAT Store API Miscalculation & PDF Suite Bloat | **10x Zero-Glue + 1/5th Price** (Store API-native VAT + PDF in 1 lightweight plugin vs `$149/yr` Booster v10 bloat) | **6.5 / 10** | **Medium-High** | **Moderate wedge.** Booster v10 backlash, Aelia EOL, and Store API guest-checkout partial-payload bugs are real, *but* `WP Overnight` (`€69/yr` + free PDF Invoices) and official `EU VAT Number` (`$79–$99/yr`) already support Block Checkout, and WP WTP is low. |

---

## Candidate 1: `C9-CAND-01` — Jira Cloud Backup Silent Permission Gaps & Unrecoverable Deletions

### 3-Layer Competitor Matrix

| Name | Layer | Live Pricing | Verified Weakness | Source URL |
| :--- | :---: | :--- | :--- | :--- |
| **Rewind Backups for Jira** | Layer 1 | Progressive user-tier scaling: Standard starts `$40.00/mo`, Advanced starts `$52.00/mo` (BYOK/BYOS, Xray/ScriptRunner) | 4.8★ on Marketplace, but inherits installing Jira user's permissions. Site/Org Admins still hit silent project/scheme permission gaps or deprovisioned-account failures, requiring manual JSON error-log + Jira Permission Helper debugging. | [Atlassian Marketplace](https://marketplace.atlassian.com/apps/1226389/rewind-backups?tab=reviews) · [Rewind Docs](https://rewind.com/) |
| **Atlassian Backup & Restore (Native Add-on)** | Layer 1 | Premium/Enterprise plans only; annual contract; `~$7,000/yr` at 1,000 users (Confluence sold separately) | Strict **30-day retention**; **no item-level or project-level restore** (all-or-nothing into a clean/empty target); 300 GB / 7M attachment cap; Assets Data Manager tables >3 GB skipped. | [Atlassian Support](https://support.atlassian.com/) |
| **HYCU R-Cloud (Atlassian Suite)** | Layer 1 | `~$4.00/user/mo` list price + BYOS (customer pays AWS/GCP storage separately) | Requires customer-managed cloud object storage and enterprise setup; overkill for SMB/mid-market Jira teams. | [Atlassian Marketplace](https://marketplace.atlassian.com/) |
| **Revyz Command Center / GitProtect.io** | Layer 1 | Progressive Atlassian user-tier Marketplace pricing (30-day free trial) | Revyz bundles config drift/sandbox sync; GitProtect bundles cross-DevOps (GitHub/GitLab/Bitbucket). Both add suite complexity and per-seat cost for teams wanting pure Jira backup. | [Atlassian Marketplace](https://marketplace.atlassian.com/) |
| **Backrightup / ProBackup for Jira** | Layer 2 | Tiered Marketplace SaaS plans (Standard 2-yr history; Advanced unlimited + Google Drive/Sheets sync) | Lightweight daily backup and granular restore, but relies on standard connected-user OAuth permissions without continuous pre-flight permission-scheme auditing. | [Atlassian Marketplace](https://marketplace.atlassian.com/) |
| **Jira Cloud Manual Site Backup / CSV** | Layer 3 | Free (native) | Manual XML/zip export (attachments throttled to 1x/48h); all-or-nothing overwrite restore; async CSV capped at 10,000 issues; zero automated retention. | Native Jira Cloud |
| **Custom Python / REST API Scripts + S3** | Layer 3 | Free (`$0` software; engineering maintenance hours) | Breaks on API rate limits, custom field migrations, attachment restores, and permission-scheme changes. | Industry workaround |

### Exact 10x Wedge Statement
**10x Zero-Glue & 1/5th Price:** Automated Jira Cloud backup (`$29/mo` flat up to 50 users, `$79/mo` up to 250 users—undercutting `$7,000+/yr` native Backup & Restore and per-seat Marketplace scaling) with **continuous pre-flight permission-gap auditing** that flags inaccessible projects, custom permission schemes, and expiring service-account tokens *before* a backup fails silently, paired with 1-click granular item-level point-in-time recovery.

### Switching Trigger & Switching Cost
* **Switching Trigger:** An admin discovers a deleted project, workflow, or issue batch cannot be restored because Atlassian's 30-day window expired or their existing backup tool silently skipped a restricted project due to permission-scheme drift.
* **Switching Cost & Zero-Friction Migration:** Installs via Atlassian Marketplace in `<3 minutes`, runs an instant read-only **Permission Coverage Audit** showing exact % of projects/schemes accessible vs. blind-spotted before the first snapshot.

### Wedge Score & Confidence
* **Wedge Score:** `6.5 / 10`
* **Evidence Confidence:** `Medium-High` (Verified Rewind `$40/$52+` progressive pricing, Rewind's documented permission-gap troubleshooting workflow, and Atlassian native `$7,000/yr` + 30-day/no-granular-restore limits. Score capped at 6.5 because Rewind at 4.8★, Revyz, and Backrightup already solve granular restores well.)

---

## Candidate 2: `C9-CAND-04` — Jira Issue/PDF/Excel Export Hard Caps & Broken Cloud Renderers

### 3-Layer Competitor Matrix

| Name | Layer | Live Pricing | Verified Weakness | Source URL |
| :--- | :---: | :--- | :--- | :--- |
| **Better PDF Exporter for Jira Cloud (Midori)** | Layer 1 | Free ≤10 users; 20 users `~$69.80/mo`; 50 users `~$174.50/mo`; 100 users `~$349.00/mo`; 500 users `~$884/mo`; 1,000 users `~$1,429/mo` | **Steep Jira-wide seat tax:** you pay for all 100+ Jira seats even if only 5 PMs/auditors export PDFs; custom template layout tweaking has a learning curve. | [Midori Pricing](https://www.midori-global.com/) · [Atlassian Marketplace](https://marketplace.atlassian.com/apps/5167/com.midori.jira.plugin.pdfview?tab=reviews) |
| **Xporter (Xblend)** | Layer 1 | Starts `$10.00/mo` (≤10 users); progressive user-tier scaling (`~$1/user/mo` mid-tier) | 4.4–4.6★. Marketplace reviews document a **hard 350-issue export cap** / cloud timeout failures on large batches, misaligned default templates, and Jira-wide per-seat billing. | [Atlassian Marketplace](https://marketplace.atlassian.com/apps/891368/com.xpandit.plugins.jiraxporter?tab=reviews) |
| **Better Excel Exporter (Midori)** | Layer 1 | Progressive user-tier Marketplace pricing (free ≤10 users) | Same Jira-wide per-seat licensing model; Excel-only (requires separate Better PDF Exporter subscription for PDFs). | [Atlassian Marketplace](https://marketplace.atlassian.com/) |
| **Scroll PDF Exporter (K15t)** | Layer 2 | Starts `$5.00/mo` (≤10 users; `~$0.50/user/mo` at scale) | Built for **Confluence Cloud**, not native Jira JQL/issue bulk exports. | [Atlassian Marketplace](https://marketplace.atlassian.com/) |
| **Jira Cloud for Excel / Google Sheets** | Layer 2 | Free (official Atlassian add-in) | Raw tabular rows only; no styled PDF/Word templates, embedded attachments, or audit-ready executive/compliance formatting. | Official Atlassian Add-in |
| **Native Jira Cloud CSV / Word Export** | Layer 3 | Free (native) | Async CSV caps at **10,000 issues** (unformatted raw text); native Word export recommends **≤150 work items** before browser timeouts/crashes. | Native Jira Cloud |
| **Manual JQL Date-Splitting + Copy-Paste** | Layer 3 | Free (`$0` software; 2–5 hrs/report) | High manual effort for compliance audits, release notes, and client sign-off packets. | Industry workaround |

### Exact 10x Wedge Statement
**1/5th Price / Zero Seat-Tax:** A flat-rate async Jira Cloud PDF/Word/Excel template exporter (`$29–$49/mo` per Jira site, zero per-seat Jira-wide tax) that processes 5,000+ issues in a background queue without Xporter's 350-issue timeout cap or Midori's `$349–$1,429/mo` seat-based pricing.

### Switching Trigger & Switching Cost
* **Switching Trigger:** A 100+ seat Jira org balks at paying `$349/mo` (`$4,188/yr`) just for 5 managers to export compliance PDFs, or an audit/release export fails mid-render at >350 issues.
* **Switching Cost & Zero-Friction Migration:** Installs in `<3 minutes`; supports standard `.docx`/`.xlsx`/HTML template uploads and JQL filters with async email/webhook download links when large jobs finish.

### Wedge Score & Confidence
* **Wedge Score:** `7.5 / 10`
* **Evidence Confidence:** `High` (Verified Midori live pricing tiers `$69.80–$1,429/mo`, Xporter `$10/mo+` base & 350-issue timeout complaints, and native Jira 10,000 CSV / ~150 Word limits.)

---

## Candidate 3: `C9-CAND-07` — Shopify B2B Wholesale Pricing & Checkout Breakage

### 3-Layer Competitor Matrix

| Name | Layer | Live Pricing | Verified Weakness | Source URL |
| :--- | :---: | :--- | :--- | :--- |
| **Shopify Plus (Native B2B)** | Layer 1 | Starts `~$2,300/mo` | Prohibitive `$27,600+/yr` floor locks out SMB/mid-market brands on Basic/Shopify/Advanced plans. | [Shopify](https://www.shopify.com/) |
| **SparkLayer** | Layer 1 | Free Basic; paid plans start `$49/mo` (unlimited B2B price lists) | Heavy headless-style B2B frontend/portal overlay; overkill if a merchant simply wants native-theme B2B pricing tiers at checkout. | [SparkLayer](https://www.sparklayer.io/) |
| **BSS B2B Wholesale Solution** | Layer 1 | Free (1 rule); Essentials `~$29/mo`; Advanced `~$49/mo`; Platinum `~$99+/mo` | Paywalls custom per-customer price lists & variant-level wholesale pricing behind the `$99+/mo` Platinum tier. | [BSS Commerce](https://bsscommerce.com/) · [Shopify App Store](https://apps.shopify.com/) |
| **Wholesale Pricing Discount (WPD by Shop Circle)** | Layer 2 | Tiered plans `~$19.99–$49.99+/mo` (scaling up to `$99+/mo`) | 1★ reviews cite **checkout discount drop-off** (storefront shows B2B price, checkout charges retail), draft-order redirects breaking Shop Pay/Apple Pay, variant-duplication inventory desync, and leftover Liquid code residue after uninstall. | [Shopify App Store](https://apps.shopify.com/wholesale-pricing-discount/reviews?ratings%5B%5D=1) |
| **Wholesale Gorilla** | Layer 2 | Starts `~$34.95/mo` | Legacy customer-tag pricing architecture; lacks native Shopify B2B company hierarchies and risks theme/cart script conflicts. | [Shopify App Store](https://apps.shopify.com/) |
| **Shopify Native Non-Plus B2B Catalogs / Codes** | Layer 3 | Free (included in non-Plus plans) | Hard **3-catalog assignment cap** on non-Plus plans; manual discount codes leak and lack per-SKU price matrices. | [Shopify Help](https://help.shopify.com/) |
| **Manual Draft Orders / Spreadsheets** | Layer 3 | Free (`$0` software; high ops labor) | Eliminates self-serve B2B ordering; slow invoicing turnaround. | Industry workaround |

### Exact 10x Wedge Statement
**Newly Unlocked Capability & 10x Zero-Glue:** A **Shopify Functions-native** B2B wholesale pricing & unlimited (>3) price-list engine (`$29/mo` flat) with **zero theme-Liquid injection** and **zero draft-order redirects**—guaranteeing 100% storefront-to-checkout price parity (including Shop Pay/Apple Pay) while bypassing Shopify's 3-catalog non-Plus cap and `$2,300/mo` Shopify Plus upgrade.

### Switching Trigger & Switching Cost
* **Switching Trigger:** A wholesale buyer builds a large cart at tiered B2B pricing only to be charged full retail at checkout (or loses Shop Pay), or a growing brand hits Shopify's 3-catalog non-Plus ceiling.
* **Switching Cost & Zero-Friction Migration:** Zero Liquid file edits (clean App Embed + Shopify Functions discount/price extension); imports existing customer-tag rules or CSV price lists in `<3 minutes` without duplicating product variants.

### Wedge Score & Confidence
* **Wedge Score:** `8.0 / 10`
* **Evidence Confidence:** `High` (Verified Shopify Plus `~$2,300/mo`, non-Plus 3-catalog limit, WPD `$19.99–$49.99+/mo` & checkout/Liquid 1★ complaints, Wholesale Gorilla `$34.95/mo`, BSS `$29–$99+/mo`, and SparkLayer `$49/mo`.)

---

## Candidate 4: `C9-CAND-08` — WooCommerce EU VAT Store API Miscalculation & PDF Suite Bloat

### 3-Layer Competitor Matrix

| Name | Layer | Live Pricing | Verified Weakness | Source URL |
| :--- | :---: | :--- | :--- | :--- |
| **Booster for WooCommerce (Elite)** | Layer 1 | Personal `$149/yr` (1 site); Developer `$249/yr` (5 sites); Agency `$499/yr` (50 sites) | 100+ module mega-suite ("Jetpack for WooCommerce"); v10-era updates drew WordPress.org 1★ backlash for aggressive upsells, obscured settings, and monolithic single-point-of-failure bloat. | [Booster.io](https://booster.io/) · [WordPress.org Support](https://wordpress.org/support/topic/terrible-update10-version-poor-compatibility-and-wasted-money/) |
| **WooCommerce EU VAT Number (Official / SkyVerge)** | Layer 1 | `~$79–$99/yr` (1 site) | Supports Block Checkout & VIES validation, but **VAT-only**—does not generate compliant EU PDF invoices/credit notes (requires separate PDF plugin). | [WooCommerce.com](https://woocommerce.com/) |
| **EU/UK VAT Compliance for WooCommerce (WP Overnight / Simba)** | Layer 1 | `€69/yr` (1 site); `€99/yr` (3 sites); Ultimate PDF bundle higher | WordPress.org threads documented `/wc/store/v1/cart/update-customer` **guest-checkout Store API bugs** falling back to shop base VAT (`?? (U)`); separates PDF invoicing into paid bundles. | [WP Overnight](https://wpovernight.com/) · [WordPress.org Support](https://wordpress.org/support/topic/incorrect-vat-calculation-for-guest-checkout-via-woocommerce-store-api/) |
| **PDF Invoices & Packing Slips (WP Overnight)** | Layer 2 | Free core; Pro/Templates paid add-ons | Clean PDF generator, but does not handle EU VIES VAT validation, reverse-charge logic, or Store API tax-evidence logging. | [WordPress.org](https://wordpress.org/) |
| **Aelia EU VAT Assistant** | Layer 2 | Free (legacy) | **Official EOL June 30, 2022;** unmaintained for modern WooCommerce Block Checkout / Store API. | [Aelia](https://aelia.co/) |
| **WooCommerce Core Tax + Store API** | Layer 3 | Free (native) | Calculates basic regional rates, but lacks B2B VIES VAT-ID validation, reverse-charge exemptions, IP/billing evidence logs, and PDF invoices. | Native WooCommerce |
| **Manual VIES Check + VAT Refund** | Layer 3 | Free (`$0` software; manual accounting hours) | Post-order VAT refunds create accounting reconciliation headaches and cart abandonment for B2B buyers. | Industry workaround |

### Exact 10x Wedge Statement
**10x Zero-Glue & 1/5th Price:** A lightweight, Store API-native WooCommerce Block-Checkout EU VAT + real-time VIES validator & compliant PDF invoice plugin (`$39/yr` flat)—eliminating `/wc/store/v1/cart/update-customer` guest-checkout base-rate fallback bugs and replacing `$149/yr` 100+ module Booster v10 bloat or `$140+/yr` split VAT + PDF stacks.

### Switching Trigger & Switching Cost
* **Switching Trigger:** Store owners migrating to WooCommerce Block Checkout / Express Checkout discover guest EU orders are charged the wrong base-country VAT, or Booster v10 updates break/bloat their checkout.
* **Switching Cost & Zero-Friction Migration:** Drop-in WordPress plugin (`<3 min` install) with 1-click Booster/Aelia VAT setting import and zero frontend bloat outside Checkout/Account/Order-PDF hooks.

### Wedge Score & Confidence
* **Wedge Score:** `6.5 / 10`
* **Evidence Confidence:** `Medium-High` (Verified Booster `$149/yr` & v10 bloat complaints, WP Overnight `€69/yr` & Store API guest-checkout bug reports, Official EU VAT `$79–$99/yr`, and Aelia EOL. Score capped at 6.5 due to active Store API patches from WP Overnight/Official WooCommerce and low WordPress plugin WTP.)
