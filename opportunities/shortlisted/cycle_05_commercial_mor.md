# Cycle 05 — Commercial & MoR Evaluation Dossier

**Analyst Role:** `product-radar-commercial-mor`  
**Evaluation Date:** 2026-12-26  
**MoR Baseline:** Day-1 global Merchant-of-Record via **Shopify App Store Billing API** (`0%` rev share on first `$1,000,000` lifetime gross revenue from Jan 1, 2025; `15%` above `$1M`; `2.9%` payment processing fee `[Verified Fact]`), with **Paddle** (`5% + $0.50`), **Polar.sh** (`5% + $0.50` Starter; `$20–$400/mo` + `3.4%–3.8% + $0.30–$0.40` scaled), and **Dodo Payments** (`4% + $0.40` US + `+1.5%` intl + `+0.5%` subs) for off-platform / multi-channel SaaS billing. *Lemon Squeezy is excluded (wound down).*

---

## Executive Commercial Ranking

| Rank | ID | Candidate | WTP | Year-1 SOM (Est.) | Churn Cliff Risk | Day-1 MoR Rail | Gross Margin | Avg Score |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **1** | **C5-CAND-01** | Shopify Returns & RMA (Loop Wedge: Flat-Rate + BYO Carrier) | **Strong** | `$264K–$528K` ARR | **Low** (every return/exchange) | Shopify Billing API (`0%` <$1M) | `~91–94%` | **8.7 / 10** |
| **2** | **C5-CAND-07** | Shopify-to-QBO/Xero Deterministic Sync (Synder/QBO Wedge) | **Moderate–Strong** | `$210K–$420K` ARR | **Low** (every order/payout) | Shopify Billing API (`0%` <$1M) / Paddle | `~90–94%` | **8.2 / 10** |
| **3** | **C5-CAND-02** | Shopify Returns (ReturnGO Wedge: Scan-Safe + MCF Sync) | **Strong** | `$176K–$352K` ARR | **Low** (every return/MCF order) | Shopify Billing API (`0%` <$1M) | `~88–92%` | **8.0 / 10** |
| **4** | **C5-CAND-03** | Shopify Returns (Redo Wedge: No $1.98 Opt-In + Tax Math) | **Weak–Moderate** | `$72K–$144K` ARR | **Moderate** (`$0` anchor) | Shopify Billing API (`0%` <$1M) | `~91–94%` | **6.5 / 10** |

> **Portfolio Note:** `C5-CAND-01`, `C5-CAND-02`, and `C5-CAND-03` compete in the same **Shopify Returns & Exchanges** vertical. `C5-CAND-01` wins commercially because it attacks a `$155–$340+/mo` paid incumbent (`Loop`) with zero-COGS BYO-carrier architecture. `C5-CAND-03` suffers a structural `$0-to-$49/mo` WTP trap because Redo's core portal is free to merchants (funded by shopper checkout fees).

---

## 1. C5-CAND-01 — Shopify Returns & RMA Silent Fee Creep + Carrier Account Lockout

### Buyer vs. User & WTP Signal Ladder
- **User:** Ecommerce Operations Manager, CX / Support Lead, and Warehouse / 3PL Receiver processing daily RMAs.
- **Buyer:** Head of Ecommerce, COO, or Store Founder approving Shopify app spend and shipping/carrier contracts.
- **Budget Line Replaced:** Loop Returns **Essential (`~$155/mo`)** or **Returns/Advanced (`$340+/mo`, annual commitment required `[Verified Fact]`)**, plus hidden carrier markup/lockout costs where merchants cannot use negotiated Canada Post, Shippo, or EasyPost rates.
- **WTP Classification:** **Strong**. Merchants on Loop are already paying `$1,860–$4,080+/yr` in software fees alone `[Verified Fact]`. Switching to a flat-rate `$49–$99/mo` portal that unlocks their own negotiated carrier rates produces immediate, verifiable monthly net savings (`$100–$250+/mo` saved on software + `10–30%` saved on return postage).

### Pricing Hypothesis
- **Free (Dev / Micro):** Up to `15` returns/mo, branded self-serve portal, 1 BYO carrier connection (test/low-volume stores).
- **Pro (`$49/mo`):** Up to `250` returns/mo, unlimited BYO carrier accounts (Canada Post, Shippo, EasyPost, UPS/FedEx), instant variant exchanges, bonus store credit, zero per-label software markup.
- **Team (`$99/mo`):** Up to `1,500` returns/mo (`$0.15/extra` flat, no silent tier jumps), multi-warehouse/3PL routing rules, Shop Now catalog exchanges, automated fraud/return-abuse rules, instant self-serve cancel.

### Bottom-Up TAM / SAM / SOM Table

| Metric | Formula & Assumptions | Value | Tag |
| :--- | :--- | :--- | :--- |
| **Platform Universe** | Strictly live, actively operating Shopify stores globally (Store Leads) | `2,800,000 – 3,500,000` stores | `[Verified Fact]` |
| **TAM** | Estimated `~18%` of active stores in high-return verticals (apparel, footwear, accessories, home goods) × `25%` doing sufficient volume (`>100` orders/mo) = `~135,000` stores × `$888/yr` blended ARPU (`$74/mo`) | `$119.88M / yr` | `[Bottom-Up Estimate]` |
| **SAM** | `135,000` target stores × `22%` reachable segment (US/CA/UK/AU stores paying `$50–$350+/mo` for returns apps or outgrowing manual Shopify returns, excluding Enterprise >`$50M` GMV locked into custom Loop contracts) × `$888/yr` | `$26.37M / yr` (`~29,700` stores) | `[Bottom-Up Estimate]` |
| **Year-1 SOM** | `1.0%–2.0%` of reachable SAM (`297–594` paying stores) × `$888/yr` blended ARPU | `$263,736 – $527,472 ARR` | `[Bottom-Up Estimate]` |

### Retention Loop vs. Churn Risk
- **Recurring Trigger:** Every customer-initiated return or exchange (weekly/daily operational workflow). The portal URL sits in the storefront footer, order confirmation emails, and CX macros.
- **6-Month Fix-Once Churn Cliff:** **Low.** Returns are a permanent ecommerce cost center; uninstalling breaks the customer-facing `/apps/returns` link and forces CX back to manual email tickets.
- **Primary Churn Risk:** Loop offering aggressive retention discounts to churning brands, or Shopify expanding native self-serve returns with built-in exchange/BYO-carrier features.

### Day-1 MoR Stack & Gross Margin
- **MoR Rail:** **Shopify App Store Billing API** (mandatory for Shopify App Store distribution; `0%` rev share on first `$1M` lifetime from Jan 1, 2025; `2.9%` processing fee `[Verified Fact]`).
- **Variable COGS/store/mo:**
  - *Label/Carrier Architecture:* Merchant connects **BYO Shippo/EasyPost/Canada Post credentials** (merchant pays postage and any `$0.05/label` Shippo/EasyPost BYOC fee directly `[Verified Fact]`).
  - *App Infra:* Webhook ingestion, return portal hosting, transactional email notifications, DB state (`~$1.50–$3.00/store/mo`) + `2.9%` Shopify processing (`$1.42–$2.87/mo`).
  - *Gross Margin:* **~91%–94%** at `$49–$99/mo`.

### Scores (`0–10`)
- **Demand:** 9 | **Severity:** 9 | **Frequency/Retention:** 9 | **Pricing/MoR:** 9 | **Tech Feasibility:** 8 | **Timing:** 8  
- **Composite:** **8.7 / 10**

---

## 2. C5-CAND-07 — Shopify-to-QBO/Xero Silent Order Sync Drops & Quota Paywalls

### Buyer vs. User & WTP Signal Ladder
- **User:** Ecommerce Bookkeeper, Staff Accountant, or Founder reconciling monthly payouts against QuickBooks Online (QBO) or Xero.
- **Buyer:** Store Owner, Controller, or outsourced Ecommerce CPA Firm paying for accounting stack tools.
- **Budget Line Replaced:** **Synder (`$65–$299/mo` monthly, or `$52–$240/mo` annual `[Verified Fact]`)**, A2X (`$29+/mo` `[Verified Fact]`), or manual CPA cleanup hours (`$75–$150/hr`) caused by the free **Intuit Shopify Connector** dropping partial refunds/exchanges or Synder burning transaction quotas on duplicate/failed syncs.
- **WTP Classification:** **Moderate–Strong**. Proven B2B accounting budget (`$39–$129/mo`), *if* deterministic accuracy is proven. Price-sensitive micro-stores stick to the free Intuit connector (`4.6★` on Shopify App Store `[Verified Fact]`), so WTP concentrates in stores with `300–10,000+` orders/mo, multi-line-item SKUs, frequent partial refunds, or multi-state tax rules.

### Pricing Hypothesis
- **Free (Sandbox / Micro):** Up to `50` orders/mo, 1 QBO or Xero org, full dry-run diff preview before posting.
- **Pro (`$39/mo`):** Up to `1,500` orders/mo, deterministic line-item + refund + exchange + fee reconciliation, zero quota burn on retries/re-syncs, automated tax-code mapping.
- **Team (`$89/mo`):** Up to `10,000` orders/mo, multi-currency, multi-store / CPA multi-client dashboard, payout-to-bank-deposit batching + audit log export.

### Bottom-Up TAM / SAM / SOM Table

| Metric | Formula & Assumptions | Value | Tag |
| :--- | :--- | :--- | :--- |
| **Platform Universe** | Strictly live, actively operating Shopify stores globally (Store Leads) | `2,800,000 – 3,500,000` stores | `[Verified Fact]` |
| **TAM** | Estimated `~35%` of active stores using QBO or Xero (`~1,050,000` stores) × `20%` with sufficient order/refund complexity to outgrow manual/free sync = `~210,000` stores × `$708/yr` blended ARPU (`$59/mo`) | `$148.68M / yr` | `[Bottom-Up Estimate]` |
| **SAM** | `210,000` complex stores × `15%` reachable segment (US/CA/UK/AU merchants actively frustrated with Synder quota tiers, A2X summary-only limits, or Intuit connector refund drops) × `$708/yr` | `$22.30M / yr` (`~31,500` stores) | `[Bottom-Up Estimate]` |
| **Year-1 SOM** | `0.95%–1.9%` of reachable SAM (`300–600` paying stores) × `$700/yr` blended ARPU | `$210,000 – $420,000 ARR` | `[Bottom-Up Estimate]` |

### Retention Loop vs. Churn Risk
- **Recurring Trigger:** Every Shopify order, refund, and payout settlement (daily/weekly sync) plus monthly book close.
- **6-Month Fix-Once Churn Cliff:** **Low.** Accounting sync is continuous financial plumbing; switching mid-fiscal-year risks duplicate journal entries and broken historical audit trails.
- **Primary Churn Risk:** **Trust & liability sensitivity.** A single silent sync bug that corrupts a merchant's QBO/Xero ledger causes immediate churn and 1-star reviews. Also, Intuit improving its free native connector (`$0/mo`) squeezes the low end.

### Day-1 MoR Stack & Gross Margin
- **MoR Rail:** **Shopify App Store Billing API** (`0%` <`$1M` lifetime + `2.9%` processing `[Verified Fact]`) for Shopify-first distribution; **Paddle** (`5% + $0.50`) if selling directly to accounting firms/CPAs managing multi-client seats off-platform.
- **Variable COGS/store/mo:**
  - QBO/Xero API calls are free (rate-limited, no per-call fee); compute is lightweight deterministic JSON-to-ledger reconciliation + idempotency ledger DB (`~$1.00–$2.50/store/mo`) + `2.9%` processing (`$1.13–$2.58/mo`).
  - *Gross Margin:* **~90%–94%** at `$39–$89/mo`.

### Scores (`0–10`)
- **Demand:** 8 | **Severity:** 9 | **Frequency/Retention:** 9 | **Pricing/MoR:** 8 | **Tech Feasibility:** 7 | **Timing:** 8  
- **Composite:** **8.2 / 10**

---

## 3. C5-CAND-02 — Shopify Returns Label Cancellation-in-Transit & MCF Sync Failures

### Buyer vs. User & WTP Signal Ladder
- **User:** Ecommerce Ops Lead & Fulfillment Coordinator managing returns across Shopify and Amazon Multi-Channel Fulfillment (MCF).
- **Buyer:** Store Owner or Head of Operations.
- **Budget Line Replaced:** **ReturnGO Premium (`$147/mo`, 110 returns + `$1.25/extra`)** or **Pro (`$297/mo`, 300 returns + `$0.90/extra`)** `[Verified Fact]`.
- **WTP Classification:** **Strong**. ReturnGO merchants already pay `$1,764–$3,564+/yr` `[Verified Fact]`. Merchants hit by ReturnGO voiding return labels while packages are already in transit (causing lost inventory + carrier disputes) or broken Amazon MCF return sync have urgent, quantifiable dollar losses per incident.

### Pricing Hypothesis
- **Free (Sandbox):** Up to `15` returns/mo, scan-safe state machine preview.
- **Pro (`$59/mo`):** Up to `250` returns/mo, **carrier-scan-safe label lifecycle** (blocks auto-cancellation once carrier acceptance/in-transit scan exists), BYO carrier accounts, instant billing cutoff on uninstall.
- **Scale (`$119/mo`):** Up to `1,000` returns/mo, bidirectional **Amazon MCF (US/UK/EU/CA)** return & inventory sync, multi-marketplace order lookup, custom webhooks.

### Bottom-Up TAM / SAM / SOM Table

| Metric | Formula & Assumptions | Value | Tag |
| :--- | :--- | :--- | :--- |
| **Platform Universe** | Strictly live, actively operating Shopify stores globally (Store Leads) | `2,800,000 – 3,500,000` stores | `[Verified Fact]` |
| **TAM** | Subset of active high-return Shopify stores (`~135,000`) using multi-channel / 3PL / Amazon MCF fulfillment (`~30%` = `~40,500` stores) × `$960/yr` blended ARPU (`$80/mo`) | `$38.88M / yr` | `[Bottom-Up Estimate]` |
| **SAM** | `40,500` multi-channel/MCF stores × `45%` reachable segment (SMB/mid-market brands paying `$100–$300/mo` for ReturnGO/AfterShip without enterprise ERP lock-in) × `$960/yr` | `$17.50M / yr` (`~18,225` stores) | `[Bottom-Up Estimate]` |
| **Year-1 SOM** | `1.0%–2.0%` of reachable SAM (`182–365` paying stores) × `$960/yr` blended ARPU | `$174,720 – $350,400 ARR` | `[Bottom-Up Estimate]` |

### Retention Loop vs. Churn Risk
- **Recurring Trigger:** Every customer return label scan and every Amazon MCF fulfillment/return sync event.
- **6-Month Fix-Once Churn Cliff:** **Low.** Once carrier tracking webhooks and Amazon SP-API/MCF inventory mappings are wired, it acts as core fulfillment middleware.
- **Primary Churn Risk:** Narrower wedge than `C5-CAND-01` because Amazon MCF API edge cases (regional SP-API throttles, marketplace credential expirations) increase support burden for a 1–2 person team.

### Day-1 MoR Stack & Gross Margin
- **MoR Rail:** **Shopify App Store Billing API** (`0%` <`$1M` lifetime + `2.9%` processing `[Verified Fact]`). Note: Shopify Billing API guarantees **instant billing cutoff on app uninstall** natively, directly solving ReturnGO's post-uninstall billing complaints.
- **Variable COGS/store/mo:**
  - Tracking/webhook polling (`17TRACK`/carrier webhooks or Shippo/EasyPost tracking at `$0.02/external tracking` `[Verified Fact]`), Amazon SP-API sync workers, DB (`~$3.00–$5.00/store/mo`) + `2.9%` processing (`$1.71–$3.45/mo`).
  - *Gross Margin:* **~88%–92%** at `$59–$119/mo` (assuming BYO carrier accounts).

### Scores (`0–10`)
- **Demand:** 8 | **Severity:** 9 | **Frequency/Retention:** 9 | **Pricing/MoR:** 8 | **Tech Feasibility:** 6 | **Timing:** 8  
- **Composite:** **8.0 / 10**

---

## 4. C5-CAND-03 — Shopify Returns Default Opt-In Coverage & Tax Calculation Errors

### Buyer vs. User & WTP Signal Ladder
- **User:** Store Owner / CX Manager fielding angry shopper tickets over `$1.98` surprise checkout coverage fees and incorrect tax/refund totals.
- **Buyer:** Store Owner / Head of Ecommerce.
- **Budget Line Replaced:** **Redo Returns & Claims (`$0/mo` core software**, monetized via `~$1.98` shopper-paid checkout coverage `[Verified Fact]`).
- **WTP Classification:** **Weak–Moderate**. *Critical Commercial Warning:* Redo merchants specifically adopted Redo because the **merchant software fee is `$0/mo`**. Asking a merchant who pays `$0/mo` for returns software to switch to a `$29–$79/mo` SaaS subscription creates a steep **zero-price anchor cliff**, even if they dislike Redo's checkout opt-in UX or tax math bugs. Many will simply toggle off Redo's checkout widget or revert to Shopify's free native self-serve returns rather than pay a new monthly SaaS bill.

### Pricing Hypothesis
- **Free:** Up to `25` returns/mo (required as an on-ramp to compete with Redo's `$0` anchor).
- **Pro (`$29/mo`):** Up to `250` returns/mo, zero shopper checkout coverage bloat, deterministic Shopify order-level tax/discount/partial-refund math, BYO carrier rates.
- **Growth (`$69/mo`):** Up to `1,000` returns/mo, instant exchanges, bonus credit, custom domain portal.

### Bottom-Up TAM / SAM / SOM Table

| Metric | Formula & Assumptions | Value | Tag |
| :--- | :--- | :--- | :--- |
| **Platform Universe** | Strictly live, actively operating Shopify stores globally (Store Leads) | `2,800,000 – 3,500,000` stores | `[Verified Fact]` |
| **TAM** | `~135,000` high-return Shopify stores × `$480/yr` blended ARPU (`$40/mo`, compressed by Redo `$0` anchor) | `$64.80M / yr` | `[Bottom-Up Estimate]` |
| **SAM** | `135,000` stores × `12%` reachable segment (merchants actively removing Redo/Route-style checkout fees *and* willing to pay `$29–$69/mo` out of pocket instead of using native Shopify returns) × `$480/yr` | `$7.78M / yr` (`~16,200` stores) | `[Bottom-Up Estimate]` |
| **Year-1 SOM** | `0.9%–1.85%` of reachable SAM (`150–300` paying stores) × `$480/yr` blended ARPU | `$72,000 – $144,000 ARR` | `[Bottom-Up Estimate]` |

### Retention Loop vs. Churn Risk
- **Recurring Trigger:** Every return/exchange request and refund tax calculation.
- **6-Month Fix-Once Churn Cliff:** **Moderate.** While operational, merchants anchored on `$0/mo` returns software are highly price-sensitive and prone to downgrading to Free tiers or native Shopify returns during slow seasons.
- **Primary Churn Risk:** **Zero-price incumbent competition** (Redo `$0/mo` + Shopify native self-serve returns `$0/mo`) severely caps ARPU and conversion from Free to Paid.

### Day-1 MoR Stack & Gross Margin
- **MoR Rail:** **Shopify App Store Billing API** (`0%` <`$1M` lifetime + `2.9%` processing `[Verified Fact]`).
- **Variable COGS/store/mo:**
  - Same lightweight BYO-carrier portal infra (`~$1.50/store/mo`) + `2.9%` processing (`$0.84–$2.00/mo`).
  - *Gross Margin:* **~91%–94%** at `$29–$69/mo` (though lower absolute dollar margin per customer due to ARPU compression).

### Scores (`0–10`)
- **Demand:** 6 | **Severity:** 6 | **Frequency/Retention:** 8 | **Pricing/MoR:** 5 | **Tech Feasibility:** 8 | **Timing:** 6  
- **Composite:** **6.5 / 10**

---

## Commercial Recommendation Summary
1. **Top Pick (`C5-CAND-01`):** Attack **Loop's `$155–$340+/mo` tier** with a `$49–$99/mo` flat-rate, BYO-carrier Shopify returns portal. Highest proven WTP (`$1,860–$4,080+/yr` incumbent spend), zero postage COGS (`91–94%` gross margin), and native `0%` Shopify Billing API MoR up to `$1M`.
2. **Strong Runner-Up (`C5-CAND-07`):** Deterministic Shopify-to-QBO/Xero sync targeting **Synder (`$65–$299/mo`)** refugees—strong recurring retention and `90–94%` margin, but requires rock-solid ledger idempotency from Day 1.
3. **Merge or Defer (`C5-CAND-02` & `C5-CAND-03`):** Fold `C5-CAND-02`'s **carrier-scan-safe label protection** and `C5-CAND-03`'s **deterministic tax/refund math** directly into `C5-CAND-01` as product features rather than building separate businesses—especially avoid anchoring on `C5-CAND-03`'s `$0/mo` Redo replacement positioning.
