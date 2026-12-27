# V6 Post-RANKED MVP Spec: V7-CAND-402-08 — India D2C Cod Rto Shipping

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
- **Lane:** `B_india_consumer_smb` | **Elo:** `1522.83` | **Purity:** `1.0`
- **Target Buyer:** Indian D2C brands & marketplace merchants
- `google_play_in` (`pays_tool`): "Very bad experience! I paid ₹271 for a BharatPe soundbox, but my account was suspended within 30 minutes. Documents are repeatedly rejected despite multiple uploads. I run a small " ([EV-v7_run_402-GPIN3-004](https://play.google.com/store/apps/details?id=com.bharatpe.app&hl=en_IN&gl=IN))
- `google_play_in` (`loses_money`): "Don't give refund for cancel order after 10 days , even customer care are there to be sorry but no refund till now. False weight dispute raised by courier partner but no action tak" ([EV-v7_run_402-V7-CAND-402-08-GP1-007](https://play.google.com/store/apps/details?id=com.shiprocket.shiprocket&hl=en_IN&gl=IN))
- `app_store_in_rss` (`pays_tool`): "with NFC (for my brother's shop) on 29th September 2026. At the time of delivery, the agent charged ₹100 and set up Autopay via Google Pay. On 2nd October, ₹126 was debited through" ([EV-v7_run_402-V7-CAND-402-08-IOS3-009](https://itunes.apple.com/in/review?id=1329385873&type=Purple%20Software))

## 2. 2-Week, 1-Feature MVP Scope
- **Core Wedge:** Automated read-only audit + discrepancy/cost-leak alert for `India D2C Cod Rto Shipping` (no bloated dashboard; single actionable report + webhook/CSV export).
- **Tech Stack:** Next.js / FastAPI lightweight worker + UPI AutoPay / Razorpay (₹199–₹999/mo).

## 3. Pre-Launch Validation Landing Copy
- **Headline:** Stop losing money on `India D2C Cod Rto Shipping` — 5-minute automated check.
- **Offer:** 14-day paid concierge pilot (100% refundable if it doesn't save more than its fee).
