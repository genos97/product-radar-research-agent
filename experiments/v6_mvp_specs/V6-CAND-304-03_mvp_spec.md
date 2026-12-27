# V6 Post-RANKED MVP Spec: V6-CAND-304-03 — Shopify Billing Tier Shock

> [!IMPORTANT]
> **WHY PREVIOUS VERSIONS (v1–v5) FAILED & WHAT V6 FIXES IN CODE:**
> - **v1–v3 failed:** Generic AI wrappers, tiny micro-patches, and consumer complaint-forwarding apps with zero verified willingness-to-pay.
> - **v4 failed:** Diluted `*_general` catch-all buckets, 5-star WordPress praise leaks, `"works fine"` / `$1.8B` macro-news money false positives, 0 Lane B India ranked, and 0 Red-Team kills.
> - **v5 failed (`0 RANKED`):** Over-relied on free developer bug trackers (GitHub Issues, StackOverflow, WP Support Forums) where users file technical bugs instead of budget-holding buyers losing real money or paying for painful software (`1.8%` money yield; `'Subscription'` plugin-name FPs).
> - **V6 Code-Enforced Fix:** Mine proven **commercial spend & money-bleed sources** (`shopify_app_reviews`, `remoteok_jobs`, `google_play_in`, `app_store_in_rss`, `hn_algolia` spend/price-hike comments, paid `mozilla_amo`, `devto_api`) + enforce the **Commercial Spend Gate** (`>= 2` verified money quotes from commercial sources; `P0_BUG_TRACKER_ONLY` kills bug-tracker-only ideas).


## BUILD_GATE (Mandatory)
- **Status:** `LOCKED_PENDING_VALIDATION` — Do NOT write production application code until a `north_star: true` test (`paid_pilot` / `paid_preorder`) records `outcome: passed` in `human/validation_results.yaml`.

## 1. ICP & Verified Commercial Spend Evidence
- **Lane:** `A_indie_b2b` | **Elo:** `1522.44` | **Purity:** `1.0`
- **Target Buyer:** Shopify & D2C merchants paying $100-$2,000/mo apps
- `shopify_app_reviews` (`pays_tool`): "I was shocked to see that Loox charged me €362.31 for just one month. For a review app, that is insane. Nothing about the pricing prepared me for a bill this high, and it feels com" ([EV-v6_run_301-SHOP2-003](https://apps.shopify.com/loox/reviews))
- `shopify_app_reviews` (`pays_person`): "Very disappointed with the Smile app and their support team. The customer service response time is extremely slow — even after seeing the messages, they take 2–3 days to reply back" ([EV-v6_run_302-SHOP2-002](https://apps.shopify.com/smile-io/reviews))
- `shopify_app_reviews` (`loses_money`): "A merge was required for an updated subscription version, was never informed that old version needed to be uninstalled, therefore was double charged for nearly 3 yrs before I notic" ([EV-v6_run_305-SHOP3-001](https://apps.shopify.com/bold-subscriptions/reviews))
- `shopify_app_reviews` (`loses_money`): "offers very limited customization options. To make matters worse, we recently discovered that our subscription widget has not been properly loading on desktop for weeks. When click" ([EV-v6_run_305-SHOP3-003](https://apps.shopify.com/bold-subscriptions/reviews))
- `shopify_app_reviews` (`loses_money`): "Customers who ordered within last month are now getting an error message stating that their return expired June 9th. WHAT? I have reached out to Loop for a week, multiple times wit" ([EV-v6_run_305-SHOP4-003](https://apps.shopify.com/loop-returns/reviews))

## 2. 2-Week, 1-Feature MVP Scope
- **Core Wedge:** Automated read-only audit + discrepancy/cost-leak alert for `Shopify Billing Tier Shock` (no bloated dashboard; single actionable report + webhook/CSV export).
- **Tech Stack:** Next.js / FastAPI lightweight worker + Paddle / Polar.sh ($29–$79/mo).

## 3. Pre-Launch Validation Landing Copy
- **Headline:** Stop losing money on `Shopify Billing Tier Shock` — 5-minute automated check.
- **Offer:** 14-day paid concierge pilot (100% refundable if it doesn't save more than its fee).
