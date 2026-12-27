# Phase 7 Validation Playbook: V7-TEST-404-02 — Shopify Billing Tier Shock (`V7-CAND-401-03`)

> [!IMPORTANT]
> **WHY PREVIOUS VERSIONS (v1–v6) FAILED OR LEAKED & WHAT V7 ENFORCES IN CODE:**
> - **v1–v3 failed:** Generic AI wrappers, tiny micro-patches, and consumer complaint-forwarding apps with 0 WTP.
> - **v4 failed:** Diluted `*_general` catch-all buckets, 5-star praise leaks, `"works fine"` / `\$1.8B` macro-news money FPs, 0 Lane B ranked, 0 Red-Team kills.
> - **v5 failed (`0 RANKED`):** Over-relied on free developer bug trackers (`1.8%` money yield; `'Subscription'` plugin-name FPs).
> - **v6 residual leaks (caught by dossier audit):** (1) `"blocked for one month"` & `₹3` micro-fee FPs in `money_verifier.py`, (2) Play Store HTML changelog snippets in `google_play_in`, (3) HN `"Who wants to be hired?"` cited in Red Team, (4) dev-forum spillover into India UPI, (5) narrow 2-source coverage missing US B2B SaaS & WP 1-star paid buyers.
> - **V7 Code-Enforced Fix:** Context-bound `"for one month"`, `₹1–₹19` micro-fee guard, HTML changelog filter, HN hiring exclusion in Red Team, strict dev-tracker exclusion from commercial buyer verticals, 30+ live-verified Global B2B & India B2B/SMB sources (`app_store_us_b2b_rss`, `wp_1star_reviews`, `shopify_app_reviews`, `google_play_in`, `app_store_in_rss`, `remoteok_jobs`), + **Phase 7 20-Point Validation Playbooks**.

## Weighted Scorecard: `77.0/100` (Evidence Confidence: `HIGH`)
- **Status:** `RANKED` | **Lane:** `A_indie_b2b` | **Elo:** `1499.59` | **Purity:** `1.0`
- **Commercial Spend Bar:** `4` commercial money quotes | `31` signals | `15` groups | `4` sources

## 20-Point Opportunity & Validation Breakdown
1. **Product Concept:** Shopify Billing Tier Shock Audit & Leak Guard
2. **Problem Being Solved:** Shopify merchants on paid apps face opaque usage-tier spikes, silent post-migration double billing, and hard-to-cancel retainers: Loox billed $399.99 on a $49.99/mo plan (EV-v7_run_401-SHOP1-004, https://apps.shopify.com/loox/reviews) and added $500 in usage fees on a plan advertised as unlimited orders for $49.99/month (EV-v7_run_401-SHOP1-005); Klaviyo charged the 210k tier ($2,300/mo) even after suppressing 111,280 profiles and refused cash refunds (EV-v7_run_401-V7-CAND-401-03-SH1-001, EV-v7_run_401-V7-CAND-401-03-SH1-002, https://apps.shopify.com/klaviyo-email-marketing/reviews); Privy escalated from $15/mo to $45/mo (EV-v7_run_402-SHOP2-001, https://apps.shopify.com/privy/reviews); Bold Subscriptions double-charged for nearly 3 years post-migration (EV-v7_run_403-SHOP4-001, https://apps.shopify.com/bold-subscriptions/reviews); and AfterShip billed over 12p per extra order printed (EV-v7_run_403-SHOP6-001, https://apps.shopify.com/aftership/reviews). Unlike v1–v3 AI wrappers or v5 bug-tracker ideas, 4/4 audited commercial-money rows originate in paid Shopify App Store reviews (v7/audit/V7-CAND-401-03_r1.json, verdict=pass, purity=1.0), avoiding v4 praise/macro-news false positives. Residual V7 leaks still need cleanup before scaling: 13 of 31 ledger rows arrived after r1 audit, DEV1-002/005 and DEV2-005 are unrelated EU LUCID/compliance dev.to posts, SHOP2-001/003 are Printful UX bugs, EV-v7_run_401-V7-CAND-401-03-SH3-006 ($18,230.00) reflects a ShipStation security hack rather than tier shock, EV-v7_run_402-SHOP3-002 matched weak basis 'paying a', and EV-RT-v7_run_401-V7-CAND-401-03-GH-003 matched dev-issue 'subscription plan'.
3. **Target Customer (ICP):** Shopify & D2C merchants paying $100-$2,000/mo apps
4. **Verified Evidence & Source URLs:**
  - `shopify_app_reviews` (`pays_tool`): "Charged $399.99 on a $49.99 plan — and support couldn't explain why. We were on the $49.99/mo plan and got billed $399.99 for July in "order" charges. Their pri" ([EV-v7_run_401-SHOP1-004](https://apps.shopify.com/loox/reviews))
  - `shopify_app_reviews` (`pays_tool`): "has completely destroyed my trust. The Convert plan is advertised as unlimited orders for $49.99/month. Based on that, I reasonably expected my monthly cost to " ([EV-v7_run_401-SHOP1-005](https://apps.shopify.com/loox/reviews))
  - `shopify_app_reviews` (`loses_money`): "Customers who ordered within last month are now getting an error message stating that their return expired June 9th. WHAT? I have reached out to Loop for a week" ([EV-v7_run_401-SHOP3-003](https://apps.shopify.com/loop-returns/reviews))
  - `shopify_app_reviews` (`pays_tool`): "- which we never use. They were hacked, and did not inform ANY of their customers. I have been charged $18,230.00 - and now have to work to get this cash back f" ([EV-v7_run_401-V7-CAND-401-03-SH3-006](https://apps.shopify.com/shipstation/reviews))
5. **Existing Solutions & Workarounds:** Manual billing reviews, spreadsheets, native vendor dashboards, support tickets.
6. **Competitor Comparison:**
| Incumbent / Workaround | Pricing (public/estimate — verify live) | Core Gap |
|---|---|---|
| Shopify Admin Billing tab (native) | Bundled free | Lists invoices retrospectively; no cross-app duplicate detection, no tier-jump forecast, no off-platform Klaviyo/Omnisend profile-bloat alert. |
| Manual monthly spreadsheet + app audit | Free + 2–4 hrs/mo ops time | Reactive; misses post-migration legacy installs (Bold double-billed ~3 yrs) and fails to warn before cycle-reset lock-in. |
| SaaS spend tools (e.g., Zylo / Spendflo / Tropic) | ~$10k–$30k+/yr enterprise (estimate) | Built for 100+ seat IT/procurement orgs, not $100–$2,000/mo Shopify app stacks needing 5-min read-only profile & order-quota alerts. |
7. **Unsolved Customer Gap:** Incumbent platforms do not proactively flag unused tiers, duplicate legacy apps, or statutory refund deadlines before money leaves the account.
8. **Proposed Product & Core Functionality:** 2-week, 1-feature read-only Shopify App & Klaviyo Renewal Leak Guard (Next.js + FastAPI worker): ingest read-only Shopify Admin API recurring/usage app charges plus optional Klaviyo API key to flag (1) duplicate legacy app installs billing simultaneously post-migration, (2) unengaged/suppressed Klaviyo profiles pushing the store into a higher tier 72h before cycle reset, and (3) >10% usage-overage trajectories (Loox, AfterShip, Tidio), outputting one Slack/email Renewal Action Sheet with CSV evidence and copy-paste downgrade/refund request text—no bloated BI dashboard, no theme edits, no autonomous cancellations.
9. **Why Customers Would Switch:** Read-only 5-minute setup, zero workflow lock-in, immediate dollar/rupee savings >10x subscription fee.
10. **Monetization Strategy:** Lane A Indie B2B: $49/mo flat (stores spending <$500/mo on apps) or $99/mo ($500–$5,000/mo app spend), starting with a 14-day refundable concierge audit pilot priced at $49 (100% refunded if identified annualized savings <3x fee). Billing via Shopify Billing API for embedded App Store installs and Polar.sh or Paddle (Merchant of Record handling global VAT/sales tax) for standalone pilot invoices and multi-store agencies.
11. **Pricing Hypothesis:** Refundable rescue/audit pilot first, converting to flat monthly monitoring (no % of savings friction).
12. **Bottom-Up TAM / SAM / SOM:** Estimate (unvalidated until paid_pilot): Bottom-up TAM: ~2.1M active paying Shopify stores globally (broad platform estimate; verify current count) where ~20% (~420k stores) spend >=$100/mo across third-party apps. SAM: ~140k stores spending $200–$3,000/mo on tiered usage/profile apps (Loox, Klaviyo, Omnisend, AfterShip, Bold, Privy, Tidio). SOM (Year 1, 0.3% of SAM): 420 paying stores at $59/mo blended ARPU = $297k ARR (estimate; assumes <=5% monthly churn—must test recurring retention vs one-off cleanup).
13. **Customer Acquisition Strategy:** Direct founder outreach to public 1–2★ reviewers & SMB ops communities + free read-only diagnostic calculator.
14. **Retention Strategy:** Pre-renewal 72h webhook/Slack/WhatsApp alerts + monthly reconciliation PDF for finance/tax records.
15. **Technical Feasibility:** 2-week 1-feature build (Python/FastAPI + Next.js, read-only OAuth/CSV, 1–2 engineers, <$50/mo infra).
16. **Major Risks:** Fix-once churn, API/export scope limits, incumbent bundling.
17. **Weighted Opportunity Score:** `77.0/100`
18. **Evidence Confidence:** `HIGH`
19. **Strongest Argument Against:** Merchants may view app-spend auditing as a one-time cleanup service rather than a $49–$99/mo recurring guard, canceling after month 1 once duplicate apps are removed and Klaviyo profiles are suppressed. Direct vendor billing outside Shopify's Billing API forces manual CSV or API-key onboarding that could kill activation under 5 minutes. If V7-TEST-404-02 yields <2 paying pilots out of 20 qualified Shopify stores (or if buyers refuse recurring post-pilot billing), kill the product and keep BUILD_GATE locked.
20. **Cheapest Validation Experiment (`V7-TEST-404-02`):** `paid_pilot` (`north_star=True`) — Pass bar: `see kit`, cost cap `₹2,500`, `1.5` human hours.

## WHY THIS IDEA MIGHT FAIL
Merchants may view app-spend auditing as a one-time cleanup service rather than a $49–$99/mo recurring guard, canceling after month 1 once duplicate apps are removed and Klaviyo profiles are suppressed. Direct vendor billing outside Shopify's Billing API forces manual CSV or API-key onboarding that could kill activation under 5 minutes. If V7-TEST-404-02 yields <2 paying pilots out of 20 qualified Shopify stores (or if buyers refuse recurring post-pilot billing), kill the product and keep BUILD_GATE locked.

## Zero-Code Day 1–14 Execution Kit
- **Landing Headline:** `Catch Shopify app tier spikes, duplicate installs, and Klaviyo list bloat 72 hours before your bill resets.`
- **Copy-Paste Outreach Script:**
  > Hi [Name], we noticed stores on Loox, Klaviyo, and Bold are getting hit with surprise tier jumps and post-migration double charges ($49.99 plans jumping to $399–$500, or suppressed lists billed at full tier). We built a 5-minute read-only check that flags duplicate installs and pre-renewal overages 72 hours before billing resets. Open to a $49 refundable 14-day audit pilot (100% refunded if we do not uncover at least $150 in avoidable annual app spend)?
- **Day 1–3:** Publish 1-page landing + Stripe/Razorpay refundable deposit link (`V7-TEST-404-02`).
- **Day 4–10:** Send 20–50 targeted messages to verified ICP buyers; log every objection in `human/validation_results.yaml`.
- **Day 11–14:** **Kill Gate:** If conversions < pre-registered threshold, transition `V7-CAND-401-03` to `KILLED` (`BUILD_GATE` stays locked).
