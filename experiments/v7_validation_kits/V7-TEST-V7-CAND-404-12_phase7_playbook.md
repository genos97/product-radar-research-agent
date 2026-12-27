# Phase 7 Validation Playbook: V7-TEST-V7-CAND-404-12 — India Smb Gst Tally Billing (`V7-CAND-404-12`)

> [!IMPORTANT]
> **WHY PREVIOUS VERSIONS (v1–v6) FAILED OR LEAKED & WHAT V7 ENFORCES IN CODE:**
> - **v1–v3 failed:** Generic AI wrappers, tiny micro-patches, and consumer complaint-forwarding apps with 0 WTP.
> - **v4 failed:** Diluted `*_general` catch-all buckets, 5-star praise leaks, `"works fine"` / `\$1.8B` macro-news money FPs, 0 Lane B ranked, 0 Red-Team kills.
> - **v5 failed (`0 RANKED`):** Over-relied on free developer bug trackers (`1.8%` money yield; `'Subscription'` plugin-name FPs).
> - **v6 residual leaks (caught by dossier audit):** (1) `"blocked for one month"` & `₹3` micro-fee FPs in `money_verifier.py`, (2) Play Store HTML changelog snippets in `google_play_in`, (3) HN `"Who wants to be hired?"` cited in Red Team, (4) dev-forum spillover into India UPI, (5) narrow 2-source coverage missing US B2B SaaS & WP 1-star paid buyers.
> - **V7 Code-Enforced Fix:** Context-bound `"for one month"`, `₹1–₹19` micro-fee guard, HTML changelog filter, HN hiring exclusion in Red Team, strict dev-tracker exclusion from commercial buyer verticals, 30+ live-verified Global B2B & India B2B/SMB sources (`app_store_us_b2b_rss`, `wp_1star_reviews`, `shopify_app_reviews`, `google_play_in`, `app_store_in_rss`, `remoteok_jobs`), + **Phase 7 20-Point Validation Playbooks**.

## Weighted Scorecard: `66.1/100` (Evidence Confidence: `MEDIUM`)
- **Status:** `PARKED` | **Lane:** `B_india_consumer_smb` | **Elo:** `1500.44` | **Purity:** `1.0`
- **Commercial Spend Bar:** `2` commercial money quotes | `14` signals | `6` groups | `3` sources

## 20-Point Opportunity & Validation Breakdown
1. **Product Concept:** India Smb Gst Tally Billing Audit & Leak Guard
2. **Problem Being Solved:** Indian SMBs and WooCommerce sellers already paying for ledger/accounting tools hit critical billing-workflow gaps: OkCredit lacks Previous Pending Balance + Total Payable on invoices (EV-v7_run_402-GPIN4-001, https://play.google.com/store/apps/details?id=in.okcredit.merchant&hl=en_IN&gl=IN) and frustrates paid users with forced monthly renewals and limited reminders (EV-v7_run_404-V7-CAND-404-12-GP3-004, GP3-007); Zoho Books suffers mass-invoice print-order limits, missing EANs in POs, slow reports, and iPhone template bugs wiping item names (EV-v7_run_404-GPIN3-001, GPIN3-003, IOS3-003, IOS3-004, https://itunes.apple.com/in/review?id=710446064&type=Purple%20Software); Khatabook blocks transaction exports and spams promotional calls (EV-v7_run_404-V7-CAND-404-12-IOS2-002, GPIN4-003); and GST Invoice for WooCommerce throws checkout fatal errors/WSOD (EV-v7_run_404-V7-CAND-404-12-WP1-001/002/003). Unlike v5 dev-only clusters, it already clears distinct_sources=3 (google_play_in, app_store_in_rss, wp_india_support_rss) with purity=1.0 and 2 audited commercial-money rows, missing PARKED→RANKED by just 1 signal (14<15) and 1 money quote (2<3). Residual scraper leak flagged honestly: EV-v7_run_402-GPIN4-006, EV-v7_run_404-V7-CAND-404-12-GP1-007, and GP3-005 are vendor-support reply texts (not buyer reviews), and WP1-001/002/003 reflect a free WordPress plugin.
3. **Target Customer (ICP):** Indian SMBs, kiranas & CAs
4. **Verified Evidence & Source URLs:**
  - `google_play_in` (`pays_tool`): "it's too much annoying, earlier ok credit was good, I don't know after I start using there paid subscription package, their service become getting worse day by " ([EV-v7_run_404-V7-CAND-404-12-GP3-004](https://play.google.com/store/apps/details?id=in.okcredit.merchant&hl=en_IN&gl=IN))
  - `google_play_in` (`pays_tool`): "app for small businesses, but the recent changes have made it disappointing. The forced monthly subscription is frustrating, especially when there’s no yearly p" ([EV-v7_run_404-V7-CAND-404-12-GP3-007](https://play.google.com/store/apps/details?id=in.okcredit.merchant&hl=en_IN&gl=IN))
5. **Existing Solutions & Workarounds:** Manual billing reviews, spreadsheets, native vendor dashboards, support tickets.
6. **Competitor Comparison:**
| Incumbent / Workaround | Pricing (public/estimate — verify live) | Core Gap |
|---|---|---|
| TallyPrime / Zoho Books | ₹0–₹2,500+/mo (Zoho tiers) / ₹22.5k+ license (Tally, estimate) | Full ERP overhead; Zoho mobile template bugs, rigid batch print order, and PO EAN visibility gaps frustrate lean ops teams. |
| OkCredit / Khatabook | Free + ₹75+/mo ad-free/premium tiers (GP3-005) | Built for basic udhaar ledgers; missing running-balance invoices (GPIN4-001), restricted transaction export (IOS2-002), aggressive promo calls (GPIN4-003). |
| Vyapar / myBillBook | ~₹250–₹500/mo billed annually (estimate) | Strong local billing incumbents, yet switching off existing WooCommerce/Zoho/OkCredit workflows is sticky without a lightweight export bridge. |
7. **Unsolved Customer Gap:** Incumbent platforms do not proactively flag unused tiers, duplicate legacy apps, or statutory refund deadlines before money leaves the account.
8. **Proposed Product & Core Functionality:** 2-week, 1-feature Running-Balance Invoice & Tally/CA Export Bridge (Next.js + FastAPI, read-only CSV/XLSX upload or WooCommerce webhook): wholesalers/SMBs upload OkCredit/Khatabook/Zoho/WooCommerce sales exports and instantly get (1) customer-ready GST PDF/WhatsApp statements showing Previous Pending Balance + Current Bill = Total Payable (solving GPIN4-001 without migrating ERPs), (2) error-checked batch invoice print order + HSN/EAN validation, and (3) one-click Tally/GSTR-ready Excel export (bypassing locked exports).
9. **Why Customers Would Switch:** Read-only 5-minute setup, zero workflow lock-in, immediate dollar/rupee savings >10x subscription fee.
10. **Monetization Strategy:** Lane B India SMB (target GST wholesalers & CAs, NOT ₹75/mo micro-kiranas): ₹499/mo flat per GSTIN or ₹1,499/mo CA multi-client pack (up to 15 SMBs), avoiding the subscription-rage ceiling documented in OkCredit's ₹75/mo reply (GP3-005). Billing via Razorpay Payment Links (₹499 refundable 14-day setup pilot) and UPI AutoPay / Razorpay Subscriptions (annual option included to address OkCredit GP3-007 'no yearly plan' complaint).
11. **Pricing Hypothesis:** Refundable rescue/audit pilot first, converting to flat monthly monitoring (no % of savings friction).
12. **Bottom-Up TAM / SAM / SOM:** Estimate (unvalidated; pending 1 signal, 1 money quote, and validation_tests registration): Bottom-up TAM: ~14M GST-registered Indian businesses (broad public-range estimate; verify current GSTN count). SAM: ~300k GST-registered wholesalers, distributors, and WooCommerce sellers (plus ~50k SMB-serving CA firms) already paying for Zoho/Tally/OkCredit/Vyapar and issuing >=200 credit invoices/mo. SOM (Year 1, 0.12% of SAM): 360 paying accounts at ₹649/mo blended ARPU = ₹28.0L ARR (~$33k ARR; estimate).
13. **Customer Acquisition Strategy:** Direct founder outreach to public 1–2★ reviewers & SMB ops communities + free read-only diagnostic calculator.
14. **Retention Strategy:** Pre-renewal 72h webhook/Slack/WhatsApp alerts + monthly reconciliation PDF for finance/tax records.
15. **Technical Feasibility:** 2-week 1-feature build (Python/FastAPI + Next.js, read-only OAuth/CSV, 1–2 engineers, <$50/mo infra).
16. **Major Risks:** Fix-once churn, API/export scope limits, incumbent bundling.
17. **Weighted Opportunity Score:** `66.1/100`
18. **Evidence Confidence:** `MEDIUM`
19. **Strongest Argument Against:** If targeted at micro-kiranas instead of multi-GSTIN wholesalers or CAs, ₹499/mo gets rejected outright when OkCredit users balk at ₹75/mo. Incumbents (Vyapar, myBillBook, Zoho Books) can ship missing 'previous pending balance' toggles or batch-print ordering in a single sprint—wiping out a thin wrapper wedge. Plus 3 of 19 raw rows are leaked vendor-reply texts, slightly inflating true buyer signal count until cleaned.
20. **Cheapest Validation Experiment (`V7-TEST-V7-CAND-404-12`):** `paid_pilot` (`north_star=True`) — Pass bar: `>=2 paying pilots from >=20 approached`, cost cap `₹2,500`, `1.5` human hours.

## WHY THIS IDEA MIGHT FAIL
If targeted at micro-kiranas instead of multi-GSTIN wholesalers or CAs, ₹499/mo gets rejected outright when OkCredit users balk at ₹75/mo. Incumbents (Vyapar, myBillBook, Zoho Books) can ship missing 'previous pending balance' toggles or batch-print ordering in a single sprint—wiping out a thin wrapper wedge. Plus 3 of 19 raw rows are leaked vendor-reply texts, slightly inflating true buyer signal count until cleaned.

## Zero-Code Day 1–14 Execution Kit
- **Landing Headline:** `Turn OkCredit, Zoho, and WooCommerce exports into running-balance GST statements and Tally-ready sheets—zero migration.`
- **Copy-Paste Outreach Script:**
  > Hi [Name], we're helping GST wholesalers and CAs who juggle OkCredit, Zoho Books, or WooCommerce exports without switching billing software. Our tool turns your existing exports into clean running-balance invoices (Old Due + Current Bill = Total Payable) and Tally/GSTR-ready sheets in 2 minutes—no promo spam, annual plan optional. Interested in a ₹499 refundable 14-day pilot on one client's ledger?
- **Day 1–3:** Publish 1-page landing + Stripe/Razorpay refundable deposit link (`V7-TEST-V7-CAND-404-12`).
- **Day 4–10:** Send 20–50 targeted messages to verified ICP buyers; log every objection in `human/validation_results.yaml`.
- **Day 11–14:** **Kill Gate:** If conversions < pre-registered threshold, transition `V7-CAND-404-12` to `KILLED` (`BUILD_GATE` stays locked).
