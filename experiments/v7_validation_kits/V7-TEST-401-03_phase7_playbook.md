# Phase 7 Validation Playbook: V7-TEST-401-03 — Wp Agency Plugin Renewal Trap (`V7-CAND-401-04`)

\
> [!IMPORTANT]
> **WHY PREVIOUS VERSIONS (v1–v6) FAILED OR LEAKED & WHAT V7 ENFORCES IN CODE:**
> - **v1–v3 failed:** Generic AI wrappers, tiny micro-patches, and consumer complaint-forwarding apps with 0 WTP.
> - **v4 failed:** Diluted `*_general` catch-all buckets, 5-star praise leaks, `"works fine"` / `\$1.8B` macro-news money FPs, 0 Lane B ranked, 0 Red-Team kills.
> - **v5 failed (`0 RANKED`):** Over-relied on free developer bug trackers (`1.8%` money yield; `'Subscription'` plugin-name FPs).
> - **v6 residual leaks (caught by dossier audit):** (1) `"blocked for one month"` & `₹3` micro-fee FPs in `money_verifier.py`, (2) Play Store HTML changelog snippets in `google_play_in`, (3) HN `"Who wants to be hired?"` cited in Red Team, (4) dev-forum spillover into India UPI, (5) narrow 2-source coverage missing US B2B SaaS & WP 1-star paid buyers.
> - **V7 Code-Enforced Fix:** Context-bound `"for one month"`, `₹1–₹19` micro-fee guard, HTML changelog filter, HN hiring exclusion in Red Team, strict dev-tracker exclusion from commercial buyer verticals, 30+ live-verified Global B2B & India B2B/SMB sources (`app_store_us_b2b_rss`, `wp_1star_reviews`, `shopify_app_reviews`, `google_play_in`, `app_store_in_rss`, `remoteok_jobs`), + **Phase 7 20-Point Validation Playbooks**.

## Weighted Scorecard: `62.4/100` (Evidence Confidence: `LOW`)
- **Status:** `PARKED` | **Lane:** `A_indie_b2b` | **Elo:** `1476.84` | **Purity:** `1.0`
- **Commercial Spend Bar:** `0` commercial money quotes | `14` signals | `5` groups | `1` sources

## 20-Point Opportunity & Validation Breakdown
1. **Product Concept:** Wp Agency Plugin Renewal Trap Audit & Leak Guard
2. **Problem Being Solved:** [UpdraftPlus: WP Backup & Migration Plugin] This plugin doesn’t work properly (1 star): Replies: 3 Rating: 1 star Bad experience: connected with Google Drive sucdessfully and it uploaded backup, but when I tried to resto
3. **Target Customer (ICP):** WordPress agencies & WooCommerce store owners
4. **Verified Evidence & Source URLs:**
  - `wp_1star_reviews` (`none`): "[UpdraftPlus: WP Backup & Migration Plugin] This plugin doesn’t work properly (1 star): Replies: 3 Rating: 1 star Bad experience: connected with Google Drive su" ([EV-v7_run_401-WP1S1-001](https://wordpress.org/support/topic/this-plugin-doesnt-work-properly/))
  - `wp_1star_reviews` (`none`): "[UpdraftPlus: WP Backup & Migration Plugin] Security Issue with this plugin (1 star): Replies: 1 Rating: 1 star An attacker sent an UpdraftCentral command— plug" ([EV-v7_run_401-WP1S1-003](https://wordpress.org/support/topic/security-issue-with-this-plugin/))
  - `wp_1star_reviews` (`none`): "[UpdraftPlus: WP Backup & Migration Plugin] Terrible plugin. Have no control over it once downloaded. (1 star): Replies: 1 Rating: 1 star you cannot delete the " ([EV-v7_run_401-WP1S1-006](https://wordpress.org/support/topic/terrible-plugin-have-no-control-over-it-once-downloaded/))
5. **Existing Solutions & Workarounds:** Manual billing reviews, spreadsheets, native vendor dashboards, support tickets.
6. **Competitor Comparison:**
| Incumbent / Workaround | Pricing | Core Gap |
|---|---|---|
| Manual spreadsheets & email support tickets | Free + 3–5h/mo ops time | Reactive; zero pre-renewal leak alerts |
| Native platform billing dashboards | Bundled | Incentivized against flagging unused tiers or double-billing |
7. **Unsolved Customer Gap:** Incumbent platforms do not proactively flag unused tiers, duplicate legacy apps, or statutory refund deadlines before money leaves the account.
8. **Proposed Product & Core Functionality:** 2-week read-only audit & leak alert for Wp Agency Plugin Renewal Trap.
9. **Why Customers Would Switch:** Read-only 5-minute setup, zero workflow lock-in, immediate dollar/rupee savings >10x subscription fee.
10. **Monetization Strategy:** Polar.sh / Paddle MoR ($49/mo) or Shopify Billing API
11. **Pricing Hypothesis:** Refundable rescue/audit pilot first, converting to flat monthly monitoring (no % of savings friction).
12. **Bottom-Up TAM / SAM / SOM:** TAM: ~2.1M active paid Shopify/SaaS SMBs globally; SAM: ~180k stores spending >$200/mo on app stacks; SOM (Yr 1, 0.25%): 450 stores @ $49/mo = $264.6k ARR (estimate, unvalidated until paid_pilot).
13. **Customer Acquisition Strategy:** Direct founder outreach to public 1–2★ reviewers & SMB ops communities + free read-only diagnostic calculator.
14. **Retention Strategy:** Pre-renewal 72h webhook/Slack/WhatsApp alerts + monthly reconciliation PDF for finance/tax records.
15. **Technical Feasibility:** 2-week 1-feature build (Python/FastAPI + Next.js, read-only OAuth/CSV, 1–2 engineers, <$50/mo infra).
16. **Major Risks:** Fix-once churn, API/export scope limits, incumbent bundling.
17. **Weighted Opportunity Score:** `62.4/100`
18. **Evidence Confidence:** `LOW`
19. **Strongest Argument Against:** Resolve (independent_signals:14<15, distinct_sources:1<3, confirmed_money:0<3, commercial_money:0<2) with commercial-spend evidence
20. **Cheapest Validation Experiment (`V7-TEST-401-03`):** `paid_pilot` (`north_star=True`) — Pass bar: `see kit`, cost cap `₹2,500`, `1.5` human hours.

## WHY THIS IDEA MIGHT FAIL
Resolve (independent_signals:14<15, distinct_sources:1<3, confirmed_money:0<3, commercial_money:0<2) with commercial-spend evidence

## Zero-Code Day 1–14 Execution Kit
- **Landing Headline:** `Stop losing money on Wp Agency Plugin Renewal Trap — 5-minute automated leak audit.`
- **Copy-Paste Outreach Script:**
  > Hi [Name] — saw you manage Wp Agency Plugin Renewal Trap. We built a 5-min read-only audit that catches billing-tier spikes & duplicate charges before renewal. Would you test a ₹2,500-capped refundable pilot if it finds >3x its fee?
- **Day 1–3:** Publish 1-page landing + Stripe/Razorpay refundable deposit link (`V7-TEST-401-03`).
- **Day 4–10:** Send 20–50 targeted messages to verified ICP buyers; log every objection in `human/validation_results.yaml`.
- **Day 11–14:** **Kill Gate:** If conversions < pre-registered threshold, transition `V7-CAND-401-04` to `KILLED` (`BUILD_GATE` stays locked).
