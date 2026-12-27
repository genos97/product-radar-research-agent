# Cycle 08 — Commercial & MoR Evaluation Dossier

**Analyst:** `product-radar-commercial-mor`
**Date:** 2026-12-26
**Scope:** WTP Proof, Bottom-Up TAM/SAM/SOM, Retention vs. 6-Month Churn Cliff, Day-1 MoR Stack & Gross Margin (Paddle / Polar.sh / Dodo Payments / Shopify App Store; noting Lemon Squeezy wound down).

---

## Executive Comparison & Ranking

| Rank | ID | Candidate | WTP | Year-1 SOM (ARR) | 6-Mo Churn Cliff? | Day-1 MoR Rail | Est. Gross Margin | Composite Score |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **1** | `C8-CAND-10` | QBO/Synder/A2X Payout & Tax-Code Ledger Sync | **Strong** | $122.1k–$244.3k | **No** (Daily payouts + fiscal-year lock-in) | Shopify App Store (`0%` first $1M + `2.9%` proc.) | **~91.9%** | **8.4 / 10** |
| **2** | `C8-CAND-05` | Post-Sage Inventory Forecasting & Stocky Sunset Replacement | **Strong** | $98.4k–$196.8k | **No** (Weekly PO & restock loop) | Shopify App Store (`0%` first $1M + `2.9%` proc.) | **~92.0%** | **8.3 / 10** |
| **3** | `C8-CAND-06` | Zero-Backorder-Tax & BOM/Bundle Forecasting (`Fabrikatör` wedge) | **Strong** | $58.0k–$115.1k | **No** (BOM + PO history lock-in) | Shopify App Store (`0%` first $1M + `2.9%` proc.) | **~93.0%** | **7.6 / 10** |
| **4** | `C8-CAND-03` | 3PL/WMS Order Guardrail & Sync Firewall (`ShipHero` wedge) | **Strong** (narrow base) | $36.8k–$73.6k | **Low–Mod** (Always-on guardrail; platform patch risk) | Shopify App Store (`0%` first $1M + `2.9%` proc.) | **~93.0%** | **6.8 / 10** |

---

## 1. `C8-CAND-10` — QuickBooks Online Price Tripling, Paywalled Tax-Code Mapping & Broken Ecommerce Ledger Sync

### Buyer vs. User & WTP Proof
- **User:** E-commerce bookkeeper, CPA, or store owner reconciling Shopify/marketplace payouts and sales tax liabilities into QuickBooks Online (QBO) or Xero.
- **Buyer & Budget Line:** Merchant owner (or accounting firm passing through software fees) paying via the Shopify Bill. Replaces A2X, Synder, or manual bookkeeping cleanup hours.
- **WTP Classification:** **`Strong`**.
  - **A2X** holds **360+ reviews (4.9★)** on the Shopify App Store `[Verified Fact]`, charging **$29/mo** (Mini, ~200 orders/mo, 1 store), **$49/mo** (Starter, ~1,000 orders/mo), **$69/mo** (Standard, ~5,000 orders/mo), and **$99/mo** (Premium, ~10,000 orders/mo), with separate multi-channel/order-tier upgrades `[Verified Fact]`.
  - **Synder** holds **220+ reviews (4.7★)** `[Verified Fact]`, starting around **$65/mo** (Basic, up to 500 transactions/mo, 2 integrations) `[Verified Fact]`.
  - **Finaloop** holds **~75–76 reviews (4.8★)** `[Verified Fact]` as a full QBO+bookkeeper replacement.
  - Meanwhile, **QuickBooks Online** standard base pricing has climbed to **$38/mo** (Simple Start), **$85/mo** (Essentials), **$140/mo** (Plus), and **$340/mo** (Advanced) `[Verified Fact]`, squeezing SMB margins and fueling backlash against add-on sync taxes and dropped Black Friday payouts.

### Pricing Hypothesis
- **Free ($0):** Up to 50 orders/mo, payout-to-bank deposit preview, and read-only tax-code mapping audit.
- **Pro ($29/mo flat):** Up to 2,500 orders/mo, Shopify + PayPal/Stripe payout reconciliation, native QBO/Xero tax-code & clearing-account mapping, zero dropped-payout alerts.
- **Multi-Channel ($59/mo flat):** Up to 10,000 orders/mo, Shopify + Amazon/TikTok/Etsy included with zero per-channel add-on taxes, automated COGS journal entries, accountant seat access.

### Bottom-Up TAM / SAM / SOM Table

| Metric | Formula & Assumptions | Value | Tag |
| :--- | :--- | :--- | :--- |
| **Base Universe** | Live active Shopify stores globally (Store Leads 2026) / Intuit Online Ecosystem paying customers (FY26) | 3,480,494 Shopify stores / 8.9M Intuit customers | `[Verified Fact]` |
| **TAM** | 10% of live Shopify stores using QBO/Xero for formal payout/tax bookkeeping (348,049 stores) × $348/yr ($29/mo) | **$121.12M / yr** | `[Bottom-Up Estimate]` |
| **SAM** | 1.5% of live Shopify stores actively paying for e-commerce accounting connectors (52,207 stores) × $468/yr blended ARPU ($39/mo) | **$24.43M / yr** | `[Bottom-Up Estimate]` |
| **Year-1 SOM** | 0.5%–1.0% of SAM (261–522 paying stores) × $468/yr | **$122.1k–$244.3k ARR** | `[Unvalidated Hypothesis]` |

### Retention Loop vs. Churn Risk
- **Recurring Retention Trigger:** Every Shopify/gateway payout (every 1–3 days), monthly P&L close, and quarterly sales-tax/VAT filing.
- **6-Month Fix-Once Churn Cliff:** **No.** Accounting connectors have the lowest churn in SMB SaaS because switching mid-fiscal-year risks breaking the Chart of Accounts, historical tax liabilities, and bank reconciliation continuity.

### Day-1 MoR Stack & Gross Margin
- **MoR Rail:** Native **Shopify App Store Billing** (`0%` rev share on first $1M lifetime gross app revenue + `2.9%` payment processing; `15%` after $1M) `[Verified Fact]`. If expanding to standalone Xero/QBO accounting firms outside Shopify, use **Paddle**, **Polar.sh**, or **Dodo Payments** (Lemon Squeezy wound down).
- **Variable COGS:** Payout/order sync workers, QBO/Xero API polling & idempotency ledger, Postgres (~$1.50/active store/mo) `[Bottom-Up Estimate]`.
- **Gross Margin (Pro @ $29/mo):** `$29.00 - $0.84 (2.9% proc.) - $1.50 (infra) = $26.66 net` → **91.9% Gross Margin** `[Bottom-Up Estimate]` (clears ≥80% floor).

### Scores (`0–10`)
- **Demand:** 9.0 | **Severity:** 8.5 | **Frequency/Retention:** 9.5 | **Pricing/MoR:** 9.0 | **Tech Feasibility:** 7.5 | **Timing:** 8.0 *(QBO price hikes + Synder sync/tax friction; note A2X 4.9★ incumbent quality requires sharp pricing/UX wedge)*

---

## 2. `C8-CAND-05` — Post-Acquisition Inventory Forecasting Price Hikes & Sync Breakage (Inventory Planner by Sage)

### Buyer vs. User & WTP Proof
- **User:** Inventory/purchasing manager, merchandiser, or DTC store owner creating Purchase Orders (POs) and managing stockouts/overstock.
- **Buyer & Budget Line:** Merchant owner or COO paying via the Shopify Bill. Replaces Inventory Planner by Sage, Prediko, or orphaned Stocky workflows.
- **WTP Classification:** **`Strong`**.
  - **Inventory Planner by Sage** holds **~154 reviews (4.3★)** `[Verified Fact]`. Post-Sage acquisition, pricing shifted to custom GMV-scaled quotes with a **~$245–$300/mo baseline floor** for multi-channel setups (`~$120/mo` legacy Essentials, `$1,000+/mo` enterprise) `[Verified Fact]`, triggering public 1-star backlash over price hikes and late-2025 sync breakages `[Verified Fact]`.
  - **Prediko** holds **~271 reviews (4.9★)** `[Verified Fact]`, charging **$49/mo** (<$100k TTM revenue) scaling through **$119/mo**, **$199/mo**, and **$349/mo** `[Verified Fact]`.
  - **Timing Catalyst:** Shopify removed **Stocky** from the App Store on Feb 2, 2026 and **completely sunsetted it on Aug 31, 2026** `[Verified Fact]`, leaving <$5M GMV merchants without native automated reorder triggers or dynamic average-cost PO workflows `[Verified Fact]`.

### Pricing Hypothesis
- **Free ($0):** Up to 50 SKUs, 7-day replenishment preview, 1 PO/mo, one-click Stocky CSV import.
- **Pro ($49/mo flat):** Unlimited SKUs & POs up to $2M GMV, Stocky migration wizard, automated reorder alerts, supplier lead-time tracking, zero GMV surprise hikes.
- **Growth ($99/mo flat):** Up to $5M GMV, multi-warehouse allocation, seasonality/trend forecasting, vendor portal PO emails.

### Bottom-Up TAM / SAM / SOM Table

| Metric | Formula & Assumptions | Value | Tag |
| :--- | :--- | :--- | :--- |
| **Base Universe** | Live active Shopify stores globally (Store Leads 2026) | 3,480,494 stores | `[Verified Fact]` |
| **TAM** | 5% of live stores carrying multi-SKU physical inventory needing PO/demand planning (174,025 stores) × $588/yr ($49/mo) | **$102.33M / yr** | `[Bottom-Up Estimate]` |
| **SAM** | 0.8% of live stores actively paying for forecasting or displaced by Stocky's Aug 2026 sunset (27,844 stores) × $708/yr blended ARPU ($59/mo) | **$19.71M / yr** | `[Bottom-Up Estimate]` |
| **Year-1 SOM** | 0.5%–1.0% of SAM (139–278 paying stores) × $708/yr | **$98.4k–$196.8k ARR** | `[Unvalidated Hypothesis]` |

### Retention Loop vs. Churn Risk
- **Recurring Retention Trigger:** Weekly/bi-weekly PO replenishment runs, daily low-stock/stockout alerts, and seasonal open-to-buy planning.
- **6-Month Fix-Once Churn Cliff:** **No.** Demand forecasting and vendor PO history compound in accuracy over time, creating strong operational lock-in.

### Day-1 MoR Stack & Gross Margin
- **MoR Rail:** Native **Shopify App Store Billing** (`0%` first $1M + `2.9%` processing) `[Verified Fact]`.
- **Variable COGS:** Daily Shopify order/SKU syncs, statistical/time-series forecasting compute (CPU-bound, no heavy LLM dependency), Postgres (~$2.50/active store/mo) `[Bottom-Up Estimate]`.
- **Gross Margin (Pro @ $49/mo):** `$49.00 - $1.42 (2.9% proc.) - $2.50 (infra) = $45.08 net` → **92.0% Gross Margin** `[Bottom-Up Estimate]` (clears ≥80% floor).

### Scores (`0–10`)
- **Demand:** 8.5 | **Severity:** 8.0 | **Frequency/Retention:** 8.5 | **Pricing/MoR:** 9.0 | **Tech Feasibility:** 7.5 | **Timing:** 9.5 *(Stocky Aug 31, 2026 sunset + Sage $245+/mo pricing backlash)*

---

## 3. `C8-CAND-06` — Backorder Usage Taxes, Bundle Forecasting & Raw-Material PO Gaps (Fabrikatör / Prediko)

### Buyer vs. User & WTP Proof
- **User:** Supply chain / operations lead at DTC brands selling kitted bundles, light-manufactured goods (CPG, cosmetics, apparel, food/bev), or running frequent backorders/pre-orders.
- **Buyer & Budget Line:** Merchant owner / Ops Director paying via the Shopify Bill. Replaces Fabrikatör or Prediko.
- **WTP Classification:** **`Strong`** (within a narrower sub-segment).
  - **Fabrikatör** holds **~112–114 reviews (4.8★)** `[Verified Fact]`, charging **$79–$199+/mo** base plans plus **$0.75 per backorder/pre-order** after 50 free/mo `[Verified Fact]`. A brand processing 500 backorders/mo pays an extra `$337.50/mo` in usage taxes alone.
  - **Prediko** holds **~271 reviews (4.9★)** `[Verified Fact]` at **$49–$349/mo** `[Verified Fact]`, validating strong WTP for SKU/PO planning, though BOM/raw-material depth is a specialized subset of the broader Stocky-replacement market (`C8-CAND-05`).

### Pricing Hypothesis
- **Free ($0):** Up to 25 bundles/BOMs, 10 backorders/mo, read-only raw-material shortfall preview.
- **Pro ($49/mo flat):** Unlimited bundles & multi-level BOMs, **$0/backorder** (unlimited backorders/pre-orders), raw-material PO generation.
- **Scale ($119/mo flat):** Multi-warehouse component allocation, supplier MOQ/lead-time optimization, 3PL/ERP webhook sync.

### Bottom-Up TAM / SAM / SOM Table

| Metric | Formula & Assumptions | Value | Tag |
| :--- | :--- | :--- | :--- |
| **Base Universe** | Live active Shopify stores globally (Store Leads 2026) | 3,480,494 stores | `[Verified Fact]` |
| **TAM** | 2.5% of live stores with kitting/bundles, light manufacturing BOMs, or backorder workflows (87,012 stores) × $588/yr ($49/mo) | **$51.16M / yr** | `[Bottom-Up Estimate]` |
| **SAM** | 0.4% of live stores actively seeking BOM + backorder-capable planning (13,922 stores) × $828/yr blended ARPU ($69/mo) | **$11.53M / yr** | `[Bottom-Up Estimate]` |
| **Year-1 SOM** | 0.5%–1.0% of SAM (70–139 paying stores) × $828/yr | **$58.0k–$115.1k ARR** | `[Unvalidated Hypothesis]` |

### Retention Loop vs. Churn Risk
- **Recurring Retention Trigger:** Every backorder/bundle order triggers component-level inventory deduction and raw-material PO reorder checks.
- **6-Month Fix-Once Churn Cliff:** **No.** Multi-level BOM recipes and `$0/backorder` economics *reward* scaling brands for staying rather than taxing them out.

### Day-1 MoR Stack & Gross Margin
- **MoR Rail:** Native **Shopify App Store Billing** (`0%` first $1M + `2.9%` processing) `[Verified Fact]`.
- **Variable COGS:** Real-time order webhook listeners, BOM explosion engine, Postgres (~$2.00/active store/mo) `[Bottom-Up Estimate]`.
- **Gross Margin (Pro @ $49/mo):** `$49.00 - $1.42 (2.9% proc.) - $2.00 (infra) = $45.58 net` → **93.0% Gross Margin** `[Bottom-Up Estimate]` (clears ≥80% floor).

### Scores (`0–10`)
- **Demand:** 7.0 | **Severity:** 8.0 | **Frequency/Retention:** 8.5 | **Pricing/MoR:** 9.0 | **Tech Feasibility:** 7.5 | **Timing:** 7.5 *(Note: Strongest as a feature wedge inside `C8-CAND-05` rather than a standalone narrow app)*

---

## 4. `C8-CAND-03` — 3PL/WMS Unauthorized Order Edits, Cancellations & Non-US Sync Corruption (ShipHero)

### Buyer vs. User & WTP Proof
- **User:** Ecommerce Ops Manager, Warehouse Lead, or CX Lead managing Shopify orders syncing into ShipHero (or similar 3PL/WMS).
- **Buyer & Budget Line:** Operations Director / Merchant Owner paying via the Shopify Bill. Supplements ShipHero WMS.
- **WTP Classification:** **`Strong` (for affected enterprise/mid-market stores, but narrow addressable base)**.
  - **ShipHero** WMS starts at **$15,000/yr** + **$5,000 onboarding** `[Verified Fact]`, proving its merchants have substantial logistics budgets and severe financial exposure when unauthorized edits, accidental batch cancellations, or non-US order syncs corrupt warehouse inventory.
  - However, ShipHero holds only **~120 reviews (4.2★)** on the Shopify App Store `[Verified Fact]`, indicating a much smaller Shopify installed base (a few thousand merchants globally) compared to accounting or forecasting apps.

### Pricing Hypothesis
- **Free ($0):** Read-only sync audit log & dry-run firewall rules on last 100 orders.
- **Pro ($49/mo flat):** Real-time order-edit/cancellation lock, non-US order routing/exclusion firewall, instant Slack/email alerts before warehouse ingestion.
- **Team ($149/mo flat):** Multi-warehouse/3PL rules, automated Operator Hold / rollback workflows, role-based approval & compliance audit trail.

### Bottom-Up TAM / SAM / SOM Table

| Metric | Formula & Assumptions | Value | Tag |
| :--- | :--- | :--- | :--- |
| **Base Universe** | Live active Shopify stores / Shopify Plus distinct merchants (Store Leads 2026) | 3,480,494 stores / ~58,120 Plus merchants | `[Verified Fact]` |
| **TAM** | 58,120 high-volume Plus/3PL-scale merchants × $588/yr ($49/mo) | **$34.17M / yr** | `[Bottom-Up Estimate]` |
| **SAM** | 0.3% of live stores running ShipHero/enterprise 3PL-WMS connectors with edit/sync friction (10,441 stores) × $708/yr blended ARPU ($59/mo) | **$7.39M / yr** | `[Bottom-Up Estimate]` |
| **Year-1 SOM** | 0.5%–1.0% of SAM (52–104 paying stores) × $708/yr *(narrower if ShipHero-only)* | **$36.8k–$73.6k ARR** | `[Unvalidated Hypothesis]` |

### Retention Loop vs. Churn Risk
- **Recurring Retention Trigger:** Continuous daily order ingestion, post-checkout CX edits, cancellations, and cross-border routing checks.
- **6-Month Fix-Once Churn Cliff:** **Low–Moderate.** Always-on middleware does not suffer a fix-once cliff, **but** carries high **platform-patch risk**: if ShipHero improves its native Operator Hold / permission toggles or merchants adopt upstream order-editing apps, the standalone firewall wedge narrows.

### Day-1 MoR Stack & Gross Margin
- **MoR Rail:** Native **Shopify App Store Billing** (`0%` first $1M + `2.9%` processing) `[Verified Fact]`.
- **Variable COGS:** Webhook/API proxy workers, rule evaluation engine, Postgres audit logs (~$2.00/active store/mo) `[Bottom-Up Estimate]`.
- **Gross Margin (Pro @ $49/mo):** `$49.00 - $1.42 (2.9% proc.) - $2.00 (infra) = $45.58 net` → **93.0% Gross Margin** `[Bottom-Up Estimate]` (clears ≥80% floor).

### Scores (`0–10`)
- **Demand:** 5.5 | **Severity:** 8.5 | **Frequency/Retention:** 8.0 | **Pricing/MoR:** 8.5 | **Tech Feasibility:** 7.0 | **Timing:** 6.0

---

## Commercial Synthesis & Recommendation
1. **Top Commercial Picks (`C8-CAND-10` & `C8-CAND-05`):** Both clear **$98k–$244k Year-1 SOM**, **>91% gross margins**, **0% Shopify App Store rev share on the first $1M**, and **zero 6-month fix-once churn cliff**.
2. **Merge `C8-CAND-06` into `C8-CAND-05`:** Offering `$0/backorder` + bundle/BOM PO support as the *Growth/Scale* differentiation inside `C8-CAND-05` captures the Aug 2026 Stocky-sunset wave while immediately undercutting Fabrikatör's `$0.75/backorder` tax and Sage's `$245+/mo` floor.
3. **Deprioritize `C8-CAND-03` as a standalone SaaS:** High severity per incident, but the ShipHero-centric SAM ($7.39M, ~120 Shopify reviews) is too narrow for Year-1 indie SOM unless generalized to all Shopify-to-3PL order-editing firewalls.
