# Cycle 9 Meta-Self-Critique (`cycle_09_meta_critique.md`)

**Evaluator Verdict:** `ratchet_status: IMPROVED` (`top_score_100: 85.1`, `catalog_total: 12`, `critic_survivors: 1`), **but** Cycle 9 suffered a **90.9% candidate kill rate (10/11 killed)** because signal mining over-indexed on `$0` free extensions, platform-EOL/native-feature traps, mobile-heavy >4-week apps, and a previously killed topic (`Jira PDF/Excel export`).

---

## 1. Locked Scalar Metrics (`evaluate_cycle_metrics.py`)

| Metric | Cycle 8 | Cycle 9 | Delta | Audit Assessment |
|---|---:|---:|---:|---|
| `total_signals` | 61 | 59 | -2 | Adequate volume, poor source allocation |
| `clean_buyer_complaint_pct` | 100.0% | 100.0% | 0.0% | **Inflated by evaluator blind spot** (see Defect #2) |
| `distinct_sources` | 2 | 7 | +5 | Broadened, but 4 of 7 sources yielded 0 survivors |
| `candidates_screened` | 12 | 11 | -1 | 7 killed in Phase 2; 3 killed at P0 by Critic |
| `gate_pass_count` | 4 | 4 | 0 | 36.4% pass rate; 63.6% wasted before Critic |
| `critic_survivors` | 1 | 1 | 0 | 9.1% end-to-end yield (`C9-CAND-07` only) |
| `top_score_100` | 81.9 | 85.1 | +3.2 | New high (`C9-CAND-07`: Shopify B2B Wholesale) |
| `catalog_total` | 11 | 12 | +1 | `ratchet_status`: `IMPROVED` |

---

## 2. Measured Defects in Cycle 9

### Defect #1 (Bottleneck #1): Pre-Mining Spend & Platform-Native Waste (63.6% Phase-2 Kill Rate)
- **Evidence:** 7 of 11 candidates (`C9-CAND-02`, `03`, `05`, `06`, `09`, `10`, `11`) failed Phase-2 Hard Gates before reaching specialist evaluation.
- **Breakdown of wasted signals in `cycle_09_signals.csv` (59 rows total):**
  - `mozilla_amo_reviews` (6 rows, `C9-SIG-051`–`056`, 10.2%): All 6 targeted **Firefox Multi-Account Containers** (`$0` free extension), failing **Gate B** (FoxyProxy Standard is `$0` free) and **Gate D** (zero paid spend).
  - `apple_app_store` (12 rows, `C9-SIG-034`–`045`, 20.3%): All 12 targeted **Mitti (SafetyCulture)** and **CompanyCam**, failing **Gate A** (`companycam.com/pricing` is demo-gated), **Gate E** (>4 weeks offline iOS/Android video R&D), and `verify_trends_and_killcheck.py` (`AUTO_REJECT`, HN `22/31 = 0.71x`).
  - `chrome_web_store` (2 rows, `C9-SIG-057`–`058`, 3.4%): Targeted **Tab Manager by Workona** (`$6–$8/mo`, sub-`$29/mo` anchor) against `$0` native Chrome Saved Tab Groups (**Gate B**).
  - `atlassian_marketplace_paid` (25 rows, 42.4%): Over-concentrated on Forge-migrated/EOL/native-covered Atlassian categories (`ScriptRunner`, `JSU`/`JMWE`, `Zephyr`/`Backbone`), causing 3 Phase-2 kills and 2 Critic P0 kills.
- **Contrast:** The **only** survivor (`C9-CAND-07`, score `85.1`, SOM `$59.9k–$119.3k`) came from **`shopify_app_store`** paid B2B apps (`Wholesale Pricing Discount B2B`), which received only **5 signals (8.5%)** in Cycle 9.

### Defect #2: `evaluate_cycle_metrics.py` `clean_buyer_complaint_pct` Blind Spot (100.0% False Clean)
- **Evidence:** `cycle_09_signals.csv` scored `100.0%` clean despite:
  1. **Zero-spend rows passing `spend_signal`:** `C9-SIG-051`–`056` list `"Multi-account session isolation workflow (agency/ops)"` in `spend_signal` with no dollar price, paid tier, or paid-addon tag.
  2. **Non-complaint / positive 3★ review:** `C9-SIG-036` (`3★`) reads *"Really enjoy the app absolutely has potential to be five stars in the future just slight connectivity issues in some areas."*
  3. **Single-thread candidate construction:** `C9-CAND-08` (WooCommerce EU VAT) was synthesized from **1 signal** (`C9-SIG-059`), had `0` Google Autocomplete hits, a `$39/yr` (`$3.25/mo`) price ceiling, and was already patched by WP Overnight.

### Defect #3: `tested_topics_memory.json` Leakage into Phase 3 (`C9-CAND-04`)
- **Evidence:** `C9-CAND-04` (Jira Issue/PDF/Excel Export Hard Caps & Broken Cloud Renderers) consumed 6 signals (`C9-SIG-017`, `C9-SIG-020`–`024`), passed Phase 2, and was only killed at P0 by `product-radar-fatal-flaw-critic` because the topic was **already killed in `tested_topics_memory.json`** (alongside Forge headless-Chromium constraints and `0` Google Autocomplete hits).

### Defect #4: Single-App Over-Sampling & Orphaned Signals
- **Evidence:** `Booster for WooCommerce` accounted for 6 of 8 `wordpress_reviews_rss` signals (`C9-SIG-026`–`031`), while `Paid Membership Subscriptions` (`C9-SIG-032`) and `Back In Stock Notifier` (`C9-SIG-033`) had 1 signal each and never formed viable multi-signal candidates.

---

## 3. New Open-Source Resources Discovered (`search_web`)

1. **`usernam3/shopify-app-store-scraper`** — [GitHub](https://github.com/usernam3/shopify-app-store-scraper)
   - **What it does:** Python (Scrapy) crawler extracting structured Shopify App Store `apps`, `categories`, `pricing_plans`, `pricing_plan_features`, and `reviews`.
   - **Why it fixes Cycle 9's #1 bottleneck:** Enables automated pre-filtering to **only** scrape reviews for Shopify B2B/merchant apps with verified paid plans `>= $29/mo` (the exact segment that produced Cycle 9's `85.1` winner `C9-CAND-07`, which was starved at 8.5% of signals).
2. **`omkarcloud/chrome-web-store-scraper`** — [GitHub](https://github.com/omkarcloud/chrome-web-store-scraper)
   - **What it does:** Proxy-free Python scraper extracting Chrome Web Store extension metadata, install/user counts, developer contacts, and paginated reviews into clean JSON.
   - **Why it fixes Cycle 9's #1 bottleneck:** Replaces manual/ad-hoc extension scraping and enforces an automated minimum install/paid-companion filter before signals enter `cycle_10_signals.csv`.

---

## 4. Concrete Upgrades for Cycle 10

1. **Enforce Paid-Anchor & Platform-Exclusion Pre-Filter Before Mining (`product-radar-signal-miner`):**
   - **Ban `$0` free-only extension stores** (`mozilla_amo_reviews`) unless the target has an explicit `>= $29/mo` paid SaaS companion URL verified before logging.
   - **Ban mobile-first offline field apps** (`apple_app_store` / Google Play requiring >4 weeks native iOS/Android video/offline sync) to eliminate `Gate E` kills.
   - **Reallocate signal quota:** Raise `shopify_app_store` (paid B2B apps `>= $29/mo` via `usernam3/shopify-app-store-scraper` patterns) from **8.5% -> 35%+** of `cycle_10_signals.csv`, and cap `atlassian_marketplace_paid` at **20%** (excluding Jira Data Center EOL and Forge-migrated macro/export categories).
2. **Require `tested_topics_memory.json` & Multi-Signal Check in `product-radar-early-kill-checker`:**
   - Reject any candidate in Phase 2 (before Critic) if it matches a previously killed topic in `tested_topics_memory.json` (`C9-CAND-04` leak) or has `< 3` independent verbatim signals (`C9-CAND-08` single-thread leak).
3. **Tighten `evaluate_cycle_metrics.py` Cleanliness Validation:**
   - Fail `clean_buyer_complaint_pct` on any row whose `spend_signal` lacks a verified paid-tier/price indicator (`$`, `paid`, `plan`, `subscription`, `seat`) or whose `rating_or_score` is `>= 3★` without an explicit defect/churn statement (catching `C9-SIG-036` and `C9-SIG-051`–`056`).
4. **Highest-Yield `next_cycle_focus`:**
   - **Paid Shopify App Store B2B & Merchant-Ops Apps (`>= $29/mo`, 400–5,000 reviews) + Non-Native B2B SaaS Extensions (`Chrome Web Store` / `WordPress` paid tiers `>= $29/mo`):** Specifically target checkout-breaking, inventory/fulfillment-sync, and B2B pricing/invoicing apps where Shopify native features do not cover the workflow.
