# Cycle 07 — Commercial & MoR Evaluation Dossier

**Analyst:** `product-radar-commercial-mor`
**Date:** 2026-12-26
**Scope:** WTP Proof, Bottom-Up TAM/SAM/SOM, Retention vs. 6-Month Churn Cliff, Day-1 MoR Stack & Gross Margin (noting Lemon Squeezy wound down).

---

## Executive Comparison & Ranking

| Rank | ID | Candidate | WTP | Year-1 SOM (ARR) | 6-Mo Churn Cliff? | Day-1 MoR Rail | Est. Gross Margin | Composite Score |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **1** | `C7-CAND-02` | Shopify Supplier & POS Inventory Sync (`Stock Sync` wedge) | **Strong** | $117.6k–$234.4k | **No** (Continuous hourly/daily loop) | Shopify App Store (`0%` first $1M + `2.9%` proc.) | **~89.1%** | **8.4 / 10** |
| **2** | `C7-CAND-07` | Atlassian Cloud PDF/Word Exporter (`Better PDF`/`Xporter` wedge) | **Strong** | $79.8k–$157.5k | **No** (Sprint/audit/client reporting) | Atlassian Forge (`0%` first $1M; `16–17%` after) | **~96.7%** | **8.1 / 10** |
| **3** | `C7-CAND-01` | Shopify Bulk CSV/Metafield Ops (`Matrixify` wedge) | **Strong** | $107.6k–$217.6k | **Yes — HIGH RISK** (One-off migrations) | Shopify App Store (`0%` first $1M + `2.9%` proc.) | **~91.9%** | **7.8 / 10** |
| **4** | `C7-CAND-03` | WordPress Woo/ACF CSV/XML Exporter (`WP All Import` wedge) | **Moderate** | $41.7k–$83.3k | **Yes — MOD-HIGH** (One-off site builds + WP price sensitivity) | Paddle / Polar.sh / Dodo Payments | **~92.8%** (low $/acct) | **6.6 / 10** |

---

## 1. `C7-CAND-01` — Shopify Bulk CSV/Metafield Migration & Billing Friction (Matrixify)

### Buyer vs. User & WTP Proof
- **User:** Store operations manager, catalog merchandiser, or Shopify agency developer running bulk CSV/Excel/metafield/metaobject imports and exports.
- **Buyer & Budget Line:** Merchant owner or e-commerce director paying via the store's Shopify Bill. Replaces Matrixify ($20–$200/30 days) or agency manual scripting hours.
- **WTP Classification:** **`Strong`**. Incumbent Matrixify holds **2,000+ reviews (4.9★)** on the Shopify App Store `[Verified Fact]` and charges **$20/30d** (Basic, capped at 5,000 products/job), **$50/30d** (Big, 5 parallel threads), and **$200/30d** (Enterprise, uncapped per-job items) `[Verified Fact]`. Merchants demonstrably pay $240–$2,400/yr for reliable bulk catalog operations.

### Pricing Hypothesis
- **Free ($0):** Up to 50 rows/job, full **pre-job row count & exact cost preview** before execution.
- **Pro ($29/mo flat):** Up to 50,000 rows/job, full metafield/metaobject support, scheduled recurring exports/imports, zero mid-migration upgrade walls.
- **Team / Agency ($79/mo flat):** Unlimited rows/job, multi-store sync, 5 agency seats, one-click pre-import snapshot rollback.

### Bottom-Up TAM / SAM / SOM Table

| Metric | Formula & Assumptions | Value | Tag |
| :--- | :--- | :--- | :--- |
| **Base Universe** | Live active Shopify stores globally (Store Leads 2025–2026) | 3,100,000 stores (~80,000 Plus) | `[Verified Fact]` |
| **TAM** | 15% of live stores needing bulk catalog/metafield ops (465,000) × $348/yr ($29/mo) | **$161.82M / yr** | `[Bottom-Up Estimate]` |
| **SAM** | 1.5% of live stores actively using paid bulk import/export apps (46,500) × $468/yr blended ARPU ($39/mo) | **$21.76M / yr** | `[Bottom-Up Estimate]` |
| **Year-1 SOM** | 0.5%–1.0% of SAM (230–465 paying stores) × $468/yr | **$107.6k–$217.6k ARR** | `[Unvalidated Hypothesis]` |

### Retention Loop vs. Churn Risk
- **6-Month Fix-Once Churn Cliff Flag: HIGH RISK.** Stores installing solely for a one-time platform migration (e.g., WooCommerce/Magento → Shopify) finish in 1–4 weeks and immediately uninstall to avoid recurring charges.
- **Mitigation / Recurring Trigger:** Retention depends on capturing **ongoing** operational workflows—weekly supplier catalog drops, seasonal metafield/metaobject updates, and scheduled ERP/accounting exports. Positioning as "ongoing catalog ops & scheduled sync" rather than "migration tool" is mandatory to avoid >10% monthly logo churn.

### Day-1 MoR Stack & Gross Margin
- **MoR Rail:** Native **Shopify App Store Billing**. Shopify charges **0% revenue share on the first $1,000,000 USD** in lifetime gross app revenue (counted from Jan 1, 2025), plus a **2.9% payment processing fee** (`15%` rev share only after $1M) `[Verified Fact]`. Zero external MoR needed.
- **Variable COGS:** Async job workers, Redis queue, temporary S3/R2 file storage, Postgres (~$1.50/active store/mo) `[Bottom-Up Estimate]`.
- **Gross Margin (Pro @ $29/mo):** `$29.00 - $0.84 (2.9% proc.) - $1.50 (infra) = $26.66 net` → **91.9% Gross Margin** `[Bottom-Up Estimate]` (clears ≥80% floor).

### Scores (`0–10`)
- **Demand:** 8.5 | **Severity:** 7.5 | **Frequency/Retention:** 5.5 | **Pricing/MoR:** 9.5 | **Tech Feasibility:** 8.0 | **Timing:** 7.5

---

## 2. `C7-CAND-02` — Shopify Supplier & POS Inventory Sync Breakage (Stock Sync)

### Buyer vs. User & WTP Proof
- **User:** Inventory/operations manager or store owner reconciling supplier feeds (CSV, XML, FTP, Google Sheets, API) and Square POS locations.
- **Buyer & Budget Line:** Merchant owner paying via Shopify Bill. Replaces Stock Sync (`syncX: Stock Inventory Sync`), Syncio, or manual inventory audits.
- **WTP Classification:** **`Strong`**. Incumbent Stock Sync has **950+ reviews (4.7★)** on the Shopify App Store `[Verified Fact]` with paid plans starting at **$5/mo** and scaling up based on SKU volume, feed count, and sync frequency `[Verified Fact]`. Preventing overselling and accidental tag/product wipeouts directly protects store revenue.

### Pricing Hypothesis
- **Free ($0):** 1 feed, up to 500 SKUs, manual trigger with mandatory dry-run diff preview.
- **Pro ($25/mo):** Up to 15,000 SKUs, 5 supplier feeds, hourly automated sync, strict product-tag exclusion rules, dry-run diff preview.
- **Team / POS ($59/mo):** Up to 100,000 SKUs, 15-min/webhook sync, Square POS & multi-location routing, immutable sync audit logs + rollback.

### Bottom-Up TAM / SAM / SOM Table

| Metric | Formula & Assumptions | Value | Tag |
| :--- | :--- | :--- | :--- |
| **Base Universe** | Live active Shopify stores globally | 3,100,000 stores | `[Verified Fact]` |
| **TAM** | 12% of live stores operating multi-supplier, dropship, or omnichannel POS (372,000) × $300/yr ($25/mo) | **$111.60M / yr** | `[Bottom-Up Estimate]` |
| **SAM** | 1.2% of live stores with >500 SKUs paying for automated feed/POS sync (37,200) × $420/yr blended ARPU ($35/mo) | **$15.62M / yr** | `[Bottom-Up Estimate]` |
| **Year-1 SOM** | 0.75%–1.5% of SAM (280–558 paying stores) × $420/yr | **$117.6k–$234.4k ARR** | `[Unvalidated Hypothesis]` |

### Retention Loop vs. Churn Risk
- **6-Month Fix-Once Churn Cliff Flag: NONE (Strongest Retention in Batch).**
- **Recurring Trigger:** Continuous hourly/daily supplier feed polling and real-time Square POS stock decrements. Disabling the app immediately exposes the merchant to overselling, canceled orders, and marketplace penalties. High switching cost once tag exclusions and field mappings are verified.

### Day-1 MoR Stack & Gross Margin
- **MoR Rail:** Native **Shopify App Store Billing** (`0%` rev share on first $1M lifetime, `2.9%` payment processing) `[Verified Fact]`.
- **Variable COGS:** Scheduled feed fetchers (FTP/HTTP/Sheets/Square API), diff computation, Shopify GraphQL inventory mutations, audit log storage (~$2.00/active store/mo) `[Bottom-Up Estimate]`.
- **Gross Margin (Pro @ $25/mo):** `$25.00 - $0.73 (2.9% proc.) - $2.00 (infra) = $22.27 net` → **89.1% Gross Margin** `[Bottom-Up Estimate]` (clears ≥80% floor).

### Scores (`0–10`)
- **Demand:** 8.0 | **Severity:** 8.5 | **Frequency/Retention:** 9.0 | **Pricing/MoR:** 9.5 | **Tech Feasibility:** 7.5 | **Timing:** 8.0

---

## 3. `C7-CAND-03` — WordPress Large-Site Migration & Export Paywall Bloat (WP All Import/Export, All-in-One)

### Buyer vs. User & WTP Proof
- **User:** WordPress agency developer, freelancer, or WooCommerce store admin migrating/syncing Custom Post Types (CPTs), ACF fields, and products.
- **Buyer & Budget Line:** Agency owner (multi-site license) or SMB store owner (single-site). Replaces WP All Import/Export (**$169/yr** WooCommerce Import, **$199/yr** Import Pro, **$299/yr** Import+Export Pro, **$1,299** Lifetime) `[Verified Fact]`.
- **WTP Classification:** **`Moderate`**. WP All Import has **200,000+ active installs** and **1,500+ five-star reviews** `[Verified Fact]`, proving agency/store WTP at $169–$299/yr. However, WordPress.org support threads (`339-per-year`, `too-much-for-unlimited`, `useless-without-a-premium-account`) reflect intense free-user price resistance and expectation of cheap/lifetime licensing.

### Pricing Hypothesis
- **Free ($0 on WP.org):** Structured CSV/XML import & export up to 1,000 rows, basic CPTs, manual execution only.
- **Pro ($79/yr single-site):** Unlimited rows, WooCommerce variable/order + ACF/MetaBox support, scheduled cron syncs.
- **Agency ($149/yr unlimited client sites):** Undercuts WP All Import's $299/yr Import+Export Pro by 50% `[Verified Fact]`, includes CLI/WP-CLI automation and client handoff mode.

### Bottom-Up TAM / SAM / SOM Table

| Metric | Formula & Assumptions | Value | Tag |
| :--- | :--- | :--- | :--- |
| **Base Universe** | Live active WooCommerce stores (7M+ total plugin installs) | 4,100,000 stores | `[Verified Fact]` |
| **TAM** | 8% of live WooCommerce/ACF sites needing structured CSV/XML ops (328,000) × $79/yr | **$25.91M / yr** | `[Bottom-Up Estimate]` |
| **SAM** | Agencies & mid-market Woo stores paying for Pro/Agency import-export (anchored by WP All Import's 200k+ installs × ~10% paid + adjacent = 35,000 buyers) × $119/yr blended ARPU | **$4.17M / yr** | `[Bottom-Up Estimate]` |
| **Year-1 SOM** | 1.0%–2.0% of SAM (350–700 paying accounts) × $119/yr | **$41.7k–$83.3k ARR** | `[Unvalidated Hypothesis]` |

### Retention Loop vs. Churn Risk
- **6-Month Fix-Once Churn Cliff Flag: MODERATE–HIGH.** Single-site buyers frequently buy for a one-off store rebuild or ACF migration and cancel before annual renewal (or request refunds within 30–90 days). Agency buyers retain longer if used across recurring client builds and scheduled supplier CSV feeds, but annual ARPU ($79–$149/yr) is low.

### Day-1 MoR Stack & Gross Margin
- **MoR Rail:** WordPress.org has no native billing. Use **Paddle** (`5% + $0.50` flat per transaction `[Verified Fact]`), **Polar.sh** (`5% + $0.50` starter + `1.5%` non-US `[Verified Fact]`), or **Dodo Payments** (`4% + $0.40` US + `1.5%` intl + `0.5%` subscription `[Verified Fact]`). *(Lemon Squeezy wound down and is excluded.)*
- **Variable COGS:** Execution runs on the customer's WordPress PHP server; vendor infra is only license-key validation + update server (~$0.10/user/mo or $1.20/yr) `[Bottom-Up Estimate]`.
- **Gross Margin (Pro @ $79/yr via Paddle):** `$79.00 - $4.45 (5% + $0.50) - $1.20 (infra) = $73.35 net` → **92.8% Gross Margin** `[Bottom-Up Estimate]` (high %, but low absolute dollar contribution per customer).

### Scores (`0–10`)
- **Demand:** 7.5 | **Severity:** 6.5 | **Frequency/Retention:** 5.0 | **Pricing/MoR:** 6.0 | **Tech Feasibility:** 8.0 | **Timing:** 6.5

---

## 4. `C7-CAND-07` — Atlassian Cloud PDF/Word Exporter Breakage & Export Caps (Better PDF, Xporter)

### Buyer vs. User & WTP Proof
- **User:** Engineering manager, Scrum master, QA/compliance lead, or Jira admin exporting release notes, audit trails, and sprint reports.
- **Buyer & Budget Line:** VP Engineering, IT Procurement, or Atlassian Org Admin on corporate card/Atlassian invoice. Replaces Better PDF Exporter (**~3,100–4,100 installs** `[Verified Fact]`, charging **~$69.80/mo** for 20 users, **~$174.50/mo** for 50 users, **~$349/mo** for 100 users, **~$884/mo** for 500 users `[Verified Fact]`) or Xporter (**2,400+ Cloud installs** `[Verified Fact]`).
- **WTP Classification:** **`Strong`**. Enterprise and mid-market Jira Cloud orgs already pay $175–$1,429+/mo `[Verified Fact]` for PDF/Word document generation and actively complain in reviews about 350-issue export caps, broken pagination, and 10-schedule limits `[Verified Fact]`.

### Pricing Hypothesis
- **Free ($0):** 1–10 Jira Cloud users (standard Atlassian Marketplace free tier `[Verified Fact]`).
- **Pro ($2.00/seat/mo):** e.g., $100/mo at 50 seats, $200/mo at 100 seats (~43% below Better PDF Exporter's $174.50–$349/mo `[Verified Fact]`); zero 350-issue caps, deterministic pagination/table headers.
- **Enterprise ($3.00/seat/mo):** Unlimited scheduled exports (no 10-schedule cap), custom Word/PDF branding templates, SOC2/audit watermarking.

### Bottom-Up TAM / SAM / SOM Table

| Metric | Formula & Assumptions | Value | Tag |
| :--- | :--- | :--- | :--- |
| **Base Universe** | Total Atlassian customers globally | 300,000+ customers | `[Verified Fact]` |
| **TAM** | 10% of customers (>10 seats) needing formal Jira PDF/Word compliance or client reports (30,000 orgs) × $1,800/yr ($150/mo avg) | **$54.00M / yr** | `[Bottom-Up Estimate]` |
| **SAM** | 2.5% of customers (>10 seats) actively buying Marketplace PDF/Word exporters (7,500 orgs; anchored by ~5,500–6,500 combined Better PDF + Xporter installs `[Verified Fact]`) × $2,100/yr blended ARPU ($175/mo) | **$15.75M / yr** | `[Bottom-Up Estimate]` |
| **Year-1 SOM** | 0.5%–1.0% of SAM (38–75 paying orgs) × $2,100/yr | **$79.8k–$157.5k ARR** | `[Unvalidated Hypothesis]` |

### Retention Loop vs. Churn Risk
- **6-Month Fix-Once Churn Cliff Flag: NONE.**
- **Recurring Trigger:** Bi-weekly sprint sign-offs, monthly client billing/status packets, quarterly ISO/SOC2 compliance audits, and release-note generation. Custom Word/PDF templates create strong workflow lock-in.

### Day-1 MoR Stack & Gross Margin
- **MoR Rail:** Native **Atlassian Marketplace Billing (Forge)**. Forge-native apps pay **0% revenue share on the first $1,000,000** in lifetime Forge revenue (`16%–17%` standard Forge rev share thereafter, vs. `20%–25%` for legacy Connect apps) `[Verified Fact]`. Atlassian handles global VAT/GST, invoicing, and procurement.
- **Variable COGS:** Forge compute + async headless PDF/Word rendering worker (e.g., Typst/WeasyPrint/Chromium) (~$5.00/org/mo) `[Bottom-Up Estimate]`.
- **Gross Margin (Blended @ $150/mo, <$1M Forge tier):** `$150.00 - $5.00 (infra) = $145.00 net` → **96.7% Gross Margin** `[Bottom-Up Estimate]` (remains **~80%+** even after crossing $1M lifetime revenue at 16–17% Forge share).

### Scores (`0–10`)
- **Demand:** 7.5 | **Severity:** 8.0 | **Frequency/Retention:** 8.5 | **Pricing/MoR:** 9.0 | **Tech Feasibility:** 7.0 *(Forge execution/timeout constraints require careful async rendering architecture)* | **Timing:** 8.5 *(Atlassian Connect-to-Forge push + 0% first-$1M Forge incentive)*

---

## Final Commercial Recommendation
1. **Top Pick — `C7-CAND-02` (Shopify Supplier & POS Inventory Sync):** Best combination of large addressable SAM ($15.62M/yr), proven WTP, **zero 6-month churn cliff** (hourly/daily automated loop), and **0% rev-share Shopify Billing** on the first $1M.
2. **Runner-Up (Highest ACV) — `C7-CAND-07` (Atlassian Forge PDF/Word Exporter):** Needs only ~50 paying orgs to cross $100k ARR, has zero churn cliff, and benefits from Atlassian's **0% first-$1M Forge** incentive, provided async large-export rendering fits cleanly within Forge constraints.
3. **Caution — `C7-CAND-01` (Matrixify wedge):** Strong WTP, but must strictly target *ongoing scheduled catalog ops* to avoid the severe one-time migration churn cliff.
4. **Deprioritize — `C7-CAND-03` (WordPress WP All Import wedge):** Lowest ARPU, highest support/refund friction, off-platform MoR overhead, and one-off migration churn.
