# Cycle 10 — Commercial & MoR Evaluation Dossier

**Analyst:** `product-radar-commercial-mor`
**Date:** 2026-12-26
**Scope:** WTP Proof, Bottom-Up TAM/SAM/SOM, Retention vs. 6-Month Churn Cliff, Day-1 MoR Stack & Gross Margin (Shopify App Store Billing API; noting Lemon Squeezy wound down).

---

## Executive Comparison & Ranking

| Rank | ID | Candidate | WTP | Year-1 SOM (ARR) | 6-Mo Churn Cliff? | Day-1 MoR Rail | Est. Gross Margin | Composite Score |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **1** | `C10-CAND-09` | Shopify High-Volume Shipping Rules Predatory Re-Pricing & Feed Conflicts | **Strong** | $60.2k–$120.4k | **No** (Checkout shipping infra + annual carrier GRI updates) | Shopify App Store (`0%` first $1M + `2.9%` proc.) | **~91.5%** | **8.6 / 10** |
| **2** | `C10-CAND-04` | Shopify Custom Bundle Builder Paywalled Essentials & Workflow Lockout | **Strong** | $59.9k–$119.3k | **No** (Live BYOB product pages & AOV funnels) | Shopify App Store (`0%` first $1M + `2.9%` proc.) | **~93.3%** | **8.3 / 10** |
| **3** | `C10-CAND-08` | Shopify Dimensional Box-Packing Rate Inaccuracy & Idle Plan Billing | **Strong** | $23.9k–$47.7k | **No** (Every multi-item checkout; seasonal pause risk) | Shopify App Store (`0%` first $1M + `2.9%` proc.) | **~90.9%** | **7.6 / 10** |

---

## 1. `C10-CAND-09` — Shopify High-Volume Shipping Rules Predatory Re-Pricing & Feed Conflicts

### Buyer vs. User & WTP Proof
- **User:** Ecommerce Operations / Logistics Manager configuring conditional checkout rates, multi-origin routing, and Google Merchant Center shipping feeds.
- **Buyer & Budget Line:** Store Owner or VP of Ecommerce paying via the monthly Shopify Bill. Replaces Intuitive Shipping or ShipperHQ, protecting gross margin against under-quoted shipping on oversized, fragile, or multi-origin carts.
- **WTP Classification:** **`Strong`**.
  - **Intuitive Shipping** holds **500+ reviews (~4.9★)** on the Shopify App Store `[Verified Fact]` and charges **$70/mo** (500 orders), **$150/mo** (2,000 orders), and **$300/mo** (5,000 orders), plus **$499+ White Glove** setup `[Verified Fact]`.
  - **ShipperHQ** holds **4.6+★** on the Shopify App Store `[Verified Fact]` and charges **$75/mo** (Essentials, ~200 orders), **$350/mo** (Standard), and **$600/mo** (Advanced) `[Verified Fact]`.
  - High-volume merchants already pay $70–$350+/mo without flinching on value, but actively churn when hit by predatory reinstall price hikes, strict order-tier cliffs, and support paywalls.

### Pricing Hypothesis
- **Free ($0):** Sandbox/dev stores + up to 50 orders/mo using native Shopify Delivery Customization Functions (hide/rename/reorder existing rates).
- **Pro ($39/mo flat):** Up to 2,500 orders/mo (undercuts Intuitive Shipping's $150/mo 2,000-order tier by 74%), unlimited rule scenarios, Google Channel shipping-feed parity sync, zero support paywalls.
- **Scale ($89/mo flat):** Unlimited order volume (no reinstall price hikes), multi-origin CarrierService API rate blending, priority migration/onboarding included.

### Bottom-Up TAM / SAM / SOM Table

| Metric | Formula & Assumptions | Value | Tag |
| :--- | :--- | :--- | :--- |
| **Base Universe** | Live active Shopify stores globally (Store Leads 2025–2026: 2.8M–3.4M; using 3.4M) | 3,400,000 stores | `[Verified Fact]` |
| **CCS-Eligible Universe** | ~20% of live stores on Grow (annual or +$20/mo CCS add-on), Advanced, or Shopify Plus (~79k+ Plus domains) | 680,000 stores | `[Bottom-Up Estimate]` |
| **TAM** | 10% of CCS-eligible stores shipping complex/multi-origin/oversized/perishable SKUs (68,000 stores) × $468/yr ($39/mo) | **$31.82M / yr** | `[Bottom-Up Estimate]` |
| **SAM** | 2.5% of CCS-eligible stores actively paying for advanced shipping-rule engines (17,000 stores) × $708/yr blended ARPU ($59/mo) | **$12.04M / yr** | `[Bottom-Up Estimate]` |
| **Year-1 SOM** | 0.5%–1.0% of SAM (85–170 paying stores) × $708/yr | **$60.2k–$120.4k ARR** | `[Unvalidated Hypothesis]` |

### Retention Loop vs. Churn Risk
- **Recurring Retention Trigger:** Every checkout rate request, annual carrier General Rate Increase (GRI), new SKU/warehouse launch, and Google Merchant Center feed audit.
- **6-Month Fix-Once Churn Cliff:** **No.** Shipping rules are live checkout infrastructure; once configured and synced to Google feeds, switching costs are high and ongoing catalog/carrier changes require continuous rule maintenance.

### Day-1 MoR Stack & Gross Margin
- **MoR Rail:** Native **Shopify App Store Billing API** (`0%` rev share on first $1M lifetime gross app revenue tracked from Jan 1, 2025 + `2.9%` processing fee; `15%` above $1M) `[Verified Fact]`.
- **Variable COGS:** Low-latency CarrierService callback compute (must meet Shopify's 3–10s timeout) + Redis rate cache + Postgres (~$2.20/active store/mo) `[Bottom-Up Estimate]`.
- **Gross Margin (Pro @ $39/mo):** `$39.00 - $1.13 (2.9% proc.) - $2.20 (infra) = $35.67 net` → **91.5% Gross Margin** `[Bottom-Up Estimate]` (Scale @ $89/mo: **~94.6%**; clears ≥80% floor).

### Scores (`0–10`)
- **Demand:** 8.5 | **Severity:** 9.0 | **Frequency/Retention:** 9.5 | **Pricing/MoR:** 9.0 | **Tech Feasibility:** 7.5 | **Timing:** 8.0 *(Shopify 2026-10 Admin API CarrierService profile unbundling + Delivery Customization Functions maturity)*

---

## 2. `C10-CAND-04` — Shopify Custom Bundle Builder Paywalled Essentials & Workflow Lockout

### Buyer vs. User & WTP Proof
- **User:** Merchandising / Growth Manager building Build-Your-Own-Box (BYOB), gift-box, and mix-and-match AOV funnels.
- **Buyer & Budget Line:** Store Owner / Head of Growth paying via the Shopify Bill. Replaces Bundle Builder ($25–$99/mo) or Easy Bundles ($29–$99+/mo), funded directly from AOV lift.
- **WTP Classification:** **`Strong`**.
  - **Bundle Builder** (by Eight) tiers from **~$25/mo to $99/mo** `[Verified Fact]`.
  - Category leader **Easy Bundles** holds **1,500+ reviews (4.9★)** `[Verified Fact]` and charges **$29/mo** (up to $3k/mo bundle sales), **$49/mo** (up to $5k/mo), and **$99/mo** (up to $10k/mo) `[Verified Fact]`.
  - Revenue-capped pricing creates intense friction: merchants resent paying a "success tax" as bundle GMV grows, yet proven WTP at $29–$59/mo flat is undeniable.

### Pricing Hypothesis
- **Free ($0):** Up to 3 active bundles or $500/mo bundle GMV, native Theme App Extension.
- **Pro ($29/mo flat):** Unlimited bundles, **zero bundle-revenue caps**, Cart Transform Function native checkout expansion, ADA-compliant UI, zero cart-button hijacking.
- **Growth ($59/mo flat):** Multi-step gift-box builder, subscription-bundle compatibility, custom CSS/headless hooks, bundle margin analytics.

### Bottom-Up TAM / SAM / SOM Table

| Metric | Formula & Assumptions | Value | Tag |
| :--- | :--- | :--- | :--- |
| **Base Universe** | Live active Shopify stores globally (Store Leads 2025–2026) | 3,400,000 stores | `[Verified Fact]` |
| **TAM** | 12% of live stores in CPG, cosmetics, food/bev, or gifting suited for BYOB/custom bundles (408,000 stores) × $348/yr ($29/mo) | **$141.98M / yr** | `[Bottom-Up Estimate]` |
| **SAM** | 1.5% of live stores actively paying for dedicated BYOB/custom bundle builders (51,000 stores) × $468/yr blended ARPU ($39/mo) | **$23.87M / yr** | `[Bottom-Up Estimate]` |
| **Year-1 SOM** | 0.25%–0.5% of SAM (128–255 paying stores; conservative share due to crowded ASO category) × $468/yr | **$59.9k–$119.3k ARR** | `[Unvalidated Hypothesis]` |

### Retention Loop vs. Churn Risk
- **Recurring Retention Trigger:** Every bundle checkout, seasonal gift-box campaign (BFCM, holidays), and SKU/inventory rotation.
- **6-Month Fix-Once Churn Cliff:** **No.** Uninstalling breaks live BYOB landing pages, active ad destinations, and Cart Transform SKU expansion.

### Day-1 MoR Stack & Gross Margin
- **MoR Rail:** Native **Shopify App Store Billing API** (`0%` first $1M lifetime + `2.9%` processing) `[Verified Fact]`.
- **Variable COGS:** Cart Transform Functions execute on Shopify's edge; app backend manages bundle configs, inventory webhooks, and CDN assets (~$1.10/active store/mo) `[Bottom-Up Estimate]`.
- **Gross Margin (Pro @ $29/mo):** `$29.00 - $0.84 (2.9% proc.) - $1.10 (infra) = $27.06 net` → **93.3% Gross Margin** `[Bottom-Up Estimate]` (clears ≥80% floor).

### Scores (`0–10`)
- **Demand:** 9.0 | **Severity:** 7.5 | **Frequency/Retention:** 9.0 | **Pricing/MoR:** 9.0 | **Tech Feasibility:** 8.0 | **Timing:** 7.5 *(Cart Transform Function maturity vs. legacy draft-order/cart-hijack incumbents, though category is crowded)*

---

## 3. `C10-CAND-08` — Shopify Dimensional Box-Packing Rate Inaccuracy & Idle Plan Billing

### Buyer vs. User & WTP Proof
- **User:** Warehouse / Fulfillment Manager maintaining SKU dimensions, box inventories, and packing rules.
- **Buyer & Budget Line:** Store Owner paying via the Shopify Bill. Replaces Boxify to stop losing $5–$25 per multi-item order on carrier dimensional-weight (DIM) miscalculations.
- **WTP Classification:** **`Strong`** (narrower niche).
  - **Boxify** holds **140+ reviews** on the Shopify App Store `[Verified Fact]` and charges **$19/mo** (250 calcs), **$39/mo** (750 calcs), and **$69/mo+** (Professional, scaling to $100–$250/mo for high-volume stores) `[Verified Fact]`.
  - Merchants with fragile, oversized, or multi-SKU orders pay willingly when accuracy is proven, though CarrierService API (CCS) plan requirements gate out Basic Shopify stores.

### Pricing Hypothesis
- **Free ($0):** Sandbox / up to 50 calculations/mo + visual 3D box-split preview.
- **Pro ($29/mo; $0/mo auto-hibernate on idle months with 0 calcs):** Up to 1,500 calculations/mo, deterministic 3D cartonization, exact carrier-verified rates (UPS/FedEx/USPS/DHL).
- **Scale ($69/mo):** Up to 7,500 calculations/mo, multi-origin box pools, packing-slip box-split webhook/CSV export.

### Bottom-Up TAM / SAM / SOM Table

| Metric | Formula & Assumptions | Value | Tag |
| :--- | :--- | :--- | :--- |
| **Base Universe** | Live active Shopify stores globally (Store Leads 2025–2026) | 3,400,000 stores | `[Verified Fact]` |
| **CCS-Eligible Universe** | ~20% of live stores with CarrierService API enabled (Grow annual/+$20 add-on, Advanced, Plus) | 680,000 stores | `[Bottom-Up Estimate]` |
| **TAM** | 6% of CCS-eligible stores shipping multi-item dimensional/fragile parcels (40,800 stores) × $348/yr ($29/mo) | **$14.20M / yr** | `[Bottom-Up Estimate]` |
| **SAM** | 1.0% of CCS-eligible stores actively paying for standalone 3D cartonization apps (6,800 stores) × $468/yr blended ARPU ($39/mo) | **$3.18M / yr** | `[Bottom-Up Estimate]` |
| **Year-1 SOM** | 0.75%–1.5% of SAM (51–102 paying stores) × $468/yr | **$23.9k–$47.7k ARR** | `[Unvalidated Hypothesis]` |

### Retention Loop vs. Churn Risk
- **Recurring Retention Trigger:** Every multi-item checkout rate calculation and warehouse pick-pack box assignment.
- **6-Month Fix-Once Churn Cliff:** **No**, *but* **seasonal idle-month revenue dip**: offering $0 auto-hibernate eliminates angry churn/1-star reviews from seasonal merchants, trading off-season MRR for higher multi-year LTV.

### Day-1 MoR Stack & Gross Margin
- **MoR Rail:** Native **Shopify App Store Billing API** (`0%` first $1M lifetime + `2.9%` processing) `[Verified Fact]`.
- **Variable COGS:** 3D bin-packing compute + external carrier API proxy/caching + Postgres (~$1.80/active store/mo) `[Bottom-Up Estimate]`.
- **Gross Margin (Pro @ $29/mo):** `$29.00 - $0.84 (2.9% proc.) - $1.80 (infra) = $26.36 net` → **90.9% Gross Margin** `[Bottom-Up Estimate]` (clears ≥80% floor).

### Scores (`0–10`)
- **Demand:** 7.0 | **Severity:** 8.0 | **Frequency/Retention:** 8.5 | **Pricing/MoR:** 8.0 | **Tech Feasibility:** 7.5 | **Timing:** 6.5 *(Smaller standalone SAM; often bundled inside broader shipping-rule engines like `C10-CAND-09`)*
