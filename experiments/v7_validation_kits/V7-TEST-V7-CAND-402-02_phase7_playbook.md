# Phase 7 Validation Playbook: V7-TEST-V7-CAND-402-02 — Email Marketing Tier Shock (`V7-CAND-402-02`)

\
> [!IMPORTANT]
> **WHY PREVIOUS VERSIONS (v1–v6) FAILED OR LEAKED & WHAT V7 ENFORCES IN CODE:**
> - **v1–v3 failed:** Generic AI wrappers, tiny micro-patches, and consumer complaint-forwarding apps with 0 WTP.
> - **v4 failed:** Diluted `*_general` catch-all buckets, 5-star praise leaks, `"works fine"` / `\$1.8B` macro-news money FPs, 0 Lane B ranked, 0 Red-Team kills.
> - **v5 failed (`0 RANKED`):** Over-relied on free developer bug trackers (`1.8%` money yield; `'Subscription'` plugin-name FPs).
> - **v6 residual leaks (caught by dossier audit):** (1) `"blocked for one month"` & `₹3` micro-fee FPs in `money_verifier.py`, (2) Play Store HTML changelog snippets in `google_play_in`, (3) HN `"Who wants to be hired?"` cited in Red Team, (4) dev-forum spillover into India UPI, (5) narrow 2-source coverage missing US B2B SaaS & WP 1-star paid buyers.
> - **V7 Code-Enforced Fix:** Context-bound `"for one month"`, `₹1–₹19` micro-fee guard, HTML changelog filter, HN hiring exclusion in Red Team, strict dev-tracker exclusion from commercial buyer verticals, 30+ live-verified Global B2B & India B2B/SMB sources (`app_store_us_b2b_rss`, `wp_1star_reviews`, `shopify_app_reviews`, `google_play_in`, `app_store_in_rss`, `remoteok_jobs`), + **Phase 7 20-Point Validation Playbooks**.

## Weighted Scorecard: `68.2/100` (Evidence Confidence: `MEDIUM`)
- **Status:** `PARKED` | **Lane:** `A_indie_b2b` | **Elo:** `1476.07` | **Purity:** `1.0`
- **Commercial Spend Bar:** `2` commercial money quotes | `12` signals | `5` groups | `3` sources

## 20-Point Opportunity & Validation Breakdown
1. **Product Concept:** Email Marketing Tier Shock Audit & Leak Guard
2. **Problem Being Solved:** Five years with Klaviyo, and no way to stop overpaying. We have used Klaviyo for five years. For the last twelve months we paid the 210k tier, USD 2,300 a month, for a list where most profiles had not bought from us in o
3. **Target Customer (ICP):** Email marketers, D2C brands & CRM agencies
4. **Verified Evidence & Source URLs:**
  - `shopify_app_reviews` (`pays_tool`): "ITS A SCAM! DO NOT USE THIS APP! I paid $750 for nothing. I have a list of 200k emails and wanted to send unlimited emails. Luckily, I didn't subscribe to the $" ([EV-v7_run_402-SHOP1-001](https://apps.shopify.com/omnisend/reviews))
  - `shopify_app_reviews` (`pays_tool`): "out what they are. We used a very basic setup and forgot about it only to realize we were being charged $45+ USD a month for literally an email signup. If you'r" ([EV-v7_run_402-SHOP2-003](https://apps.shopify.com/privy/reviews))
5. **Existing Solutions & Workarounds:** Manual billing reviews, spreadsheets, native vendor dashboards, support tickets.
6. **Competitor Comparison:**
| Incumbent / Workaround | Pricing | Core Gap |
|---|---|---|
| Manual spreadsheets & email support tickets | Free + 3–5h/mo ops time | Reactive; zero pre-renewal leak alerts |
| Native platform billing dashboards | Bundled | Incentivized against flagging unused tiers or double-billing |
7. **Unsolved Customer Gap:** Incumbent platforms do not proactively flag unused tiers, duplicate legacy apps, or statutory refund deadlines before money leaves the account.
8. **Proposed Product & Core Functionality:** 2-week read-only audit & leak alert for Email Marketing Tier Shock.
9. **Why Customers Would Switch:** Read-only 5-minute setup, zero workflow lock-in, immediate dollar/rupee savings >10x subscription fee.
10. **Monetization Strategy:** Polar.sh / Paddle MoR ($49/mo) or Shopify Billing API
11. **Pricing Hypothesis:** Refundable rescue/audit pilot first, converting to flat monthly monitoring (no % of savings friction).
12. **Bottom-Up TAM / SAM / SOM:** TAM: ~2.1M active paid Shopify/SaaS SMBs globally; SAM: ~180k stores spending >$200/mo on app stacks; SOM (Yr 1, 0.25%): 450 stores @ $49/mo = $264.6k ARR (estimate, unvalidated until paid_pilot).
13. **Customer Acquisition Strategy:** Direct founder outreach to public 1–2★ reviewers & SMB ops communities + free read-only diagnostic calculator.
14. **Retention Strategy:** Pre-renewal 72h webhook/Slack/WhatsApp alerts + monthly reconciliation PDF for finance/tax records.
15. **Technical Feasibility:** 2-week 1-feature build (Python/FastAPI + Next.js, read-only OAuth/CSV, 1–2 engineers, <$50/mo infra).
16. **Major Risks:** Fix-once churn, API/export scope limits, incumbent bundling.
17. **Weighted Opportunity Score:** `68.2/100`
18. **Evidence Confidence:** `MEDIUM`
19. **Strongest Argument Against:** Resolve (independent_signals:12<15, confirmed_money:2<3) with commercial-spend evidence
20. **Cheapest Validation Experiment (`V7-TEST-V7-CAND-402-02`):** `paid_pilot` (`north_star=True`) — Pass bar: `>=2 paying pilots from >=20 approached`, cost cap `₹2,500`, `1.5` human hours.

## WHY THIS IDEA MIGHT FAIL
Resolve (independent_signals:12<15, confirmed_money:2<3) with commercial-spend evidence

## Zero-Code Day 1–14 Execution Kit
- **Landing Headline:** `Stop losing money on Email Marketing Tier Shock — 5-minute automated leak audit.`
- **Copy-Paste Outreach Script:**
  > Hi [Name] — saw you manage Email Marketing Tier Shock. We built a 5-min read-only audit that catches billing-tier spikes & duplicate charges before renewal. Would you test a ₹2,500-capped refundable pilot if it finds >3x its fee?
- **Day 1–3:** Publish 1-page landing + Stripe/Razorpay refundable deposit link (`V7-TEST-V7-CAND-402-02`).
- **Day 4–10:** Send 20–50 targeted messages to verified ICP buyers; log every objection in `human/validation_results.yaml`.
- **Day 11–14:** **Kill Gate:** If conversions < pre-registered threshold, transition `V7-CAND-402-02` to `KILLED` (`BUILD_GATE` stays locked).
