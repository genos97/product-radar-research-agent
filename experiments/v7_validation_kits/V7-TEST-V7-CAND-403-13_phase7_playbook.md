# Phase 7 Validation Playbook: V7-TEST-V7-CAND-403-13 — India Upi Mandate Bank Leak (`V7-CAND-403-13`)

> [!IMPORTANT]
> **WHY PREVIOUS VERSIONS (v1–v6) FAILED OR LEAKED & WHAT V7 ENFORCES IN CODE:**
> - **v1–v3 failed:** Generic AI wrappers, tiny micro-patches, and consumer complaint-forwarding apps with 0 WTP.
> - **v4 failed:** Diluted `*_general` catch-all buckets, 5-star praise leaks, `"works fine"` / `\$1.8B` macro-news money FPs, 0 Lane B ranked, 0 Red-Team kills.
> - **v5 failed (`0 RANKED`):** Over-relied on free developer bug trackers (`1.8%` money yield; `'Subscription'` plugin-name FPs).
> - **v6 residual leaks (caught by dossier audit):** (1) `"blocked for one month"` & `₹3` micro-fee FPs in `money_verifier.py`, (2) Play Store HTML changelog snippets in `google_play_in`, (3) HN `"Who wants to be hired?"` cited in Red Team, (4) dev-forum spillover into India UPI, (5) narrow 2-source coverage missing US B2B SaaS & WP 1-star paid buyers.
> - **V7 Code-Enforced Fix:** Context-bound `"for one month"`, `₹1–₹19` micro-fee guard, HTML changelog filter, HN hiring exclusion in Red Team, strict dev-tracker exclusion from commercial buyer verticals, 30+ live-verified Global B2B & India B2B/SMB sources (`app_store_us_b2b_rss`, `wp_1star_reviews`, `shopify_app_reviews`, `google_play_in`, `app_store_in_rss`, `remoteok_jobs`), + **Phase 7 20-Point Validation Playbooks**.

## Weighted Scorecard: `59.3/100` (Evidence Confidence: `MEDIUM`)
- **Status:** `PARKED` | **Lane:** `B_india_consumer_smb` | **Elo:** `1524.67` | **Purity:** `1.0`
- **Commercial Spend Bar:** `2` commercial money quotes | `17` signals | `9` groups | `2` sources

## 20-Point Opportunity & Validation Breakdown
1. **Product Concept:** India Upi Mandate Bank Leak Audit & Leak Guard
2. **Problem Being Solved:** Indian merchants and users report silent bank/UPI auto-debits, blocked payout accounts, and unrefunded failed mandates: BharatPe froze merchant payouts (EV-v7_run_402-IOS3-004, https://itunes.apple.com/in/review?id=1329385873&type=Purple%20Software), charged a mandate fee despite rejecting a loan after ₹2.5L/mo processing (EV-v7_run_402-V7-CAND-402-08-GP3-010, https://play.google.com/store/apps/details?id=com.bharatpe.app&hl=en_IN&gl=IN), and debited ₹126 via GPay Autopay after a ₹100 soundbox setup (EV-v7_run_402-V7-CAND-402-08-IOS3-009); Paytm blocked an account 3+ years without statements (EV-v7_run_401-IOS4-001, https://itunes.apple.com/in/review?id=473941634&type=Purple%20Software); and Justdial continued deducting from a bank account with zero leads (EV-v7_run_404-GPIN2-001, https://play.google.com/store/apps/details?id=com.justdial.search&hl=en_IN&gl=IN). V7 correctly blocked v6-style money FPs ('blocked for one month' in EV-v7_run_403-V7-CAND-403-13-GP1-007 and PhonePe ₹3 recharge fee in GPIN4-006), holding confirmed_money=2<3 and distinct_sources=2<3 (PARKED). However, residual noise remains heavy—consumer PhonePe review-reminder nags (IOS1-004), Paytm FASTag KYC/telecom-plan gripes (GP2-003, IOS2-007), CRED UPI handle suffix '-1-1' (GP3-008), Zerodha closure fees (IOS4-006)—plus a V7 red-team spillover leak: EV-RT-v7_run_404-V7-CAND-403-13-HN-003 cites an unrelated India open-source regulation article on Hacker News.
3. **Target Customer (ICP):** Indian consumers & small merchants
4. **Verified Evidence & Source URLs:**
  - `google_play_in` (`pays_tool`): "business loan. I shifted my business transactions here for over 3 months, processing approximately ₹2.5 lakh monthly. But after completing the mandate and submi" ([EV-v7_run_402-V7-CAND-402-08-GP3-010](https://play.google.com/store/apps/details?id=com.bharatpe.app&hl=en_IN&gl=IN))
  - `app_store_in_rss` (`pays_tool`): "with NFC (for my brother's shop) on 29th September 2026. At the time of delivery, the agent charged ₹100 and set up Autopay via Google Pay. On 2nd October, ₹126" ([EV-v7_run_402-V7-CAND-402-08-IOS3-009](https://itunes.apple.com/in/review?id=1329385873&type=Purple%20Software))
5. **Existing Solutions & Workarounds:** Manual billing reviews, spreadsheets, native vendor dashboards, support tickets.
6. **Competitor Comparison:**
| Incumbent / Workaround | Pricing (public/estimate — verify live) | Core Gap |
|---|---|---|
| PhonePe / GPay / Bank app Autopay tab | Free (native) | Shows mandates per-app only; misses cross-bank e-NACH/ECS deductions (e.g., vendor cheques), fee creep, and T+3 PG settlement mismatches. |
| RazorpayX / Tally / Zoho Books bank feeds | ~₹1k–₹4k/mo+ bundled accounting/banking | Requires full ERP/banking switch; does not auto-audit rogue soundbox rentals or generate bank stop-mandate dispute packets. |
| Monthly CA bank reconciliation | Bundled in CA retainer (~₹3k–₹10k/mo) | Retrospective (end of quarter/year); catches silent ₹126–₹5,000/mo mandates months after leakage started. |
7. **Unsolved Customer Gap:** Incumbent platforms do not proactively flag unused tiers, duplicate legacy apps, or statutory refund deadlines before money leaves the account.
8. **Proposed Product & Core Functionality:** 2-week, 1-feature SMB Bank Statement Mandate & Payout-Hold Reconciler (Python/FastAPI + Next.js, read-only PDF/CSV bank statement parser — NO live banking credentials/screen scraping): merchants drop monthly current-account statements + PG settlement CSVs; the tool extracts every active UPI AutoPay/e-NACH mandate (soundbox rentals, Justdial ECS, SaaS debits), flags unexpected debit jumps or uncredited PG settlements >T+3 days, and exports an RBI Ombudsman / bank stop-mandate evidence checklist.
9. **Why Customers Would Switch:** Read-only 5-minute setup, zero workflow lock-in, immediate dollar/rupee savings >10x subscription fee.
10. **Monetization Strategy:** Lane B India SMB: ₹299/mo flat (1 current account + PG settlement CSV) or ₹699/mo (up to 5 merchant accounts/branches, CA-shareable PDF). Pilot offer: ₹199 refundable one-time scan of 90 days of bank/settlement CSVs. Billing via Razorpay Payment Links (pilot) and UPI AutoPay / Razorpay Subscriptions (monthly recurring; intentionally ironic proof of clean one-click cancellation UX).
11. **Pricing Hypothesis:** Refundable rescue/audit pilot first, converting to flat monthly monitoring (no % of savings friction).
12. **Bottom-Up TAM / SAM / SOM:** Estimate (unvalidated; pending 3rd source + validation_tests registration): Bottom-up TAM: ~12M UPI/QR-accepting Indian SMBs using soundboxes, PGs, and digital vendor subscriptions (broad estimate). SAM: ~250k GST-registered SMBs with >=₹5L/mo turnover, multiple PGs/soundboxes, and >=3 active e-NACH/UPI AutoPay mandates. SOM (Year 1, 0.15% of SAM): 375 paying accounts at ₹449/mo blended ARPU = ₹20.2L ARR (~$24k ARR; estimate).
13. **Customer Acquisition Strategy:** Direct founder outreach to public 1–2★ reviewers & SMB ops communities + free read-only diagnostic calculator.
14. **Retention Strategy:** Pre-renewal 72h webhook/Slack/WhatsApp alerts + monthly reconciliation PDF for finance/tax records.
15. **Technical Feasibility:** 2-week 1-feature build (Python/FastAPI + Next.js, read-only OAuth/CSV, 1–2 engineers, <$50/mo infra).
16. **Major Risks:** Fix-once churn, API/export scope limits, incumbent bundling.
17. **Weighted Opportunity Score:** `59.3/100`
18. **Evidence Confidence:** `MEDIUM`
19. **Strongest Argument Against:** Most active UPI AutoPay mandates are already visible and revocable for free inside PhonePe/GPay/bank apps, leaving only obscure e-NACH/soundbox rentals and PG settlement holds as paid pain—which bank-account holders often discover infrequently (fix-once churn). Uploading bank statement PDFs raises immediate privacy and Account Aggregator compliance barriers for a tiny indie team. Without a 3rd B2B/merchant source isolating recurring merchant mandate reconciliation from consumer Paytm/PhonePe account-ban rants, WTP remains unproven.
20. **Cheapest Validation Experiment (`V7-TEST-V7-CAND-403-13`):** `paid_pilot` (`north_star=True`) — Pass bar: `>=2 paying pilots from >=20 approached`, cost cap `₹2,500`, `1.5` human hours.

## WHY THIS IDEA MIGHT FAIL
Most active UPI AutoPay mandates are already visible and revocable for free inside PhonePe/GPay/bank apps, leaving only obscure e-NACH/soundbox rentals and PG settlement holds as paid pain—which bank-account holders often discover infrequently (fix-once churn). Uploading bank statement PDFs raises immediate privacy and Account Aggregator compliance barriers for a tiny indie team. Without a 3rd B2B/merchant source isolating recurring merchant mandate reconciliation from consumer Paytm/PhonePe account-ban rants, WTP remains unproven.

## Zero-Code Day 1–14 Execution Kit
- **Landing Headline:** `Spot every hidden UPI AutoPay, e-NACH mandate, and stuck payout in your business bank statement in 5 minutes.`
- **Copy-Paste Outreach Script:**
  > Hi [Name], many merchants using BharatPe/Paytm soundboxes, PGs, or Justdial discover silent UPI AutoPay/ECS debits and delayed payouts weeks too late. We built a 5-minute offline PDF/CSV statement scanner (no bank login needed) that lists every recurring mandate, flags fee jumps and stuck PG settlements, and outputs a ready-to-send stop-mandate packet. Open to trying a ₹199 refundable 90-day scan?
- **Day 1–3:** Publish 1-page landing + Stripe/Razorpay refundable deposit link (`V7-TEST-V7-CAND-403-13`).
- **Day 4–10:** Send 20–50 targeted messages to verified ICP buyers; log every objection in `human/validation_results.yaml`.
- **Day 11–14:** **Kill Gate:** If conversions < pre-registered threshold, transition `V7-CAND-403-13` to `KILLED` (`BUILD_GATE` stays locked).
