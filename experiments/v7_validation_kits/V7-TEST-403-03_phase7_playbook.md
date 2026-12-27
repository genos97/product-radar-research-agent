# Phase 7 Validation Playbook: V7-TEST-403-03 — India High Ticket Ota Dispute (`V7-CAND-401-05`)

\
> [!IMPORTANT]
> **WHY PREVIOUS VERSIONS (v1–v6) FAILED OR LEAKED & WHAT V7 ENFORCES IN CODE:**
> - **v1–v3 failed:** Generic AI wrappers, tiny micro-patches, and consumer complaint-forwarding apps with 0 WTP.
> - **v4 failed:** Diluted `*_general` catch-all buckets, 5-star praise leaks, `"works fine"` / `\$1.8B` macro-news money FPs, 0 Lane B ranked, 0 Red-Team kills.
> - **v5 failed (`0 RANKED`):** Over-relied on free developer bug trackers (`1.8%` money yield; `'Subscription'` plugin-name FPs).
> - **v6 residual leaks (caught by dossier audit):** (1) `"blocked for one month"` & `₹3` micro-fee FPs in `money_verifier.py`, (2) Play Store HTML changelog snippets in `google_play_in`, (3) HN `"Who wants to be hired?"` cited in Red Team, (4) dev-forum spillover into India UPI, (5) narrow 2-source coverage missing US B2B SaaS & WP 1-star paid buyers.
> - **V7 Code-Enforced Fix:** Context-bound `"for one month"`, `₹1–₹19` micro-fee guard, HTML changelog filter, HN hiring exclusion in Red Team, strict dev-tracker exclusion from commercial buyer verticals, 30+ live-verified Global B2B & India B2B/SMB sources (`app_store_us_b2b_rss`, `wp_1star_reviews`, `shopify_app_reviews`, `google_play_in`, `app_store_in_rss`, `remoteok_jobs`), + **Phase 7 20-Point Validation Playbooks**.

## Weighted Scorecard: `74.6/100` (Evidence Confidence: `MEDIUM`)
- **Status:** `PARKED` | **Lane:** `B_india_consumer_smb` | **Elo:** `1545.53` | **Purity:** `1.0`
- **Commercial Spend Bar:** `8` commercial money quotes | `23` signals | `8` groups | `2` sources

## 20-Point Opportunity & Validation Breakdown
1. **Product Concept:** India High Ticket Ota Dispute Audit & Leak Guard
2. **Problem Being Solved:** hotel denied check-in, saying, "we don't have your booking". Since that day, I'm chasing MMT for refund, interestingly I'm still chasing, it's more than a month now. And they have the worst customer care team now. This i
3. **Target Customer (ICP):** Indian travelers & corporate travel bookers
4. **Verified Evidence & Source URLs:**
  - `google_play_in` (`loses_money`): "and needed to cancel as the date was incorrect within a minute. Was shocked to see there is no refund. Called the property and they were ready to issue a refund" ([EV-v7_run_401-GPIN2-004](https://play.google.com/store/apps/details?id=com.goibibo&hl=en_IN&gl=IN))
  - `google_play_in` (`pays_tool`): "Very disappointing experience with this flight booking app. They advertise attractive offers like a ₹1,000 instant discount on SBI Credit Card payments to attra" ([EV-v7_run_401-GPIN3-004](https://play.google.com/store/apps/details?id=com.cleartrip.android&hl=en_IN&gl=IN))
  - `google_play_in` (`pays_tool`): "This app is even worse and more useless. It only charges ₹20 as a booking fee, but what is the benefit if passengers cannot book tickets? The app shows the Tatk" ([EV-v7_run_401-GPIN4-005](https://play.google.com/store/apps/details?id=com.ixigo.train.ixitrain&hl=en_IN&gl=IN))
  - `app_store_in_rss` (`loses_money`): "Refund issue: No refund provided even if property gave NOC" ([EV-v7_run_401-IOS2-004](https://itunes.apple.com/in/review?id=631927169&type=Purple%20Software))
5. **Existing Solutions & Workarounds:** Manual billing reviews, spreadsheets, native vendor dashboards, support tickets.
6. **Competitor Comparison:**
| Incumbent / Workaround | Pricing | Core Gap |
|---|---|---|
| Manual spreadsheets & email support tickets | Free + 3–5h/mo ops time | Reactive; zero pre-renewal leak alerts |
| Native platform billing dashboards | Bundled | Incentivized against flagging unused tiers or double-billing |
7. **Unsolved Customer Gap:** Incumbent platforms do not proactively flag unused tiers, duplicate legacy apps, or statutory refund deadlines before money leaves the account.
8. **Proposed Product & Core Functionality:** 2-week read-only audit & leak alert for India High Ticket Ota Dispute.
9. **Why Customers Would Switch:** Read-only 5-minute setup, zero workflow lock-in, immediate dollar/rupee savings >10x subscription fee.
10. **Monetization Strategy:** Razorpay Payment Links + UPI AutoPay (₹199–₹499/mo)
11. **Pricing Hypothesis:** Refundable rescue/audit pilot first, converting to flat monthly monitoring (no % of savings friction).
12. **Bottom-Up TAM / SAM / SOM:** TAM: ~600k Indian GST-registered SMBs / digital merchants; SAM: ~80k active online/app-billing SMBs; SOM (Yr 1, 0.5%): 400 paying accounts @ ₹499/mo = ₹23.9L ARR (estimate, unvalidated until paid_preorder).
13. **Customer Acquisition Strategy:** Direct founder outreach to public 1–2★ reviewers & SMB ops communities + free read-only diagnostic calculator.
14. **Retention Strategy:** Pre-renewal 72h webhook/Slack/WhatsApp alerts + monthly reconciliation PDF for finance/tax records.
15. **Technical Feasibility:** 2-week 1-feature build (Python/FastAPI + Next.js, read-only OAuth/CSV, 1–2 engineers, <$50/mo infra).
16. **Major Risks:** Fix-once churn, API/export scope limits, incumbent bundling.
17. **Weighted Opportunity Score:** `74.6/100`
18. **Evidence Confidence:** `MEDIUM`
19. **Strongest Argument Against:** Resolve (distinct_sources:2<3) with commercial-spend evidence
20. **Cheapest Validation Experiment (`V7-TEST-403-03`):** `paid_preorder` (`north_star=True`) — Pass bar: `see kit`, cost cap `₹2,500`, `1.5` human hours.

## WHY THIS IDEA MIGHT FAIL
Resolve (distinct_sources:2<3) with commercial-spend evidence

## Zero-Code Day 1–14 Execution Kit
- **Landing Headline:** `Stop losing money on India High Ticket Ota Dispute — 5-minute automated leak audit.`
- **Copy-Paste Outreach Script:**
  > Hi [Name] — saw you manage India High Ticket Ota Dispute. We built a 5-min read-only audit that catches billing-tier spikes & duplicate charges before renewal. Would you test a ₹2,500-capped refundable pilot if it finds >3x its fee?
- **Day 1–3:** Publish 1-page landing + Stripe/Razorpay refundable deposit link (`V7-TEST-403-03`).
- **Day 4–10:** Send 20–50 targeted messages to verified ICP buyers; log every objection in `human/validation_results.yaml`.
- **Day 11–14:** **Kill Gate:** If conversions < pre-registered threshold, transition `V7-CAND-401-05` to `KILLED` (`BUILD_GATE` stays locked).
