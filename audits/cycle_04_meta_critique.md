# Cycle 4 Independent Meta-Self-Critique (`cycle_04_meta_critique.md`)

## 1. Scalar Evaluation & Ratchet Status

From `evaluate_cycle_metrics.py` and `autoresearch_results.tsv`:

| Metric | Cycle 2 (Baseline) | Cycle 3 (Improved) | Cycle 4 (Current) | Delta (C4 vs C3) |
|---|---:|---:|---:|---:|
| `total_signals` | 158 | 64 | 75 | +11 |
| `clean_buyer_complaint_pct` | 45.6% | 98.4% | **100.0%** | +1.6% |
| `distinct_sources` | 5 | 5 | **6** | +1 |
| `candidates_screened` | 12 | 12 | 12 | 0 |
| `gate_pass_count` | 4 | 4 | 5 | +1 |
| `critic_survivors` | 1 | 3 | **2** | -1 |
| `top_score_100` | 80.1 | 84.3 | **77.3** | **-7.0** |
| `catalog_total` | 1 | 4 | 6 | +2 |
| `ratchet_status` | `BASELINE` | `IMPROVED` | **`REGRESSED`** | **REGRESSED** |

**Diagnosis:** Signal cleanliness hit `100.0%`, yet the cycle **regressed** (`top_score_100` fell from `84.3` to `77.3`, and `critic_survivors` fell from `3` to `2`). Even one of the 3 "INVESTIGATE FURTHER" rows in `cycle_04_scorecard.csv` (`C4-CAND-10`, B2B Jira Sync) scored only `61.8/100`—below the `70+` bar. Cycle 4 solved *noise filtering* but failed *commercial signal sourcing*.

---

## 2. Measured Defects Across Pipeline Stages

### Defect 1 (#1 Bottleneck): Over-Reliance on HN/GitHub Drama & Zero Paid-B2B Marketplace Depth
Exact `source_platform` distribution in `cycle_04_signals.csv` (75 rows):
- `hacker_news`: **47 rows (62.7%)**
- `google_play_reviews`: **9 rows (12.0%)** (all mobile/companion apps: `com.shopify.mobile`, `com.shopify.pos`, `com.shopify.ping`, `com.datadog.app`, `cloud.jetbrains.air.mobile`)
- `github_issues`: **8 rows (10.7%)**
- `wordpress_reviews_rss`: **6 rows (8.0%)** (all free plugins: Easy MCP AI, Enable Media Replace, WP Rollback, Yoast Duplicate Post, Ultimate Member)
- `mozilla_amo_reviews`: **3 rows (4.0%)** (all free extensions: Toggl Track, Flag Cookies, Shortkeys)
- `atlassian_marketplace_paid`: **2 rows (2.7%)** (`C4-SIG-068`, `C4-SIG-069`)
- `apps.shopify.com` (paid B2B Shopify App Store reviews): **0 rows (0.0%)**

**Impact:** 73.3% of all signals (`47 + 8 = 55/75`) came from HN comments and GitHub issues—which skew toward developer/infra commentary rather than verified B2B software buyers—while paid B2B app stores accounted for only **2.7%** (`2/75` Atlassian rows, `0/75` Shopify App Store rows).

### Defect 2: Free-Plugin & Free-Extension Trap (4 of 7 Early Kills Failed Gate B + Gate D)
In `cycle_04_rejected.md`, four early-killed candidates (`C4-CAND-04`, `C4-CAND-11`, `C4-CAND-12`, and `C4-CAND-06`/`07`) were built from complaints on **free (`$0`)** WordPress plugins, Firefox extensions, or free mobile companion apps:
- `C4-CAND-04` (WP MCP & Media Replace): `$0` alternatives (**Devenia Replace Media**, **neo Replace**, **Agent Abilities for MCP**) already exist; zero proven paid spend (`Gate D`).
- `C4-CAND-11` (WP Rollback / Duplicate Post / Ultimate Member): `$0` plugins (**WPVivid**, **UpdraftPlus**, **Duplicate Page**) already solve >=80% (`Gate B`); zero paid spend (`Gate D`).
- `C4-CAND-12` (Browser Extensions): `$0` OSS (**Vimium C**, **Cookie-Editor**, **Cookie AutoDelete**) solve >=80% (`Gate B`); zero paid spend (`Gate D`).
- `C4-CAND-09` (Shopify mobile/POS/Inbox): `mine_b2b_ecosystems.py` fell back to `google_play_reviews` (`com.shopify.mobile`/`pos`/`ping`) instead of paid `apps.shopify.com` listings, forcing Sub-Idea B (Theme Rollback) to die at P0.

### Defect 3: Reactive Mining Before Buyer-Intent Verification (`0` Autocomplete Suggestions)
Five of the seven early-killed candidates (`C4-CAND-03`, `C4-CAND-04`, `C4-CAND-06`, `C4-CAND-11`, `C4-CAND-12`) returned **`0` Google Autocomplete buyer-intent suggestions** in `verify_trends_and_killcheck.py` (and `C4-CAND-06` had declining HN velocity `22` vs `26` = `0.85x`; `C4-CAND-07` was flat `23` vs `23` = `1.0x`). The pipeline mined HN/RSS complaints *first* and checked buyer search intent *last*, wasting 5 of 12 candidate slots on zero-pull topics.

### Defect 4: Platform-Absorbed & Single-Fix Churn Traps in Remaining Candidates
- `C4-CAND-01` (GitHub Actions cache poisoning) was already patched by GitHub's read-only cache tokens for untrusted triggers + 39% hosted runner price cut.
- `C4-CAND-03` (MCP auth/audit) was already standardized by the July/Oct 2026 MCP OAuth 2.1 spec + Stacklok **ToolHive**.
- `C4-CAND-05` (Supabase RLS leaks) was already covered by `$0` **Supabase Security Advisor** (`supabase db advisors`), Lovable pre-publish scans, and existing `$29–$49/mo` scanners (**SupaGuard**, **Vibe App Scanner**), plus Month-1 fix-once churn.
- `C4-CAND-08` (Vercel bandwidth shock) had `$0` **Cloudflare Free** / **Coolify** / **Dokploy** defaults and 100% churn-on-success.

### Defect 5: Missed High-WTP Angles in Cycle 4's Own Domains
- **Paid Shopify B2B Apps (`apps.shopify.com`):** Instead of `com.shopify.mobile` Play Store reviews, Cycle 4 missed paid Shopify App Store verticals with `$29–$299/mo` incumbent spend (e.g., B2B wholesale/net-terms portals, EDI/ERP order-sync connectors, returns/RMA & partial-refund automation, multi-location inventory/3PL reconciliation).
- **Paid Atlassian Cloud Add-ons (`cost=paid`):** Only 2 Atlassian signals were mined (`C4-SIG-068`, `C4-SIG-069`), missing high-ARPU Jira Service Management (JSM) asset/CMDB sync, compliance/audit-log export, and Confluence/Jira Forge-era workflow gaps.

---

## 3. New Open-Source Resources Discovered (`search_web`)

1. **`omkarcloud/shopify-reviews-scraper` & `usernam3/shopify-app-store-scraper`** (GitHub OSS)
   - *Solves:* Cycle 4's `0/75` paid Shopify App Store review coverage. Extracts structured Shopify App Store metadata, pricing tiers, ratings, and 1–3 star review bodies without Play Store fallbacks.
2. **`zen-studio-labs/g2-capterra-reviews-mcp`** (GitHub OSS MCP Server) + **Atlassian Marketplace REST API v2** (`marketplace.atlassian.com/rest/2/...` / `rowkeeper/atlassian-marketplace-apps`)
   - *Solves:* Cycle 4's 62.7% HN over-reliance and 2.7% Atlassian coverage. Pulls structured B2B SaaS reviews, pros/cons, reviewer roles, company sizes, and switching reasons from G2, Capterra, and TrustRadius, plus paginated paid Atlassian Cloud add-on reviews.

---

## 4. Concrete Upgrades for Cycle 5

### Upgrade 1: Enforce Paid-B2B Source Quotas & Ban Free-Plugin/Companion-App Traps (`mine_b2b_ecosystems.py`)
- Require **`>=50%` of `cycle_05_signals.csv`** to come from **verified paid B2B ecosystems** (`atlassian_marketplace_paid`, `shopify_app_store_paid`, `g2_capterra_reviews`, paid SaaS tiers) and **cap `hacker_news` + `github_issues` combined at `<=35%`**.
- In `mine_b2b_ecosystems.py`:
  - Add a **paid-plan gate** for `wordpress_reviews_rss` and `mozilla_amo_reviews` (drop any plugin/extension unless a verified paid tier >= `$29/mo` or >= `$99/yr` is documented in the signal).
  - Replace `google_play_reviews` Shopify/Datadog/JetBrains mobile companion apps with direct Shopify App Store scraping (`omkarcloud/shopify-reviews-scraper` or `obscura` MCP against `apps.shopify.com` categories in `SHOPIFY_CATEGORY_MAP`: `orders-and-shipping`, `finances`, `selling-products`, `store-management` filtered to paid plans).

### Upgrade 2: Pre-Gate Buyer Intent & Incumbent Changelog Check Before Shortlisting (`verify_trends_and_killcheck.py`)
- Run `verify_trends_and_killcheck.py` **before** promoting any cluster to the 12-candidate slate:
  - Auto-reject any topic with **`0` Google Autocomplete buyer-intent suggestions** across `alternative`, `pricing`, `best ... tool`, `how to automate ...` UNLESS it has `>=5` verified 1–3 star reviews on a **paid (`>=$29/mo`)** B2B marketplace app.
  - Auto-reject any topic where `get_hn_velocity()` shows `declining` (`<=0.85x`) AND no paid-marketplace reviews exist.
  - Add a mandatory **Incumbent Changelog & Bundled-Free Check** step before Phase 2 scoring to immediately drop platform-patched issues (like GH cache poisoning, MCP OAuth spec, or built-in `$0` advisors).

### Upgrade 3: Integrate `zen-studio-labs/g2-capterra-reviews-mcp` & Atlassian REST v2 Pagination
- Expand `atlassian_marketplace_paid` mining in `mine_b2b_ecosystems.py` to paginate `https://marketplace.atlassian.com/rest/2/addons/{addonKey}/reviews` (`cost=paid`, `hosting=cloud`, `1–3 stars`) across at least 15–20 high-install paid add-ons instead of stopping at 2 rows.
- Add G2/Capterra switching-reason extraction (via `zen-studio-labs/g2-capterra-reviews-mcp` or `obscura` MCP) for mid-market B2B SaaS categories where per-seat or renewal pricing backlash is documented.

---

## 5. Single Highest-Yield `next_cycle_focus`

**Paid Shopify App Store (`apps.shopify.com` `$29–$299/mo` B2B operations, wholesale/ERP sync, returns/RMA, and billing/reconciliation apps) + Paid Atlassian Cloud Marketplace (`$100+/mo` Jira/JSM workflow & asset-sync add-ons) + G2/Capterra mid-market SaaS switching reviews**—strictly enforcing `<=35%` HN/GitHub signals and `0` unmonetized free-plugin/extension candidates.
