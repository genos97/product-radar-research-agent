# Cycle 5 Independent Meta-Self-Critique (`cycle_05_meta_critique.md`)

## 1. Scalar Evaluation & Ratchet Status

From `evaluate_cycle_metrics.py` and `autoresearch_results.tsv`:

| Metric | Cycle 2 (Baseline) | Cycle 3 (Improved) | Cycle 4 (Regressed) | Cycle 5 (Current) | Delta (C5 vs C4) |
|---|---:|---:|---:|---:|---:|
| `total_signals` | 158 | 64 | 75 | 60 | -15 |
| `clean_buyer_complaint_pct` | 45.6% | 98.4% | 100.0% | **100.0%** | 0.0% |
| `distinct_sources` | 5 | 5 | 6 | **3** | **-3** |
| `candidates_screened` | 12 | 12 | 12 | 11 | -1 |
| `gate_pass_count` | 4 | 4 | 5 | 4 | -1 |
| `critic_survivors` | 1 | 3 | 2 | **2** | 0 |
| `top_score_100` | 80.1 | **84.3** | 77.3 | 82.2 | +4.9 |
| `catalog_total` | 1 | 4 | 6 | 8 | +2 |
| `ratchet_status` | `BASELINE` | `IMPROVED` | `REGRESSED` | **`IMPROVED`** | Recovered vs C4, still below C3 (`84.3`) |

**Diagnosis:** Cycle 5 recovered from Cycle 4's regression (`82.2` vs `77.3`), but **still failed to beat Cycle 3's peak (`84.3` and `3` survivors)** because **7 of 11 candidates (63.6%) died in Phase 2** and **source diversity collapsed from 6 to 3**.

---

## 2. Measured Defects Across Pipeline Stages

### Defect 1 (#1 Bottleneck): 63.6% Early-Kill Waste (7/11 Candidates) Due to Missing Pre-Mining Platform-Absorption & Delisting Checks
In `cycle_05_rejected.md`, **7 of 11 candidates** were killed immediately at Gate B / Gate D / Incumbent Changelog Check:
- **Dead/Delisted App Mined (`C5-CAND-06`, 6 rows / 10% of CSV):** `cycle_05_signals.csv` (`C5-SIG-027`–`C5-SIG-032`) scraped 6 reviews for **Stocky (Shopify POS Inventory)**, which Shopify **delisted on Feb 2, 2026** and **shut down on Aug 31, 2026**, absorbing POs and inventory receiving natively into Shopify Admin/POS.
- **Native Platform Absorption Missed (`C5-CAND-04`, `C5-CAND-05`):** Shopify's **April 2026 "B2B for All Plans"** shipped native B2B company profiles, Net payment terms, volume pricing, and B2B catalogs to Basic/Grow/Advanced plans (`$0` extra spend), invalidating 10 Shopify B2B app complaints (`C5-SIG-017`–`C5-SIG-026`) and returning `0` autocomplete suggestions (`flat_zero`).
- **Atlassian Native Absorption & Sub-`$29` Pricing (`C5-CAND-08`, `C5-CAND-09`, `C5-CAND-10`):** All 3 Atlassian candidates died via `AUTO_REJECT` / `Gate B` / `Gate D` (`$5–$10/mo` entry tiers, `0` autocomplete suggestions, and native `$0` Jira Automation, Feb 2026 Service Collection, JSM Assets, and Forms/ProForma).
- **QBO / FBA Zero-Pull (`C5-CAND-11`):** `AUTO_REJECT` (`0` autocomplete suggestions, `$0` Wave/Zoho Books alternatives, `>4 weeks` ledger scope).

### Defect 2: Atlassian Signal Pollution (Positive 3★ Praise, Free/Lite Addon Leak, Duplicate URL)
Inspection of `cycle_05_signals.csv` (`C5-SIG-042`–`C5-SIG-052`, 11 rows) reveals severe quality leaks:
- **6 of 11 Atlassian rows are `3★` mild requests or outright praise** (`C5-SIG-044`: *"It is a great app and saves us a lot of money... support is also great"*; `C5-SIG-049`: *"simple to configure and intuitive to use"*; `C5-SIG-051`: *"appreciate the extended reporting... easy to set up"*).
- **Free/Lite addon mislabeled as paid (`C5-SIG-052`):** `Response Templates for Jira (Canned Responses) (Lite)` (`...response.templates.free`) was tagged `atlassian_marketplace_paid` / `paid_b2b_addon_complaint`.
- **Citation error in `cycle_05_rejected.md`:** `C5-CAND-09` (JSM Assets) cited `com.k15t.backbone.backbone-issue-sync` (a duplicate of `C5-CAND-08`) instead of `1228867` (`IT Assets`).

### Defect 3: Source Diversity Collapsed (`distinct_sources = 3`) & Cycle 4's G2/Capterra Upgrade Was Ignored
- `cycle_05_signals.csv` came from only **3 sources**: `shopify_app_store` (**41 rows / 68.3%**), `atlassian_marketplace_paid` (**11 rows / 18.3%**), and `hacker_news` (**8 rows / 13.3%**).
- **Zero rows** were mined from G2, Capterra, TrustRadius, WordPress paid plugins, or Chrome/Mozilla paid extensions—meaning Cycle 4's Upgrade #3 (`zen-studio-labs/g2-capterra-reviews-mcp`) was never executed.
- **24.4% of Shopify signals (10/41 rows) were stale 2024 reviews** (`C5-SIG-010, 011, 022, 025, 026, 035, 036, 037, 040, 041`), inflating apparent urgency for older complaints.

### Defect 4: Critic P0 Kills Exposed Anchor-Price & Low-Demand Blindness (`C5-CAND-02`, `C5-CAND-03`)
- `C5-CAND-02` (ReturnGO) had a `4.9★` rating across 400+ reviews, `0` autocomplete `alternative` suggestions, and `0.01x` HN YoY trend.
- `C5-CAND-03` (Redo) collided with a `$0/mo` software anchor (`Redo` `$0/mo` core + `Shopify Native Returns` `$0/mo`) and a free QBO clearing-account workaround.

---

## 3. New Open-Source Resources Discovered (`search_web`)

1. **`shopify/dev-mcp`** (Official GitHub MCP Server) + **`prometheusagency/shopify-app-store-scraper`**
   - *Solves:* Cycle 5's #1 bottleneck (wasting 22+ signals on delisted apps like Stocky and platform-absorbed features like Shopify B2B). `shopify/dev-mcp` lets agents verify native Shopify Admin/POS/B2B capabilities and APIs *before* shortlisting, while `shopify-app-store-scraper` surfaces active listing status and current pricing tiers.
2. **`zen-studio-labs/g2-capterra-reviews-mcp`** / **`christart3/g2-reviews-scraper`** (GitHub OSS)
   - *Solves:* Cycle 5's `distinct_sources = 3` collapse and 68.3% Shopify concentration by pulling structured B2B SaaS switching reviews (pros/cons, reviewer role, company size) from G2, Capterra, and TrustRadius.

---

## 4. Concrete Upgrades for Cycle 6

### Upgrade 1: Pre-Mining Platform-Absorption & Listing-Status Gate (`mine_b2b_ecosystems.py`)
Before writing any app's reviews to `cycle_06_signals.csv`:
- **Active & Paid Check:** Verify HTTP 200 active listing (not delisted/deprecated like Stocky), `cost=paid` (ban `.free` / `(Lite)` slugs like `C5-SIG-052`), and minimum entry tier `>= $29/mo` (or `>= $299/yr`).
- **Recency & Rating Filter:** Drop reviews older than **18 months** (`< 2025-07`) and strictly enforce **`1★–2★` only** for marketplace complaints (ban `3★` mild-praise rows like `C5-SIG-044, 046, 047, 049, 051`).
- **Changelog Pre-Check:** Query `shopify/dev-mcp` / Atlassian Cloud release notes *before* promoting a cluster to `cycle_06_candidates`, rejecting any pain natively shipped in 2025–2026.

### Upgrade 2: Enforce `>=5` Distinct Sources & Execute G2/Capterra Mining
- Cap any single source at **`<=40%`** of `cycle_06_signals.csv` (preventing Cycle 5's 68.3% Shopify concentration) and require **`distinct_sources >= 5`**.
- Actually run **`zen-studio-labs/g2-capterra-reviews-mcp`** (or `christart3/g2-reviews-scraper`) to collect **15+ verified mid-market B2B SaaS switching reviews** (e.g., NetSuite/ERP add-ons, compliance/SOC2/HIPAA automation, payroll/HRIS connectors, EDI/3PL, or vertical SaaS with `$99–$500+/mo` pricing backlash).

### Upgrade 3: Pre-Gate Autocomplete & Price-Anchor Check (`verify_trends_and_killcheck.py`)
- Run `verify_trends_and_killcheck.py` **before** candidate drafting; auto-drop any topic with `0` Google Autocomplete buyer-intent suggestions AND `< 5` recent `1–2★` paid reviews, or where the incumbent's core tier is `$0/mo` (like Redo).

---

## 5. Single Highest-Yield `next_cycle_focus`

**Mid-market B2B SaaS & multi-platform workflow gaps mined across `>=5` distinct paid sources (`G2/Capterra` switching reviews via `g2-capterra-reviews-mcp`, `apps.shopify.com` `$49+/mo` active non-native Ops/3PL/ERP apps, `WordPress` paid WooCommerce/agency plugins `>=$49/yr`, `Atlassian` `1–2★` paid Cloud add-ons `>=$29/mo`, and `HN` pricing-backlash threads)**—with strict pre-mining checks for native 2025–2026 platform absorption and delisted apps.
