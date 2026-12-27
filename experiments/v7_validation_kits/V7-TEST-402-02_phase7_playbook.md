# Phase 7 Validation Playbook: V7-TEST-402-02 — Shopify Billing Tier Shock (`V7-CAND-401-03`)

\
> [!IMPORTANT]
> **WHY PREVIOUS VERSIONS (v1–v6) FAILED OR LEAKED & WHAT V7 ENFORCES IN CODE:**
> - **v1–v3 failed:** Generic AI wrappers, tiny micro-patches, and consumer complaint-forwarding apps with 0 WTP.
> - **v4 failed:** Diluted `*_general` catch-all buckets, 5-star praise leaks, `"works fine"` / `\$1.8B` macro-news money FPs, 0 Lane B ranked, 0 Red-Team kills.
> - **v5 failed (`0 RANKED`):** Over-relied on free developer bug trackers (`1.8%` money yield; `'Subscription'` plugin-name FPs).
> - **v6 residual leaks (caught by dossier audit):** (1) `"blocked for one month"` & `₹3` micro-fee FPs in `money_verifier.py`, (2) Play Store HTML changelog snippets in `google_play_in`, (3) HN `"Who wants to be hired?"` cited in Red Team, (4) dev-forum spillover into India UPI, (5) narrow 2-source coverage missing US B2B SaaS & WP 1-star paid buyers.
> - **V7 Code-Enforced Fix:** Context-bound `"for one month"`, `₹1–₹19` micro-fee guard, HTML changelog filter, HN hiring exclusion in Red Team, strict dev-tracker exclusion from commercial buyer verticals, 30+ live-verified Global B2B & India B2B/SMB sources (`app_store_us_b2b_rss`, `wp_1star_reviews`, `shopify_app_reviews`, `google_play_in`, `app_store_in_rss`, `remoteok_jobs`), + **Phase 7 20-Point Validation Playbooks**.

## Weighted Scorecard: `75.4/100` (Evidence Confidence: `HIGH`)
- **Status:** `RANKED` | **Lane:** `A_indie_b2b` | **Elo:** `1499.59` | **Purity:** `1.0`
- **Commercial Spend Bar:** `4` commercial money quotes | `23` signals | `11` groups | `4` sources

## 20-Point Opportunity & Validation Breakdown
1. **Product Concept:** Shopify Billing Tier Shock Audit & Leak Guard
2. **Problem Being Solved:** Revue Shopify: This app sucks I try to get a refund for a month and we did it before the 24 hours and they still didn’t let this I do not recommend.
3. **Target Customer (ICP):** Shopify & D2C merchants paying $100-$2,000/mo apps
4. **Verified Evidence & Source URLs:**
  - `shopify_app_reviews` (`pays_tool`): "Charged $399.99 on a $49.99 plan — and support couldn't explain why. We were on the $49.99/mo plan and got billed $399.99 for July in "order" charges. Their pri" ([EV-v7_run_401-SHOP1-004](https://apps.shopify.com/loox/reviews))
  - `shopify_app_reviews` (`pays_tool`): "has completely destroyed my trust. The Convert plan is advertised as unlimited orders for $49.99/month. Based on that, I reasonably expected my monthly cost to " ([EV-v7_run_401-SHOP1-005](https://apps.shopify.com/loox/reviews))
  - `shopify_app_reviews` (`loses_money`): "Customers who ordered within last month are now getting an error message stating that their return expired June 9th. WHAT? I have reached out to Loop for a week" ([EV-v7_run_401-SHOP3-003](https://apps.shopify.com/loop-returns/reviews))
  - `shopify_app_reviews` (`pays_tool`): "- which we never use. They were hacked, and did not inform ANY of their customers. I have been charged $18,230.00 - and now have to work to get this cash back f" ([EV-v7_run_401-V7-CAND-401-03-SH3-006](https://apps.shopify.com/shipstation/reviews))
5. **Existing Solutions & Workarounds:** Manual billing reviews, spreadsheets, native vendor dashboards, support tickets.
6. **Competitor Comparison:**
| Incumbent / Workaround | Pricing | Core Gap |
|---|---|---|
| Manual spreadsheets & email support tickets | Free + 3–5h/mo ops time | Reactive; zero pre-renewal leak alerts |
| Native platform billing dashboards | Bundled | Incentivized against flagging unused tiers or double-billing |
7. **Unsolved Customer Gap:** Incumbent platforms do not proactively flag unused tiers, duplicate legacy apps, or statutory refund deadlines before money leaves the account.
8. **Proposed Product & Core Functionality:** 2-week read-only audit & leak alert for Shopify Billing Tier Shock.
9. **Why Customers Would Switch:** Read-only 5-minute setup, zero workflow lock-in, immediate dollar/rupee savings >10x subscription fee.
10. **Monetization Strategy:** Polar.sh / Paddle MoR ($49/mo) or Shopify Billing API
11. **Pricing Hypothesis:** Refundable rescue/audit pilot first, converting to flat monthly monitoring (no % of savings friction).
12. **Bottom-Up TAM / SAM / SOM:** TAM: ~2.1M active paid Shopify/SaaS SMBs globally; SAM: ~180k stores spending >$200/mo on app stacks; SOM (Yr 1, 0.25%): 450 stores @ $49/mo = $264.6k ARR (estimate, unvalidated until paid_pilot).
13. **Customer Acquisition Strategy:** Direct founder outreach to public 1–2★ reviewers & SMB ops communities + free read-only diagnostic calculator.
14. **Retention Strategy:** Pre-renewal 72h webhook/Slack/WhatsApp alerts + monthly reconciliation PDF for finance/tax records.
15. **Technical Feasibility:** 2-week 1-feature build (Python/FastAPI + Next.js, read-only OAuth/CSV, 1–2 engineers, <$50/mo infra).
16. **Major Risks:** Fix-once churn, API/export scope limits, incumbent bundling.
17. **Weighted Opportunity Score:** `75.4/100`
18. **Evidence Confidence:** `HIGH`
19. **Strongest Argument Against:** 
20. **Cheapest Validation Experiment (`V7-TEST-402-02`):** `paid_pilot` (`north_star=True`) — Pass bar: `see kit`, cost cap `₹2,500`, `1.5` human hours.

## WHY THIS IDEA MIGHT FAIL


## Zero-Code Day 1–14 Execution Kit
- **Landing Headline:** `Stop losing money on Shopify Billing Tier Shock — 5-minute automated leak audit.`
- **Copy-Paste Outreach Script:**
  > Hi [Name] — saw you manage Shopify Billing Tier Shock. We built a 5-min read-only audit that catches billing-tier spikes & duplicate charges before renewal. Would you test a ₹2,500-capped refundable pilot if it finds >3x its fee?
- **Day 1–3:** Publish 1-page landing + Stripe/Razorpay refundable deposit link (`V7-TEST-402-02`).
- **Day 4–10:** Send 20–50 targeted messages to verified ICP buyers; log every objection in `human/validation_results.yaml`.
- **Day 11–14:** **Kill Gate:** If conversions < pre-registered threshold, transition `V7-CAND-401-03` to `KILLED` (`BUILD_GATE` stays locked).
