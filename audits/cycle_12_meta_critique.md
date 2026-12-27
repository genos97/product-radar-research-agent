# Cycle 12 Meta-Critique (`cycle_12_meta_critique.md`)

**Audit Verdict:** **REGRESSED** — First `0`-survivor cycle in `autoresearch_results.tsv` history (`critic_survivors: 0`, `top_score_100: 0.0`, `gate_pass_count: 2/11`, `total_signals: 52`, `distinct_sources: 3`, `catalog_total: 15` unchanged).

---

## 1. Scalar Metrics & Ratchet Comparison

| Metric | Cycle 11 | Cycle 12 | Historical Range (C2–C11) | Status |
|---|---:|---:|---:|---|
| `total_signals` | 64 | **52** | 59–158 | **Worst ever** |
| `clean_buyer_complaint_pct` | 100.0% | **100.0%** | 45.6%–100.0% | Clean (no spam/marketing blurbs) |
| `distinct_sources` | 4 | **3** | 2–7 | Narrow (`shopify_app_store`: 34, `xero_app_store`: 10, `hacker_news`: 8) |
| `candidates_screened` | 12 | **11** | 11–12 | Normal |
| `gate_pass_count` | 4 | **2** | 3–5 | **Worst ever** (`81.8%` early kill rate) |
| `critic_survivors` | 2 | **0** | 1–3 | **First 0-survivor cycle** |
| `top_score_100` | 71.7 | **0.0** | 71.3–85.1 | **Collapsed** (`CAND-09` = 57.6 `INVESTIGATE FURTHER`, `CAND-01` = 0.0 `REJECT (P0)`) |
| `catalog_total` | 15 | **15** | 1–15 | Stalled |

---

## 2. Measured Defects by Stage

### Defect 1: Unfiltered Mining of `$0` Free-Core & Sub-`$29/mo` Commodity Shopify Apps (`6/11` candidates killed by `sub_29_or_free_core_anchor`)
- **Evidence:** `product-radar-signal-miner` spent `34/52` (`65.4%`) of all signals on Shopify App Store listings (`Loop`, `Seal`, `Smile.io`, `Rebuy`, `Aftersell`, `Infinite Options`, `SC Product Options`, `Upload-Lift`).
- **Result:** `verify_trends_and_killcheck.py` immediately auto-rejected **6 of 7** Shopify candidates (`C12-CAND-02`, `03`, `04`, `06`, `07`, plus `CAND-05` with `0` autocomplete / `free_core_anchor_detected`) because their listings anchor at `$0/mo` Free tiers or `<$29/mo` entry plans (`$5.95–$25/mo`).
- **Root Cause:** The signal miner scraped 1-star reviews without checking app pricing tiers *first*, wasting 65% of the mining budget on categories already commoditized by `$0` free anchors.

### Defect 2: Missed Platform API Boundaries & First-Party Native Absorption (`Gate B` + `Critic P0`)
- **Evidence:**
  - `C12-CAND-05` (Aftersell Post-Purchase Upsells) targeted Apple Pay / Google Pay / PayPal upsell gaps—a **hard Shopify Post-Purchase Checkout Extension API boundary** where Shopify skips accelerated/device-tokenized wallets for all 3rd-party apps.
  - `C12-CAND-06` (Infinite Options / SC) targeted variant limits after Shopify natively expanded product variants from `100` to **`2,048` variants per product**.
  - `C12-CAND-08` (Dext / Hubdoc) ignored that Xero bundles **Hubdoc at `$0` extra** and shipped native **Smart Document Capture at `$0` extra**.
  - `C12-CAND-01` (Recharge) passed the early gate only to die at Critic (`P0`) because **Appstle** (`$0–$100/mo`, `0%` tx fee, `9,000+` reviews), **Seal** (`$0–$199/mo`, `0%` tx fee), and native **Shopify Subscriptions** (`$0/mo`, `0%` tx fee) already own the `0%` rev-share wedge, and PCI/gateway token vaulting blocks `<3 min` API-key migration.

### Defect 3: Generic Horizontal Giant Suite Complaints (`Gate B` + `Gate E` Failures)
- **Evidence:** `C12-CAND-10` (QuickBooks Online) and `C12-CAND-11` (HubSpot CRM) were mined from generic HN complaints (`C12-SIG-046` to `C12-SIG-052`). Both immediately failed `Gate B` (mature `$0` alternatives like Wave, Zoho Books, Twenty, EspoCRM) and `Gate E` (`>4 weeks` buildability for a full general ledger or multi-hub CRM).

### Defect 4: Source Diversity Collapse & Volume Drop (`52` signals across `3` sources)
- **Evidence:** `distinct_sources` fell to `3` (`shopify_app_store`, `xero_app_store`, `hacker_news`), missing high-WTP B2B ecosystems like Atlassian Marketplace, Salesforce AppExchange, WordPress/WooCommerce paid plugins, G2 enterprise categories, and regulatory/compliance deadlines (like Cycle 11's EU CRA survivor `C11-CAND-11`).
- **Result:** The sole non-rejected candidate (`C12-CAND-09`, Xero Multi-Entity Consolidation) only scored `57.6` (`INVESTIGATE FURTHER`), leaving `0` survivors.

---

## 3. New Open-Source Resources Discovered

1. **`usernam3/shopify-app-store-scraper` & `omkarcloud/shopify-reviews-scraper`** (GitHub, Python/Scrapy)
   - *Why it fixes Cycle 12's #1 bottleneck:* Extracts structured app listing metadata **including pricing plans and free-tier flags** alongside reviews, enabling automated pre-filtering of `$0` free-core and `<$29/mo` apps *before* wasting signal-mining slots.
2. **`omkarcloud/g2-scraper` & `AdvancingTitans/pain-miner`** (GitHub, Python/CLI)
   - *Why it fixes Cycle 12's #1 bottleneck:* `g2-scraper` pulls structured G2 B2B software reviews and pricing plans outside over-mined Shopify/Xero stores, while `pain-miner` extracts operator-market problems across public B2B communities to restore `distinct_sources >= 5`.

---

## 4. Concrete Upgrades for Cycle 13

1. **Pre-Mining Pricing Floor & Free-Core Filter (`product-radar-signal-miner` + `verify_trends_and_killcheck.py`):**
   - Reject any marketplace app listing *during signal mining* if its public pricing block contains `Free plan available`, `$0/mo`, or minimum paid tier `<$29/mo`—unless the wedge specifically targets an enterprise/API gap priced `>=$49/mo` with zero `$0` first-party native equivalent.
2. **Mandatory Platform Changelog & API Boundary Pre-Check (`product-radar-early-kill-checker`):**
   - Before shortlisting any marketplace candidate, run a mandatory check against the host platform's latest changelog and extension API docs (e.g., Shopify Checkout Extensions, Xero native releases, Atlassian Forge limits) to kill unsolvable API boundaries (`CAND-05`) and natively absorbed features (`CAND-06`, `CAND-08`) at discovery time.
3. **Ban Generic Horizontal Suite Replacements (`product-radar-signal-miner`):**
   - Hard-block HN/Reddit signals targeting full general ledgers (`QuickBooks`, `Xero`) or full multi-hub CRMs (`HubSpot`, `Salesforce`) unless scoped to a single `<4-week` compliance, migration, or vertical automation wedge.
4. **Source Diversification Mandate (`distinct_sources >= 5`):**
   - Cap any single marketplace at `<=35%` of total signals (`<=22` rows out of `60+`) and require at least `5` distinct sources (e.g., G2 B2B categories, Atlassian Marketplace, Salesforce AppExchange, WordPress/WooCommerce, HN/GitHub Issues/regulatory feeds).

---

## 5. `next_cycle_focus`

**`High-WTP B2B SaaS workflows ($49+/mo floor, zero $0 free-core anchor) across G2, Atlassian Forge, WooCommerce/WordPress, and 2026 regulatory/compliance deadlines — enforcing pre-mining pricing-floor and platform-API-boundary checks.`**
