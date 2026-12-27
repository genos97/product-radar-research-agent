# Cycle 09 — Commercial & MoR Evaluation Dossier

**Analyst:** `product-radar-commercial-mor`
**Date:** 2026-12-26
**Scope:** WTP Proof, Bottom-Up TAM/SAM/SOM, Retention vs. 6-Month Churn Cliff, Day-1 MoR Stack & Gross Margin (Atlassian Marketplace / Shopify App Store / Paddle / Polar.sh / Dodo Payments; noting Lemon Squeezy wound down).

---

## Executive Comparison & Ranking

| Rank | ID | Candidate | WTP | Year-1 SOM (ARR) | 6-Mo Churn Cliff? | Day-1 MoR Rail | Est. Gross Margin | Composite Score |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **1** | `C9-CAND-07` | Shopify B2B Wholesale Pricing & Checkout Breakage | **Strong** | $59.9k–$119.3k | **No** (B2B tags, tiers & Net terms lock-in) | Shopify App Store (`0%` first $1M + `2.9%` proc.) | **~93.0%** | **8.4 / 10** |
| **2** | `C9-CAND-04` | Jira Issue/PDF/Excel Export Hard Caps & Broken Renderers | **Strong** | $33.7k–$67.4k | **No** (Scheduled client & audit report templates) | Atlassian Marketplace (`0%` first $1M Forge) | **~93.1%** | **8.2 / 10** |
| **3** | `C9-CAND-01` | Jira Cloud Backup Silent Permission Gaps & Deletions | **Strong** | $17.6k–$52.9k | **No** (Continuous backup & compliance insurance) | Atlassian Marketplace (`0%` first $1M Forge) | **~87.9%** | **7.7 / 10** |
| **4** | `C9-CAND-08` | WooCommerce EU VAT Store API & PDF Suite Bloat | **Moderate** | $8.4k–$16.8k | **No** (Tax/invoice continuity; low-ARPU ceiling) | Paddle (`5% + $0.50`) / Polar.sh / Dodo Payments | **~89.8%** | **6.8 / 10** |

---

## 1. `C9-CAND-07` — Shopify B2B Wholesale Pricing & Checkout Breakage

### Buyer vs. User & WTP Proof
- **User:** Wholesale / B2B operations manager or hybrid DTC+B2B store owner managing tiered buyer groups, volume breaks, and Net payment terms.
- **Buyer & Budget Line:** Merchant owner paying via the monthly Shopify Bill. Replaces legacy Liquid-hacking wholesale apps (`$29.99–$49.99+/mo`) or avoids the **`$2,300+/mo` Shopify Plus** upgrade `[Verified Fact]` just to unlock >3 B2B catalogs.
- **WTP Classification:** **`Strong`**.
  - **Wholesale Pricing Discount B2B** (Shop Circle / Wholesale Helper) holds **~760+ reviews (4.9★)** on the Shopify App Store `[Verified Fact]`, charging **$24.99–$29.99/mo** (Basic), **$44.99/mo** (Pro), **$49.99/mo** (Enterprise), and **$64.99+/mo** (Global) `[Verified Fact]`.
  - Meanwhile, **Shopify Plus** counts roughly **81,000–87,000+ active domains** (~37,000–58,000 enterprise merchants) `[Verified Fact]` out of **2.8M–3.4M live Shopify stores** `[Verified Fact]`, leaving >3.3M non-Plus merchants hit by native 3-catalog limits or theme-Liquid checkout breakage.

### Pricing Hypothesis
- **Free ($0):** Up to 10 wholesale customers, 2 price-list tiers, Shopify Functions-native checkout validation preview.
- **Pro ($29/mo flat):** Unlimited wholesale customer tags & **>3 price-list tiers**, Shopify Functions-native Cart/Checkout Discounts (zero theme-Liquid hacks), volume quantity breaks.
- **Scale ($59/mo flat):** Net 15/30/60 draft-order terms, tax-exempt VAT/reseller ID workflows, CSV bulk price-list import/export, Shopify Markets multi-currency.

### Bottom-Up TAM / SAM / SOM Table

| Metric | Formula & Assumptions | Value | Tag |
| :--- | :--- | :--- | :--- |
| **Base Universe** | Live active Shopify stores globally (Store Leads 2025–2026: 2.8M–3.4M; using 3.4M) | 3,400,000 stores | `[Verified Fact]` |
| **TAM** | 4.0% of live non-Plus Shopify stores running hybrid DTC+B2B/wholesale (136,000 stores) × $348/yr ($29/mo) | **$47.33M / yr** | `[Bottom-Up Estimate]` |
| **SAM** | 0.75% of live stores actively paying for wholesale pricing/tiered discount apps (25,500 stores) × $468/yr blended ARPU ($39/mo) | **$11.93M / yr** | `[Bottom-Up Estimate]` |
| **Year-1 SOM** | 0.5%–1.0% of SAM (128–255 paying stores) × $468/yr | **$59.9k–$119.3k ARR** | `[Unvalidated Hypothesis]` |

### Retention Loop vs. Churn Risk
- **Recurring Retention Trigger:** Every B2B buyer login, wholesale reorder, seasonal catalog price-list update, and Net-terms invoice cycle.
- **6-Month Fix-Once Churn Cliff:** **No.** Customer tags, negotiated tier matrices, and checkout discount functions are deeply embedded in ongoing B2B revenue operations.

### Day-1 MoR Stack & Gross Margin
- **MoR Rail:** Native **Shopify App Store Billing** (`0%` rev share on first $1M lifetime gross app revenue + `2.9%` payment processing; `15%` after $1M) `[Verified Fact]`.
- **Variable COGS:** Shopify Functions execute at Shopify's edge; app backend handles tag/catalog sync, webhooks, and Postgres (~$1.20/active store/mo) `[Bottom-Up Estimate]`.
- **Gross Margin (Pro @ $29/mo):** `$29.00 - $0.84 (2.9% proc.) - $1.20 (infra) = $26.96 net` → **93.0% Gross Margin** `[Bottom-Up Estimate]` (clears ≥80% floor).

### Scores (`0–10`)
- **Demand:** 8.5 | **Severity:** 8.5 | **Frequency/Retention:** 9.0 | **Pricing/MoR:** 9.0 | **Tech Feasibility:** 8.0 | **Timing:** 8.0 *(Shopify Functions maturity vs. legacy Liquid-hacking incumbents)*

---

## 2. `C9-CAND-04` — Jira Issue/PDF/Excel Export Hard Caps & Broken Cloud Renderers

### Buyer vs. User & WTP Proof
- **User:** Project managers, QA/compliance leads, agencies, and finance teams exporting formatted Jira issues, sprint reports, timesheets, and audit trails.
- **Buyer & Budget Line:** Jira Site Admin / Engineering Ops Lead swiping the corporate card via Atlassian Marketplace billing. Replaces Better PDF Exporter, Xporter, or hours of manual Word/Excel reformatting.
- **WTP Classification:** **`Strong`**.
  - **Better PDF Exporter for Jira (Midori)** holds **~4,000–4,100 active installs** on the Atlassian Marketplace `[Verified Fact]`, charging **$69.80/mo** (20-user tier) scaling to **$349+/mo** `[Verified Fact]`.
  - **Xporter (Xblend)** holds **~3,500–3,650 active installs** `[Verified Fact]`, averaging **~$3.55/user/mo** across tiered Jira-wide user brackets `[Verified Fact]`.
  - Combined, just these two incumbents prove **~7,500–7,750+ active paying/installed Jira sites**, with strong pricing backlash from smaller/mid-sized teams forced to pay a Jira-wide per-seat tax when only 3–5 managers actually export reports.

### Pricing Hypothesis
- **Free ($0):** Up to 25 exports/mo, 1 custom template, watermarked PDF/DOCX.
- **Pro ($29/mo flat per Jira site — zero per-seat Jira-wide tax):** Up to 250 exports/mo, unlimited issues per export (no 350-issue cap), async batch PDF/DOCX/XLSX rendering, 10 custom templates.
- **Team ($69/mo flat per Jira site):** Unlimited exports, scheduled/automated report delivery, custom branding, Jira Automation/REST triggers.

### Bottom-Up TAM / SAM / SOM Table

| Metric | Formula & Assumptions | Value | Tag |
| :--- | :--- | :--- | :--- |
| **Base Universe** | Active Jira Cloud customer organizations/domains globally (BuiltWith / ELP Data 2025–2026) | 240,000 orgs | `[Verified Fact]` |
| **TAM** | 12% of active Jira Cloud orgs needing formatted client, sprint, or compliance exports (28,800 orgs) × $348/yr ($29/mo) | **$10.02M / yr** | `[Bottom-Up Estimate]` |
| **SAM** | 4.0% of active Jira Cloud orgs actively paying for or seeking export plugins (9,600 orgs; cf. ~7,750 combined Midori+Xporter installs) × $468/yr blended ARPU ($39/mo) | **$4.49M / yr** | `[Bottom-Up Estimate]` |
| **Year-1 SOM** | 0.75%–1.5% of SAM (72–144 paying orgs) × $468/yr | **$33.7k–$67.4k ARR** | `[Unvalidated Hypothesis]` |

### Retention Loop vs. Churn Risk
- **Recurring Retention Trigger:** Weekly/bi-weekly sprint reviews, monthly client billing/timesheet PDFs, and quarterly ISO/SOC2/FDA audit exports.
- **6-Month Fix-Once Churn Cliff:** **No.** Custom DOCX/PDF/XLSX templates and scheduled export automations create sticky operational dependency.

### Day-1 MoR Stack & Gross Margin
- **MoR Rail:** Native **Atlassian Marketplace Paid-via-Atlassian** (`0%` rev share on first $1M lifetime Forge app revenue; `16%–17%` for Forge / `20%–25%` for Connect after $1M) `[Verified Fact]`.
- **Variable COGS:** Async headless Chromium / DOCX / XLSX rendering queue + ephemeral S3 storage (~$2.00/active org/mo) `[Bottom-Up Estimate]`.
- **Gross Margin (Pro @ $29/mo):** `$29.00 - $0.00 (0% Forge tier) - $2.00 (infra) = $27.00 net` → **93.1% Gross Margin** `[Bottom-Up Estimate]` (clears ≥80% floor; remains ~76%–84% post-$1M at blended $39/mo).

### Scores (`0–10`)
- **Demand:** 8.5 | **Severity:** 8.0 | **Frequency/Retention:** 8.5 | **Pricing/MoR:** 8.5 | **Tech Feasibility:** 8.0 | **Timing:** 8.0 *(Atlassian 2026 Forge 0%-up-to-$1M incentive + flat-rate wedge vs. per-seat tax)*

---

## 3. `C9-CAND-01` — Jira Cloud Backup Silent Permission Gaps & Unrecoverable Deletions

### Buyer vs. User & WTP Proof
- **User:** Jira Site Admin, IT Operations, or Security/Compliance Lead responsible for disaster recovery and accidental project/issue deletion.
- **Buyer & Budget Line:** IT/Security budget via Atlassian Marketplace billing. Replaces Rewind Backups or avoids Atlassian native Backup & Restore (**$7,000+/yr** enterprise site-only snapshots).
- **WTP Classification:** **`Strong`**.
  - **Rewind Backups for Jira** holds **~1,250–1,300+ active installs (4.8★, 75+ reviews)** on the Atlassian Marketplace `[Verified Fact]`, charging **~$3.00–$3.33/user/mo** (`~$40–$52+/mo` for small teams, scaling by user tier) `[Verified Fact]`.
  - **Atlassian native Backup & Restore** is gated behind enterprise pricing (**$7,000+/yr**) and performs coarse site-only snapshots rather than granular item-level recovery.

### Pricing Hypothesis
- **Free ($0):** Pre-flight permission-gap audit & backup readiness report (up to 10 users, 1 project).
- **Pro ($29/mo up to 25 users, or $1.50/user/mo):** Automated daily incremental backups, pre-flight permission-gap alerts, 1-year retention, granular issue/attachment/config point-in-time restore.
- **Compliance ($79/mo up to 100 users, or $2.25/user/mo):** 3–7 year retention, US/EU data residency, immutable audit logs, sandbox-to-prod restore.

### Bottom-Up TAM / SAM / SOM Table

| Metric | Formula & Assumptions | Value | Tag |
| :--- | :--- | :--- | :--- |
| **Base Universe** | Active Jira Cloud customer organizations/domains globally | 240,000 orgs | `[Verified Fact]` |
| **TAM** | 15% of active Jira Cloud orgs with SOC2/ISO/HIPAA or mission-critical Jira history (36,000 orgs) × $468/yr ($39/mo) | **$16.85M / yr** | `[Bottom-Up Estimate]` |
| **SAM** | 2.5% of active Jira Cloud orgs actively buying third-party cloud backup (6,000 orgs; cf. Rewind ~1,300 installs + HYCU/Revvy) × $588/yr blended ARPU ($49/mo) | **$3.53M / yr** | `[Bottom-Up Estimate]` |
| **Year-1 SOM** | 0.5%–1.5% of SAM (30–90 paying orgs) × $588/yr | **$17.6k–$52.9k ARR** | `[Unvalidated Hypothesis]` |

### Retention Loop vs. Churn Risk
- **Recurring Retention Trigger:** Daily automated backup snapshots, weekly/monthly permission-drift audit alerts, and occasional accidental deletion/bulk-edit recovery.
- **6-Month Fix-Once Churn Cliff:** **No.** Backup/DR is continuous compliance insurance; cancelling deletes retention history and re-exposes the org to unrecoverable deletion risk.

### Day-1 MoR Stack & Gross Margin
- **MoR Rail:** Native **Atlassian Marketplace Paid-via-Atlassian** (`0%` rev share on first $1M lifetime Forge app revenue; `16%–17%` after $1M) `[Verified Fact]`.
- **Variable COGS:** Compressed incremental S3/R2 object storage (issues, attachments, metadata) + Jira REST API sync workers (~$3.50/active 25-user org/mo) `[Bottom-Up Estimate]`.
- **Gross Margin (Pro @ $29/mo):** `$29.00 - $0.00 (0% Forge tier) - $3.50 (storage/compute) = $25.50 net` → **87.9% Gross Margin** `[Bottom-Up Estimate]` (clears ≥80% floor).

### Scores (`0–10`)
- **Demand:** 7.5 | **Severity:** 9.0 | **Frequency/Retention:** 8.5 | **Pricing/MoR:** 8.5 | **Tech Feasibility:** 6.5 *(Complex Jira schema/relation graph & Forge timeout limits)* | **Timing:** 7.5

---

## 4. `C9-CAND-08` — WooCommerce EU VAT Store API Miscalculation & PDF Suite Bloat

### Buyer vs. User & WTP Proof
- **User:** EU/UK WooCommerce store owner or freelance WordPress agency developer configuring B2B VAT exemption and compliant PDF invoices.
- **Buyer & Budget Line:** Store owner or agency paying an annual plugin license. Replaces **Booster for WooCommerce** (`$149/yr` Elite) `[Verified Fact]` or fragmented EU VAT + PDF invoice plugins.
- **WTP Classification:** **`Moderate`**.
  - **Booster for WooCommerce** maintains **30,000–40,000+ active installs** `[Verified Fact]` at **$149/yr** (`~$12.42/mo`) for its 140-module Elite suite `[Verified Fact]`.
  - While EU VAT compliance is mandatory for cross-border B2B/B2C sellers, WordPress/WooCommerce carries a strong free-plugin expectation (`PDF Invoices & Packing Slips` has massive free adoption), compressing standalone ARPU to `$79–$99/yr` and limiting Year-1 ARR velocity.

### Pricing Hypothesis
- **Free ($0):** Clean Block-Checkout / Store API EU VAT number field + basic VIES syntax check & simple PDF invoice.
- **Pro ($79/yr or $9/mo):** Real-time VIES API validation with caching/fallback, guest-checkout Store API tax-exemption fix, OSS/IOSS-ready VAT breakdown PDFs, lightweight (<50KB) footprint.
- **Agency ($199/yr or $24/mo):** Up to 10 client sites, multi-currency/WPML support, automated quarterly OSS VAT CSV export.

### Bottom-Up TAM / SAM / SOM Table

| Metric | Formula & Assumptions | Value | Tag |
| :--- | :--- | :--- | :--- |
| **Base Universe** | Live active WooCommerce stores globally (Store Leads 2025–2026: 4.1M–4.3M; using 4.2M) | 4,200,000 stores | `[Verified Fact]` |
| **TAM** | 18% of live WooCommerce stores operating in EU/UK/EEA VAT jurisdictions (756,000 stores) × $79/yr | **$59.72M / yr** | `[Bottom-Up Estimate]` |
| **SAM** | 1.5% of EU/UK live stores willing to pay for a dedicated EU VAT + PDF invoice plugin (11,340 stores; cf. Booster's 30k–40k installs) × $99/yr blended ARPU | **$1.12M / yr** | `[Bottom-Up Estimate]` |
| **Year-1 SOM** | 0.75%–1.5% of SAM (85–170 paying stores) × $99/yr | **$8.4k–$16.8k ARR** | `[Unvalidated Hypothesis]` |

### Retention Loop vs. Churn Risk
- **Recurring Retention Trigger:** Every EU B2B/guest order, monthly/quarterly OSS VAT return, and WooCommerce Block-Checkout core updates.
- **6-Month Fix-Once Churn Cliff:** **No.** Sequential invoice numbering and ongoing WooCommerce Store API compatibility prevent merchants from unplugging a working tax/invoice plugin, though low ARPU caps revenue scale.

### Day-1 MoR Stack & Gross Margin
- **MoR Rail:** **Paddle** (`5% + $0.50` per transaction) `[Verified Fact]` — preferred over **Dodo Payments** (`4% + $0.40` + `1.5%` intl + `0.5%` sub = `6% + $0.40` for EU buyers) `[Verified Fact]` and **Polar.sh** (`5% + $0.50` Starter + `1.5%` non-US card surcharge) `[Verified Fact]` because >90% of buyers are EU/UK non-US cards. *(Lemon Squeezy wound down; WordPress.org has no native MoR).* Annual billing (`$79/yr`) is recommended to avoid fixed `$0.50` per-tx fee drag on `$9/mo`.
- **Variable COGS:** Lightweight license-key server + VIES SOAP/REST proxy cache (~$0.30/site/mo = `$3.60/yr`) `[Bottom-Up Estimate]`.
- **Gross Margin (Pro @ $79/yr):** `$79.00 - $4.45 (Paddle 5% + $0.50) - $3.60 (infra) = $70.95/yr net` → **89.8% Gross Margin** `[Bottom-Up Estimate]` (clears ≥80% floor).

### Scores (`0–10`)
- **Demand:** 6.5 | **Severity:** 7.5 | **Frequency/Retention:** 8.0 | **Pricing/MoR:** 6.0 *(Low ARPU + external MoR required)* | **Tech Feasibility:** 9.0 | **Timing:** 7.5 *(WooCommerce Block Checkout / Store API rollout + Booster v10 backlash)*
