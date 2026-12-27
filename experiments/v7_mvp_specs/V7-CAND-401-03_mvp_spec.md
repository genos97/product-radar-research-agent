# V6 Post-RANKED MVP Spec: V7-CAND-401-03 — Shopify Billing Tier Shock

\
> [!IMPORTANT]
> **WHY PREVIOUS VERSIONS (v1–v6) FAILED OR LEAKED & WHAT V7 ENFORCES IN CODE:**
> - **v1–v3 failed:** Generic AI wrappers, tiny micro-patches, and consumer complaint-forwarding apps with 0 WTP.
> - **v4 failed:** Diluted `*_general` catch-all buckets, 5-star praise leaks, `"works fine"` / `\$1.8B` macro-news money FPs, 0 Lane B ranked, 0 Red-Team kills.
> - **v5 failed (`0 RANKED`):** Over-relied on free developer bug trackers (`1.8%` money yield; `'Subscription'` plugin-name FPs).
> - **v6 residual leaks (caught by dossier audit):** (1) `"blocked for one month"` & `₹3` micro-fee FPs in `money_verifier.py`, (2) Play Store HTML changelog snippets in `google_play_in`, (3) HN `"Who wants to be hired?"` cited in Red Team, (4) dev-forum spillover into India UPI, (5) narrow 2-source coverage missing US B2B SaaS & WP 1-star paid buyers.
> - **V7 Code-Enforced Fix:** Context-bound `"for one month"`, `₹1–₹19` micro-fee guard, HTML changelog filter, HN hiring exclusion in Red Team, strict dev-tracker exclusion from commercial buyer verticals, 30+ live-verified Global B2B & India B2B/SMB sources (`app_store_us_b2b_rss`, `wp_1star_reviews`, `shopify_app_reviews`, `google_play_in`, `app_store_in_rss`, `remoteok_jobs`), + **Phase 7 20-Point Validation Playbooks**.


## BUILD_GATE (Mandatory)
- **Status:** `LOCKED_PENDING_VALIDATION` — Do NOT write production application code until a `north_star: true` test (`paid_pilot` / `paid_preorder`) records `outcome: passed` in `human/validation_results.yaml`.

## 1. ICP & Verified Commercial Spend Evidence
- **Lane:** `A_indie_b2b` | **Elo:** `1499.59` | **Purity:** `1.0`
- **Target Buyer:** Shopify & D2C merchants paying $100-$2,000/mo apps
- `shopify_app_reviews` (`pays_tool`): "Charged $399.99 on a $49.99 plan — and support couldn't explain why. We were on the $49.99/mo plan and got billed $399.99 for July in "order" charges. Their pricing says "300 order" ([EV-v7_run_401-SHOP1-004](https://apps.shopify.com/loox/reviews))
- `shopify_app_reviews` (`pays_tool`): "has completely destroyed my trust. The Convert plan is advertised as unlimited orders for $49.99/month. Based on that, I reasonably expected my monthly cost to remain around $50. I" ([EV-v7_run_401-SHOP1-005](https://apps.shopify.com/loox/reviews))
- `shopify_app_reviews` (`loses_money`): "Customers who ordered within last month are now getting an error message stating that their return expired June 9th. WHAT? I have reached out to Loop for a week, multiple times wit" ([EV-v7_run_401-SHOP3-003](https://apps.shopify.com/loop-returns/reviews))
- `shopify_app_reviews` (`pays_tool`): "- which we never use. They were hacked, and did not inform ANY of their customers. I have been charged $18,230.00 - and now have to work to get this cash back from Canada Post and " ([EV-v7_run_401-V7-CAND-401-03-SH3-006](https://apps.shopify.com/shipstation/reviews))
- `shopify_app_reviews` (`pays_tool`): "I originally signed up for a monthly plan of $15 to create a pop-up. Without knowing, I have been charged $45 monthly for my users which don't have anything to do with the use of t" ([EV-v7_run_402-SHOP2-001](https://apps.shopify.com/privy/reviews))

## 2. 2-Week, 1-Feature MVP Scope
- **Core Wedge:** Automated read-only audit + discrepancy/cost-leak alert for `Shopify Billing Tier Shock` (no bloated dashboard; single actionable report + webhook/CSV export).
- **Tech Stack:** Next.js / FastAPI lightweight worker + Paddle / Polar.sh ($29–$79/mo).

## 3. Pre-Launch Validation Landing Copy
- **Headline:** Stop losing money on `Shopify Billing Tier Shock` — 5-minute automated check.
- **Offer:** 14-day paid concierge pilot (100% refundable if it doesn't save more than its fee).
