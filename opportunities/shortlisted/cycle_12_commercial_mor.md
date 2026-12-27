# Cycle 12 — Commercial & MoR Evaluation Dossier

Evaluated candidates: `C12-CAND-01` (Shopify Subscriptions) and `C12-CAND-09` (Xero Multi-Entity Consolidation).
Assessment date: 2026-12-26. Note: Lemon Squeezy has wound down and is excluded from Day-1 MoR options.

---

## Executive Summary Comparison

| Candidate | WTP Classification | Bottom-Up SAM (Annual) | Realistic Y1 SOM | Day-1 MoR Rail | Gross Margin at Target Tier | Overall Commercial Viability |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **C12-CAND-01:** Shopify Subscriptions (Recharge / Skio Alternative) | **Strong** (verified recurring spend displaced) | **$48.6M – $102.6M** `[Bottom-Up Estimate]` | **$243K – $540K ARR** (150–300 paid stores @ $135–$150/mo blended ARPU) `[Bottom-Up Estimate]` | **Shopify App Store Billing** (native MoR: 0% rev share on first $1M lifetime gross revenue + 2.9% processing) `[Verified Fact]` | **~91% – 94%** (on Shopify Billing + webhook/worker infra) `[Bottom-Up Estimate]` | **High WTP, Crowded Wedge** (must out-execute Appstle's $0–$100/mo 0% tx fee tier on mid-market migration & memberships) |
| **C12-CAND-09:** Xero Multi-Entity Consolidation (Syft / Joiin / Fathom Alternative) | **Strong** (verified multi-entity add-on + Xero multi-org hike budget) | **$59.0M – $118.1M** `[Bottom-Up Estimate]` | **$180K – $360K ARR** (200–350 paid groups/firms @ $75–$85/mo blended ARPU) `[Bottom-Up Estimate]` | **Paddle** (`5% + $0.50`) or **Polar.sh** (`3.8% + $0.40` + `$20/mo` Pro); Xero XASS retired Mar 2026 `[Verified Fact]` | **~84% – 89%** (after MoR fee + Xero API connection/egress costs) `[Bottom-Up Estimate]` | **Strong Timing & MoR Fit, Sharp Price Compression** (Joiin already prices flat at $28–$45/mo; wedge must win on accuracy, speed & MCP/API) |

---

## Candidate 1: `C12-CAND-01` — Shopify Subscriptions Rev-Share & Contract Lock-In (Recharge)

### 1. Buyer vs. User & WTP Signal Ladder
* **User (Experiences Pain):** E-commerce Operations Manager / Retention Marketer / Shopify Developer dealing with Recharge contract lock-in, migration friction, or Shopify native Subscriptions app limitations (lack of complex memberships, discount stacking, and retention flows).
* **Buyer (Swipes Card):** Head of E-commerce, VP Growth, or DTC Brand Founder.
* **Budget Line Replaced:**
  * **Recharge Starter:** `$149/mo` + `1.50% + $0.20` per transaction (month-to-month) `[Verified Fact]`.
  * **Recharge Scale:** `$499/mo` + `1.25% + $0.20` per transaction (typically 12-month contract) `[Verified Fact]`.
  * **Skio (acquired by Recharge):** `$599/mo` (or `~$499/mo` annual) + `1%–1.25% + ~$0.20` per order `[Verified Fact]`.
  * **Loop Subscriptions:** `$99/mo + 1.0%` GMV (`Starter`) or `$399/mo + 0.75%` GMV (`Pro`) `[Verified Fact]`.
  * **Anchor Pain:** A mid-market DTC brand doing `$50K/mo` in subscription GMV (1,000 orders @ $50 AOV) pays Recharge Scale **`$1,324/mo`** (`$499 + $625 + $200`) or Recharge Starter **`$1,099/mo`** (`$149 + $750 + $200`) `[Bottom-Up Estimate]`.
* **WTP Classification:** **`Strong`**
  * *Evidence:* Mid-market Shopify brands demonstrably pay `$99–$599/mo` plus `0.75%–1.50%` GMV fees today `[Verified Fact]`. The `AC=8` buyer search pull reflects active replacement intent rather than passive complaints.
  * *Competitive Caveat:* **Appstle Subscriptions** already offers `0%` transaction fees at `$0/mo` (up to `$500/mo` sub rev), `$10/mo` (up to `$5K/mo`), `$30/mo` (up to `$15K/mo`), and `$100/mo` (up to `$100K/mo` sub rev), though memberships/loyalty/bundles are split across separate companion apps `[Verified Fact]`. Therefore, a `$0` transaction-fee pitch alone is **not** differentiated against Appstle; the WTP wedge must rest on **1-click Recharge/Skio migration + unified native membership/discount compatibility** for mid-market brands outgrowing free Shopify Subscriptions and unwilling to stitch together Appstle's separate add-on apps.

### 2. WTP Proof & Pricing Hypothesis
To capture mid-market brands fleeing `$499–$1,300+/mo` Recharge/Loop bills while staying safely above `>=80%` gross margin and avoiding Appstle's `$10/mo` race-to-the-bottom:

| Tier | Price | Target Segment | Included Capabilities |
| :--- | :--- | :--- | :--- |
| **Free / Sandbox** | `$0/mo` (0% tx fee) | Dev stores & pre-launch brands (`< $1,000/mo` sub GMV) | Core Shopify Checkout subscription widget, native discount compatibility, 1-click Recharge CSV/API dry-run importer. |
| **Pro (Mid-Market)** | **`$79/mo`** (0% tx fee, up to `$50K/mo` sub GMV) | Brands outgrowing free Shopify Subscriptions or leaving Recharge Starter (`$149+1.5%`) | Full 1-click Recharge/Skio migration, native membership perks, stacked discount rules, dunning/retry workflows, cancel-save flows. |
| **Scale / Plus** | **`$199/mo`** (0% tx fee, unlimited sub GMV, month-to-month) | Brands leaving Recharge Scale (`$499+1.25%`) / Skio (`$599+1%`) / Loop Pro (`$399+0.75%`) | Multi-currency subscriptions, build-a-box bundles, priority migration engineer concierge, webhook/API access, SLA. |

* **Blended Paid ARPU Hypothesis:** `$135/mo` (`$1,620/yr`) assuming 55% Pro (`$79`) and 45% Scale (`$199`) `[Unvalidated Hypothesis]`.

### 3. Bottom-Up TAM / SAM / SOM Table

| Metric | Formula & Assumptions | Value | Tag |
| :--- | :--- | :--- | :--- |
| **Universe (Live Shopify Stores)** | Store Leads tracks `3.2M–3.5M` live, actively operating Shopify stores globally (mid-point `3.35M`); Shopify Plus accounts for `~37,000+` merchants (`55K–84K` domains). | `3,350,000` live stores | `[Verified Fact]` |
| **TAM (All Subscription-Capable Stores)** | `~10%` of live Shopify stores sell or can sell recurring/consumable/membership products (`3,350,000 × 10% = 335,000` stores) × `$1,620/yr` blended ARPU. | **$542.7M / yr** (`335,000` stores) | `[Bottom-Up Estimate]` |
| **SAM (Reachable Mid-Market Switchers)** | Target stores with meaningful subscription GMV (`$5K–$250K/mo`) paying legacy fees or outgrowing free Shopify Subscriptions: `10%–18%` of subscription stores (`33,500–60,300` stores; e.g., Recharge holds ~30% of tracked category share concentrated in higher-GMV stores) × `$1,620/yr` ARPU (or `$1,450–$1,700/yr`). | **$48.6M – $102.6M / yr** (`30,000–60,300` stores) | `[Bottom-Up Estimate]` |
| **Year-1 SOM (0.5% of Conservative SAM)** | `30,000` reachable stores × `0.5%–1.0%` capture = `150–300` paid stores × `$1,620/yr` blended ARPU (`150 × $1,620 = $243K`; `300 × $1,620 = $486K`–`$540K`). | **$243K – $540K ARR** (`150–300` paid stores) | `[Bottom-Up Estimate]` |

### 4. Retention Loop vs. Churn Risk
* **Recurring Retention Trigger:** Every billing cycle (weekly/monthly subscription renewals), every customer portal interaction (skip/swap/pause), every dunning recovery event, and every new product bundle/membership perk launch runs through the engine.
* **6-Month Fix-Once Churn Cliff?** **No — structurally sticky.** Subscription billing engines sit directly on active recurring payment tokens/contracts (`SellingPlan` & `SubscriptionContract` APIs in Shopify). Once migrated, switching away requires re-mapping contracts, customer portals, and dunning flows.
* **Primary Churn Risk:** Migration failure or checkout/discount edge-case bugs during onboarding (high early-life churn in first 14–30 days if 1-click Recharge import breaks active payment tokens or discount codes).

### 5. Day-1 MoR Stack & Gross Margin
* **Day-1 MoR Rail:** **Shopify App Store Billing (Native MoR)** `[Verified Fact]`.
  * *Why:* Mandatory for public Shopify App Store distribution; Shopify handles global sales tax/VAT/GST, invoicing, and payouts seamlessly for a 1–2 person team anywhere in the world.
  * *Fee Structure:* **0% revenue share** on the first **$1,000,000 USD** in lifetime gross app revenue (effective Jan 1, 2025; annual reset sunsetted), then **15% revenue share** above `$1M` lifetime, plus a standard **2.9% payment processing fee** on all billed revenue `[Verified Fact]`.
* **Variable COGS / Store / Month (at `$135/mo` Blended ARPU):**
  * Shopify Processing Fee (`2.9%` of `$135`): `$3.92` `[Verified Fact]`
  * Shopify Rev Share (`0%` under `$1M` lifetime): `$0.00` `[Verified Fact]`
  * Compute / Queue Workers / DB / Webhook processing (renewal batching, dunning emails via SES/Postmark): `~$3.50–$6.00/store/mo` `[Bottom-Up Estimate]`
  * **Total Variable COGS:** `~$7.42 – $9.92 / store / mo` `[Bottom-Up Estimate]`
  * **Gross Margin (Pre-$1M Lifetime):** **`92.6% – 94.5%`** (exceeds `>=80%` threshold) `[Bottom-Up Estimate]`.
  * **Gross Margin (Post-$1M Lifetime, 15% rev share):** **`77.6% – 79.5%`** (`$20.25` rev share + `$3.92` processing + `~$4.50` infra = `~$28.67` COGS on `$135`), which stays near `~80%` and exceeds `80%` on the `$199/mo` Scale tier (`~80.1%`) `[Bottom-Up Estimate]`.

### 6. Candidate 1 Scores (`0–10`)

| Dimension | Score | Rationale |
| :--- | :---: | :--- |
| **Demand** | **8 / 10** | `AC=8` buyer search pull; massive active install base on Recharge/Loop/Shopify Subscriptions (`3.35M` live stores, `~30%` category share on Recharge). |
| **Severity** | **8 / 10** | `$499/mo + 1.25% + $0.20/tx` + 12-month lock-in directly erodes DTC contribution margin; native free Shopify Subscriptions lacks memberships/discount flexibility. |
| **Frequency / Retention** | **9 / 10** | Mission-critical daily/monthly recurring billing infrastructure; zero fix-once churn cliff; high switching moat once live. |
| **Pricing / MoR** | **9 / 10** | Native Shopify App Store Billing provides Day-1 global MoR with `0%` rev share up to `$1M` lifetime + `2.9%` processing (`~93%` gross margin). |
| **Tech Feasibility** | **6 / 10** | Shopify `SubscriptionContract` APIs are well-documented, but 1-click Recharge token/contract migration, dunning edge cases, and zero-downtime webhook reliability require high engineering rigor for a 1–2 person team. |
| **Timing** | **8 / 10** | Recharge's `$99 -> $149` Starter hike, Skio acquisition (`$599/mo`), and Loop's `$99/mo` floor create an active mid-market price umbrella; Shopify's free app creates ongoing graduation demand. |

---

## Candidate 2: `C12-CAND-09` — Xero Multi-Entity Consolidation Latency & Accuracy Failures (Syft / Joiin / Fathom)

### 1. Buyer vs. User & WTP Signal Ladder
* **User (Experiences Pain):** Fractional CFO, Group Financial Controller, Senior Bookkeeper, or Accounting Practice Manager spending hours every month-end waiting on slow syncs or manually reconciling intercompany eliminations and AR/AP/cash rollups in Excel.
* **Buyer (Swipes Card):** Managing Partner of an Accounting/CAS Practice, Group CFO, or Holding Company Finance Director.
* **Budget Line Replaced:**
  * **Fathom:** `$59/mo` (Starter, 1 entity, `$59/extra entity`), **`$315/mo`** (Silver, up to 10 entities), **`$450/mo`** (Gold, up to 25 entities) `[Verified Fact]`.
  * **Syft Analytics (acquired by Xero for up to `$70M` in Sept 2024):** `~$23/mo` entry to **`$95+/mo`** portfolio/advanced tiers `[Verified Fact]`.
  * **Joiin:** **`$28–$34/mo`** (`Core`, single-currency), **`$34–$40/mo`** (`Pro`, multi-currency + AI agents), **`$45/mo`** (`Max`, API/Zapier + custom FX) — already flat-rate without per-entity charges `[Verified Fact]`.
  * **Compounding Trigger (2026):** Xero **eliminated its multi-organization discount** across AU (Jul 2026), UK (Sep 2026), and US (Oct 2026) alongside core plan hikes (US Growing `$59/mo`, Established `$97/mo`) `[Verified Fact]`. Multi-entity groups now pay full list price per Xero ledger and are actively auditing add-on spend.
* **WTP Classification:** **`Strong`**
  * *Evidence:* Multi-entity groups and CAS firms already pay `$59–$450/mo` for Fathom or `$23–$95+/mo` for Syft, and have immediate budget urgency from Xero's 2026 multi-org discount removal `[Verified Fact]`.
  * *Competitive Caveat:* Because **Joiin already prices flat-rate at `$28–$45/mo`**, a pure "flat-rate cheaper than Fathom" pitch will lose a price war against Joiin. WTP at `$79–$149/mo` is only defensible by solving **verified intercompany elimination accuracy, sub-minute sync speed, accurate AR/AP/cash rollups, and open API/MCP access** (e.g., feeding Claude/Cursor/BI tools deterministically without hitting Xero's new API egress limits).

### 2. WTP Proof & Pricing Hypothesis
Position above Joiin (`$28–$45/mo`) as the **high-accuracy, low-latency, MCP/API-ready consolidation engine** for CAS firms and multi-entity groups replacing `$315–$450/mo` Fathom plans or post-acquisition Syft workflows:

| Tier | Price | Target Segment | Included Capabilities |
| :--- | :--- | :--- | :--- |
| **Free / Audit** | `$0/mo` (read-only 2 entities, 14-day full trial) | Solo controllers testing sync speed & elimination accuracy | 2-entity trial balance & P&L rollup, intercompany mismatch detector (hooks user with immediate error discovery). |
| **Group Pro** | **`$79/mo`** (flat-rate up to 10 entities, `$0` per-entity fee) | Multi-entity SMB groups (3–10 Xero orgs) | Verified intercompany eliminations, accurate AR/AP/cash rollups, multi-currency FX, sub-minute incremental sync, Excel/CSV export. |
| **Practice / MCP Scale** | **`$149/mo`** (flat-rate up to 35 entities; `$4/entity` above) | CAS accounting practices & PE/holding portfolios | Everything in Pro + **open REST API & MCP server** (deterministic ledger queries), Power BI/Sheets connectors, audit-trail logs, client-ready white-label packs. |

* **Blended Paid ARPU Hypothesis:** `$95/mo` (`$1,140/yr`) assuming 75% Group Pro (`$79`) and 25% Practice (`$149`) `[Unvalidated Hypothesis]`.

### 3. Bottom-Up TAM / SAM / SOM Table

| Metric | Formula & Assumptions | Value | Tag |
| :--- | :--- | :--- | :--- |
| **Universe (Xero Subscribers)** | Xero FY26 Annual Report: **4.92 million** total subscribers globally (up 11% YoY from 4.414M in FY25). | `4,920,000` Xero orgs | `[Verified Fact]` |
| **TAM (Multi-Entity Xero Orgs & Practices)** | Assume `~8%–12%` of Xero orgs belong to multi-entity groups or consolidated advisory clients (`~492,000` orgs, averaging `4` entities/group = `~123,000` groups/practices) × `$1,140/yr` ARPU. | **$140.2M / yr** (`~123,000` groups) | `[Bottom-Up Estimate]` |
| **SAM (Reachable English-Speaking Multi-Entity Groups)** | Focus on AU/UK/US/NZ/SG multi-entity groups & CAS firms needing multi-currency/eliminations/API (`~42%–84%` of TAM or `51,800–103,600` groups; e.g., `~1.05%–2.1%` of total Xero subscriber base as distinct multi-entity buyers) × `$1,140/yr` ARPU. | **$59.0M – $118.1M / yr** (`51,800–103,600` groups) | `[Bottom-Up Estimate]` |
| **Year-1 SOM (0.35%–0.6% of Conservative SAM)** | `51,800` reachable groups × `0.38%–0.68%` capture = `200–350` paid groups/practices × `$1,140/yr` ARPU (`200 × $1,140 = $228K`; conservative ramp `$180K–$360K`). | **$180K – $360K ARR** (`200–350` paid accounts) | `[Bottom-Up Estimate]` |

### 4. Retention Loop vs. Churn Risk
* **Recurring Retention Trigger:** **Monthly/Quarterly Close & Board Reporting Cycle** (every month-end close, GST/VAT/BAS prep, lender covenant report, and weekly cash/AR/AP rollup). If the MCP/API endpoint feeds live executive dashboards or AI finance workflows, usage becomes **weekly/daily**.
* **6-Month Fix-Once Churn Cliff?** **No.** Consolidation is an ongoing monthly accounting close workflow, not a one-time cleanup.
* **Primary Churn Risk:**
  1. **Joiin price anchoring (`$34–$45/mo`)** if accuracy/speed/MCP differentiation isn't immediately obvious in the first close cycle.
  2. **Xero native bundling risk:** Xero acquired Syft for up to `$70M` `[Verified Fact]` and could bundle basic Syft consolidation into Established/Ultimate tiers, squeezing generic reporting tools (though Xero's March 2026 API changes show Xero is monetizing third-party API egress rather than killing the ecosystem).

### 5. Day-1 MoR Stack & Gross Margin
* **Critical Platform Shift (March 2, 2026):** Xero **retired Xero App Store Subscriptions (XASS, 15% rev share)** on March 2, 2026 `[Verified Fact]`. Developers **must** use their own external billing/MoR system.
* **Day-1 MoR Rail:**
  * **Primary Recommendation — Paddle:** **`5% + $0.50`** per transaction (`$0/mo` platform fee; includes global VAT/GST/sales tax, invoicing, and international cards with no extra cross-border surcharge) `[Verified Fact]`. Ideal for B2B accounting firms expecting clean VAT invoices.
  * **Alternative — Polar.sh:** **`3.8% + $0.40`** + `$20/mo` Pro (`+1.5%` on non-US cards = `5.3% + $0.40` for UK/AU/NZ Xero users, which are Xero's core markets—making Paddle cheaper/simpler for AU/UK/NZ heavy customer bases) `[Verified Fact]`.
  * **Alternative — Dodo Payments:** `4% + $0.40` US domestic + `1.5%` intl + `0.5%` subscription = **`6.0% + $0.40`** for international recurring `[Verified Fact]`.
* **New Platform COGS Constraint (March 2026 Xero API Pricing):**
  * Xero replaced XASS with **Connection + Data Egress (GB) pricing**, and locked high-value endpoints (*Journals*, *XPM*, *Bulk Connections*) behind higher-tier plans requiring security assessment `[Verified Fact]`.
  * *Architectural Implication:* You **must** cache ledger data locally and run **incremental delta syncs** (`If-Modified-Since` / journal polling) to keep Xero API egress low and maintain `>=80%` gross margin.
  * *AI Policy Compliance:* Xero's March 2026 Developer Terms **strictly ban training AI/ML models** on Xero API data `[Verified Fact]`. Your MCP server must expose deterministic, user-scoped read/query tools only—never feed customer Xero data into model training.
* **Variable COGS / Group / Month (at `$95/mo` Blended ARPU):**
  * Paddle MoR Fee (`5% + $0.50` on `$95`): `$5.25` `[Verified Fact]`
  * Xero API Connection & Data Egress allocation (incremental sync across ~6 avg orgs/group): `~$3.50 – $7.00` `[Bottom-Up Estimate]`
  * Cloud DB / Sync Workers / MCP hosting: `~$2.00 – $3.00` `[Bottom-Up Estimate]`
  * **Total Variable COGS:** `~$10.75 – $15.25 / group / mo` `[Bottom-Up Estimate]`
  * **Gross Margin:** **`83.9% – 88.7%`** (meets `>=80%` threshold, provided incremental sync caps Xero egress) `[Bottom-Up Estimate]`.

### 6. Candidate 2 Scores (`0–10`)

| Dimension | Score | Rationale |
| :--- | :---: | :--- |
| **Demand** | **7 / 10** | `AC=5` buyer search pull; `4.92M` Xero subscribers with real multi-entity pain, though narrower addressable slice than Shopify DTC. |
| **Severity** | **8 / 10** | Broken intercompany eliminations, stale AR/AP/cash rollups, and slow syncs directly break month-end close; Xero's 2026 multi-org discount removal sharpens TCO pain. |
| **Frequency / Retention** | **9 / 10** | Hard monthly/quarterly close + weekly cash reporting loop; zero fix-once churn cliff. |
| **Pricing / MoR** | **8 / 10** | Paddle (`5% + $0.50`) gives clean global B2B MoR (`~84%–89%` gross margin), though Joiin's `$28–$45/mo` flat-rate tier caps pure price-undercutting. |
| **Tech Feasibility** | **6 / 10** | Accounting elimination/FX/AR-AP accuracy is unforgiving; requires Xero Advanced API tier approval (Journals/Bulk Connections) and strict incremental caching to control Xero egress fees. |
| **Timing** | **9 / 10** | Perfect 2026 catalyst stack: Xero's multi-org discount phase-out (Jul–Oct 2026), Xero's Syft integration uncertainty, and March 2026 API/MCP shift. |
