# Phase 7 Validation Playbook: V7-TEST-404-03 — India High Ticket Ota Dispute (`V7-CAND-401-05`)

> [!IMPORTANT]
> **WHY PREVIOUS VERSIONS (v1–v6) FAILED OR LEAKED & WHAT V7 ENFORCES IN CODE:**
> - **v1–v3 failed:** Generic AI wrappers, tiny micro-patches, and consumer complaint-forwarding apps with 0 WTP.
> - **v4 failed:** Diluted `*_general` catch-all buckets, 5-star praise leaks, `"works fine"` / `\$1.8B` macro-news money FPs, 0 Lane B ranked, 0 Red-Team kills.
> - **v5 failed (`0 RANKED`):** Over-relied on free developer bug trackers (`1.8%` money yield; `'Subscription'` plugin-name FPs).
> - **v6 residual leaks (caught by dossier audit):** (1) `"blocked for one month"` & `₹3` micro-fee FPs in `money_verifier.py`, (2) Play Store HTML changelog snippets in `google_play_in`, (3) HN `"Who wants to be hired?"` cited in Red Team, (4) dev-forum spillover into India UPI, (5) narrow 2-source coverage missing US B2B SaaS & WP 1-star paid buyers.
> - **V7 Code-Enforced Fix:** Context-bound `"for one month"`, `₹1–₹19` micro-fee guard, HTML changelog filter, HN hiring exclusion in Red Team, strict dev-tracker exclusion from commercial buyer verticals, 30+ live-verified Global B2B & India B2B/SMB sources (`app_store_us_b2b_rss`, `wp_1star_reviews`, `shopify_app_reviews`, `google_play_in`, `app_store_in_rss`, `remoteok_jobs`), + **Phase 7 20-Point Validation Playbooks**.

## Weighted Scorecard: `58.8/100` (Evidence Confidence: `MEDIUM`)
- **Status:** `PARKED` | **Lane:** `B_india_consumer_smb` | **Elo:** `1545.53` | **Purity:** `1.0`
- **Commercial Spend Bar:** `8` commercial money quotes | `23` signals | `8` groups | `2` sources

## 20-Point Opportunity & Validation Breakdown
1. **Product Concept:** India High Ticket Ota Dispute Audit & Leak Guard
2. **Problem Being Solved:** Indian travelers across MakeMyTrip, Goibibo, Cleartrip, ixigo, and EaseMyTrip report denied hotel check-ins, cancelled-flight refunds stuck 20 days to 8 months (including 87k pending on MMT, EV-v7_run_401-GPIN1-005, https://play.google.com/store/apps/details?id=com.makemytrip&hl=en_IN&gl=IN), ₹10,000 promised refunds unpaid on Cleartrip (EV-v7_run_401-V7-CAND-401-05-IOS3-007, https://itunes.apple.com/in/review?id=531324961&type=Purple%20Software), wallet lock-ins instead of bank refunds (EV-v7_run_401-V7-CAND-401-05-GP2-006, https://play.google.com/store/apps/details?id=com.goibibo&hl=en_IN&gl=IN), and convenience-fee retention on airline-cancelled flights (GP1-008, GP3-010). It holds the highest Elo (1545.53) and 8/8 audited commercial-money rows across 23 signals—zero macro-news/praise-bar gaming—yet stays PARKED strictly on distinct_sources=2<3 (only google_play_in and app_store_in_rss). Residual audit flags: EV-v7_run_401-GPIN3-004 ('₹1,000' SBI card promo) and GPIN4-005 ('₹20' Tatkal fee, borderline consumer micro-fee) inflate money counts, IOS2-006 is bare noise, and EV-v7_run_403-GPIN1-004 ('reliable and convenient platform') is a positive-review leak; crucially, consumer refund-chasing risks repeating v1–v3 zero-WTP complaint-forwarding apps unless pivoted to corporate travel desks / GST-registered SMB bookers.
3. **Target Customer (ICP):** Indian travelers & corporate travel bookers
4. **Verified Evidence & Source URLs:**
  - `google_play_in` (`loses_money`): "and needed to cancel as the date was incorrect within a minute. Was shocked to see there is no refund. Called the property and they were ready to issue a refund" ([EV-v7_run_401-GPIN2-004](https://play.google.com/store/apps/details?id=com.goibibo&hl=en_IN&gl=IN))
  - `google_play_in` (`pays_tool`): "Very disappointing experience with this flight booking app. They advertise attractive offers like a ₹1,000 instant discount on SBI Credit Card payments to attra" ([EV-v7_run_401-GPIN3-004](https://play.google.com/store/apps/details?id=com.cleartrip.android&hl=en_IN&gl=IN))
  - `google_play_in` (`pays_tool`): "This app is even worse and more useless. It only charges ₹20 as a booking fee, but what is the benefit if passengers cannot book tickets? The app shows the Tatk" ([EV-v7_run_401-GPIN4-005](https://play.google.com/store/apps/details?id=com.ixigo.train.ixitrain&hl=en_IN&gl=IN))
  - `app_store_in_rss` (`loses_money`): "Refund issue: No refund provided even if property gave NOC" ([EV-v7_run_401-IOS2-004](https://itunes.apple.com/in/review?id=631927169&type=Purple%20Software))
5. **Existing Solutions & Workarounds:** Manual billing reviews, spreadsheets, native vendor dashboards, support tickets.
6. **Competitor Comparison:**
| Incumbent / Workaround | Pricing (public/estimate — verify live) | Core Gap |
|---|---|---|
| National Consumer Helpline (INGRAM) / AirSewa | Free (government portals) | Consumer-facing filing only; zero automated PNR aging, wallet-credit tracking, or GST credit-note matching across multiple bookings. |
| Corporate TMCs (MakeMyTrip myBiz / Itilite / TripGain) | Per-booking fee or SaaS (~₹100–₹350/txn estimate) | Locked to bookings made inside that TMC; does not audit stray personal/card bookings across Goibibo, Cleartrip, and EaseMyTrip. |
| Finance spreadsheet + email follow-up threads | Free + 5–10 hrs/mo admin time | Cancelled-flight refunds and wallet credit shells silently expire unrecovered across quarters. |
7. **Unsolved Customer Gap:** Incumbent platforms do not proactively flag unused tiers, duplicate legacy apps, or statutory refund deadlines before money leaves the account.
8. **Proposed Product & Core Functionality:** 2-week, 1-feature Corporate/SMB Travel Refund & Credit-Shell Reconciliation Tracker (FastAPI + Next.js, NOT a consumer complaint app): finance teams upload monthly OTA/airline GST invoices and cancellation emails (MMT/Goibibo/Cleartrip/EaseMyTrip); the tool tracks PNR refund SLAs (7-day DGCA/airline breach alerts), flags wallet-locked credit shells and non-refunded convenience fees, and generates ready-to-file RBI/card-chargeback & GST credit-note reconciliation packs.
9. **Why Customers Would Switch:** Read-only 5-minute setup, zero workflow lock-in, immediate dollar/rupee savings >10x subscription fee.
10. **Monetization Strategy:** Lane B India SMB (corporate/agency pivot): ₹999/mo flat (up to 100 PNRs/mo) or ₹2,499/mo (unlimited PNRs + multi-entity GST credit-note matching), starting with a ₹499 one-time historical-quarter audit pilot. Collect via Razorpay Payment Links (pilot) and UPI AutoPay / Razorpay Subscriptions (monthly recurring). Avoid consumer per-dispute contingency billing until legal/regulatory review clears fee-splitting compliance.
11. **Pricing Hypothesis:** Refundable rescue/audit pilot first, converting to flat monthly monitoring (no % of savings friction).
12. **Bottom-Up TAM / SAM / SOM:** Estimate (unvalidated until 3rd source + paid_preorder): Bottom-up TAM: ~300k Indian GST-registered SMBs/agencies/startups with recurring employee travel (estimate; excludes B2C leisure travelers due to low WTP). SAM: ~35k self-booking SMBs (10–150 staff) booking >=20 flights/hotels per month across consumer OTAs without an enterprise TMC. SOM (Year 1, 0.6% of SAM): 210 paying accounts at ₹1,299/mo blended ARPU = ₹32.7L ARR (~$39k ARR; estimate).
13. **Customer Acquisition Strategy:** Direct founder outreach to public 1–2★ reviewers & SMB ops communities + free read-only diagnostic calculator.
14. **Retention Strategy:** Pre-renewal 72h webhook/Slack/WhatsApp alerts + monthly reconciliation PDF for finance/tax records.
15. **Technical Feasibility:** 2-week 1-feature build (Python/FastAPI + Next.js, read-only OAuth/CSV, 1–2 engineers, <$50/mo infra).
16. **Major Risks:** Fix-once churn, API/export scope limits, incumbent bundling.
17. **Weighted Opportunity Score:** `58.8/100`
18. **Evidence Confidence:** `MEDIUM`
19. **Strongest Argument Against:** Individual travelers refuse to pay upfront to chase money an OTA already owes them, while AirHelp-style contingency models demand heavy legal/escalation labor and still yield zero conversion if the airline/OTA stalls. Meanwhile, corporate travel desks already rely on TMCs (myBiz, TripGain, Itilite) with bundled GST/refund handling, leaving a narrow middle segment of self-booking SMBs. Without a verified 3rd commercial source confirming SMB travel-desk pain, this stays trapped in B2C outrage.
20. **Cheapest Validation Experiment (`V7-TEST-404-03`):** `paid_preorder` (`north_star=True`) — Pass bar: `see kit`, cost cap `₹2,500`, `1.5` human hours.

## WHY THIS IDEA MIGHT FAIL
Individual travelers refuse to pay upfront to chase money an OTA already owes them, while AirHelp-style contingency models demand heavy legal/escalation labor and still yield zero conversion if the airline/OTA stalls. Meanwhile, corporate travel desks already rely on TMCs (myBiz, TripGain, Itilite) with bundled GST/refund handling, leaving a narrow middle segment of self-booking SMBs. Without a verified 3rd commercial source confirming SMB travel-desk pain, this stays trapped in B2C outrage.

## Zero-Code Day 1–14 Execution Kit
- **Landing Headline:** `Stop losing cancelled-flight refunds and expired OTA credit shells across your team's travel bookings.`
- **Copy-Paste Outreach Script:**
  > Hi [Name], we're talking with Indian SMB finance teams who book flights/hotels on MMT, Cleartrip, or Goibibo and lose track of cancelled-flight refunds, wallet-locked credits, and missing GST credit notes. We built a 5-minute invoice/email uploader that tracks overdue OTA refunds (>7 days) and outputs a chargeback + GST reconciliation pack. Open to a ₹499 refundable pilot on last quarter's travel bookings?
- **Day 1–3:** Publish 1-page landing + Stripe/Razorpay refundable deposit link (`V7-TEST-404-03`).
- **Day 4–10:** Send 20–50 targeted messages to verified ICP buyers; log every objection in `human/validation_results.yaml`.
- **Day 11–14:** **Kill Gate:** If conversions < pre-registered threshold, transition `V7-CAND-401-05` to `KILLED` (`BUILD_GATE` stays locked).
