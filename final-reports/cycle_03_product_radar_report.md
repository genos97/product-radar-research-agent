# Cycle 3 Product Radar Report (Public Product & Distribution-First Pipeline)

> **Strict Integrity & Evidence Notice:**
> - **Zero application code** has been written.
> - **12 candidate clusters** evaluated across Atlassian (Jira/Confluence) and WordPress/WooCommerce ecosystems.
> - **9 of 12 candidate clusters were KILLED** (8 in Phase 2 against the 5 Hard Gates; 1 in Phase 3 by the independent Fatal Flaw Critic — logged in [cycle_03_rejected.md](file:///c:/Users/vk7mm/Grind/startup-research/opportunities/rejected/cycle_03_rejected.md)).
> - **3 surviving opportunities** (`C3-CAND-01`, `C3-CAND-03`, `C3-CAND-07`) are presented below, all rated **`INVESTIGATE FURTHER (Pre-Code Validation Required)`** pending 7-day falsification tests.
> - All 21 cited canonical URLs passed live `HTTP 200` verification on `2026-12-26` (zero `vertexaisearch` redirects).

---

## Executive Summary Table

| Rank | ID | Concept | Weighted Score (/100) | Evidence Confidence | Est. Year-1 SOM ARR | Day-1 MoR Stack | Verdict |
|---:|---|---|---:|---|---|---|---|
| 1 | **C3-CAND-01** | **Jira QA-Seat-Only Test Management** + Playwright/JUnit Sync | **84.3** | `Medium-High` | `$360k–$720k` `[Bottom-Up Estimate]` | **Paddle** or **Polar.sh** (`$49–$129/mo`) | **INVESTIGATE FURTHER** (Pre-Code Validation) |
| 2 | **C3-CAND-03** | **Jira Active-Tracker-Only Timesheets** & Clean CapEx/OpEx Export | **74.3** | `Medium-High` | `$333k–$660k` `[Bottom-Up Estimate]` | **Paddle** (`$49–$129/mo`) | **INVESTIGATE FURTHER** (Pre-Code Validation) |
| 3 | **C3-CAND-07** | **WooCommerce Stripe Checkout-Lock**, Webhook Replay & Dispute Layer | **71.2** | `Medium` | `$351k–$702k` `[Bottom-Up Estimate]` | **Paddle** / **Dodo Payments** (`$29–$79/mo`) | **INVESTIGATE FURTHER** (Pre-Code Validation) |
| — | **C3-CAND-08** | Offloaded WooCommerce Ad/Feed/Tax Sync SaaS | **49.1** | `High` | — | — | **REJECT (P0)** |

---

## Opportunity 1: Jira QA-Seat-Only Test Management + Playwright/JUnit Sync (`C3-CAND-01`)

1. **Problem Being Solved:** Atlassian Marketplace test management leaders **Xray** (`24,000+` installs, `~$7,280/yr` at 100 Jira users) and **Zephyr Scale** (`14,000+` installs, `~$6.35–$9.52/user/mo`) enforce **whole-instance Jira seat billing**—forcing a 100-person org with 5–8 QA engineers to pay for all 100 seats `[Verified Fact]`. Teams fallback to brittle Excel sheets or raw CI logs.
2. **Evidence & Source URLs (All HTTP 200 Verified):**
   - Incumbent Marketplace Listings: Xray (`https://marketplace.atlassian.com/apps/1211769/com.xpandit.plugins.xray`) & Zephyr (`https://marketplace.atlassian.com/apps/1213259/com.kanoah.test-manager`) `[Verified Fact]`
   - Layer 1 Benchmarks: QA Sphere (`https://qasphere.com/` — Free `<=3` users, `$12/user/mo`, unlimited free read-only seats), Qase (`https://qase.io/` — Free `<=4` users, `$35/user/mo` annual), Testmo (`https://www.testmo.com/` — `$99+/mo`) `[Verified Fact]`
   - Atlassian Connect EOL (`Jan 31, 2027`): `https://developer.atlassian.com/platform/forge/` `[Verified Fact]`
   - Rising HN velocity (`1.31x` YoY) and active Google Autocomplete (`"xray jira alternative"`, `"xray jira pricing"`, `"zephyr jira alternative"`) `[Verified Fact]`.
3. **The 10x Wedge:** Flat-tier QA-seat-only SaaS (`$49/mo` for 5 QA seats, `$129/mo` for 15 QA seats + unlimited free Jira-user read-only links) with 1-click Playwright/JUnit CI ingestion and 1-click Xray/Zephyr XML/Excel import—cutting a 100-user org's bill by `~86%` (`$7,280/yr` -> `$588–$1,548/yr`) `[Unvalidated Hypothesis]`.
4. **15-Second Silent Demo & Distribution (`Att = 8/10`, `Dist = 9/10`, `Conv = 8/10`):**
   - **Demo:** Split screen showing `$600+/mo` Jira Xray bill + CI `500` error -> drop `playwright-report.json` -> interactive bar chart + Jira issue `PROJ-412` auto-updated + `"5 QA Seats = $49/mo"` badge.
   - **Pull Channels:** Atlassian/npm/GitHub Marketplace ASO, free **Jira QA Tier-Tax Calculator**, and programmatic `/alternatives/xray-jira-pricing` pages.
5. **Commercial Sizing & Day-1 MoR:**
   - **TAM:** `$72.2M+/yr` (`38,000+` Xray/Zephyr installs × `$1,900/yr` blended) `[Bottom-Up Estimate]`.
   - **SAM:** `$69.2M/yr` (taxed `>10`-seat orgs + Excel escapers) `[Bottom-Up Estimate]`.
   - **Year-1 SOM:** `$360k–$720k ARR` `[Bottom-Up Estimate]`.
   - **MoR:** **Paddle** (`https://paddle.com/pricing`, `5% + $0.50`) or **Polar.sh** (`https://polar.sh/`). Gross margin `~92.7%`.
6. **100-Point Scorecard:** `Dem 9 | Att 8 | Dist 9 | Wedge 7 | Sev 9 | Freq 9 | Conv 8 | Tech 8 | Price 9 | Time 8` = **`84.3 / 100`** (`Medium-High`).
7. **Fatal Flaw Critic P1 Warnings & 7-Day Test:**
   - *P1:* `QA Sphere` (`$12/user/mo`, free `<=3` users, unlimited free read-only seats) already occupies the QA-seat-only wedge, and Xray/Zephyr already shipped Forge/Forge Remote paths (neutralizing Connect EOL panic).
   - *7-Day Test:* Launch static 1-click Xray/Zephyr XML-to-Playwright-dashboard converter + `$49/mo` Founding Plan checkout (`Pass: >= 5 paid signups or >= 15 uploads from >50-seat Jira orgs`).

---

## Opportunity 2: Jira Active-Tracker-Only Timesheets & Clean CapEx/OpEx Export (`C3-CAND-03`)

1. **Problem Being Solved:** **Tempo Timesheets** (`25,300+` installs) enforces whole-instance Jira billing (`~$5.99/user/mo`), hiked list prices **`15–25%` on Sep 15, 2025**, logs worklogs as `Tempo Service` (breaking `worklogAuthor = currentUser()` JQL), and suffers raw-data/JQL export timeouts `[Verified Fact]`.
2. **Evidence & Source URLs (All HTTP 200 Verified):**
   - Tempo Pricing & Listing: `https://www.tempo.io/pricing`, `https://marketplace.atlassian.com/apps/6572/is.origo.jira.tempo-plugin` `[Verified Fact]`
   - Layer 1 Benchmarks: Clockify (`https://clockify.me/` — Free `<=5` users + free Jira plugin, `$3.99–$5.49/seat`), Everhour (`https://everhour.com/` — `$8.50/seat` native Jira worklog sync) `[Verified Fact]`
   - Google Autocomplete confirms `"tempo timesheets alternative"` and `"tempo timesheets pricing"` `[Verified Fact]`.
3. **The 10x Wedge:** Active-tracker-only (`$49/mo` for 15 active trackers, `$129/mo` for 50) SaaS focused on **async paginated JQL-to-Clean-CapEx/OpEx-CSV exports** + native `currentUser()` worklogs `[Unvalidated Hypothesis]`.
4. **Commercial Sizing & Day-1 MoR:** **TAM** `$66.3M+/yr`, **SAM** `$71.9M/yr`, **Year-1 SOM** `$333k–$660k ARR` `[Bottom-Up Estimate]`. **Paddle** MoR, `~93.4%` gross margin.
5. **100-Point Scorecard:** `Dem 8 | Att 6 | Dist 7 | Wedge 6 | Sev 8 | Freq 9 | Conv 7 | Tech 9 | Price 9 | Time 8` = **`74.3 / 100`** (`Medium-High`).
6. **Fatal Flaw Critic P1 Warnings & 7-Day Test:**
   - *P1:* `Clockify` (`$0–$5.49/seat`) and `Everhour` (`$8.50/seat`) already solve active-user Jira time tracking; `K ≈ 0` internal payroll virality; Jira 3LO per-user OAuth friction.
   - *7-Day Test:* Ship read-only async Jira JQL-to-CapEx/OpEx CSV exporter + `$49/mo` Founding Plan (`Pass: >= 5 paid signups in 7 days`).

---

## Opportunity 3: WooCommerce Stripe Checkout-Lock, Webhook Replay & Dispute Layer (`C3-CAND-07`)

1. **Problem Being Solved:** `WooCommerce Stripe Gateway` `10.8.x–11.x` auto-enabled Adaptive Pricing, switching to `Checkout Sessions` that dropped `order_id` metadata—leaving paid Stripe orders stuck in `Pending payment` until auto-cancelled `[Verified Fact]`. Meanwhile, `Chargeflow` takes a `25%` cut of won chargebacks `[Verified Fact]`.
2. **Evidence & Source URLs (All HTTP 200 Verified):**
   - Bug & Plugin: `https://github.com/woocommerce/woocommerce-gateway-stripe/issues/5691`, `https://woocommerce.com/products/stripe/` `[Verified Fact]`
   - Dispute Competitors: Chargeflow (`https://www.chargeflow.io/` — `25%` fee), DisputeGuard (`https://disputeguard.com/` — Free `<=3` disputes/mo, `$149/mo` Growth) `[Verified Fact]`
   - HN velocity for `"woocommerce stripe"` is rising (`1.89x` YoY) `[Verified Fact]`.
3. **The 10x Wedge:** `$29–$79/mo` external watchdog (zero WP plugin) polling Stripe `Checkout Sessions` & `PaymentIntents` vs. WooCommerce REST orders every 5 minutes to auto-reconcile orphaned paid orders + build Visa CE 3.0 dispute PDFs with `0%` recovery cut `[Unvalidated Hypothesis]`.
4. **Commercial Sizing & Day-1 MoR:** **TAM** `$365.4M/yr`, **SAM** `$142.8M/yr`, **Year-1 SOM** `$351k–$702k ARR` `[Bottom-Up Estimate]`. **Paddle** or **Dodo Payments** MoR, `~91.2%` gross margin.
5. **100-Point Scorecard:** `Dem 8 | Att 7 | Dist 6 | Wedge 7 | Sev 8 | Freq 7 | Conv 6 | Tech 8 | Price 7 | Time 8` = **`71.2 / 100`** (`Medium`).
6. **Fatal Flaw Critic P1 Warnings & 7-Day Test:**
   - *P1:* WooCommerce Stripe `10.8.2+/11.x` already pushed patches for Adaptive Pricing; `DisputeGuard` offers 3 free disputes/mo; 6-month fix-once churn cliff; 2-key (Woo REST + Stripe Restricted) onboarding friction.
   - *7-Day Test:* Free external "Stripe vs. Woo Orphaned Payment Scanner" + `$29/mo` Founding Plan (`Pass: >= 5 paid stores out of 50 scans`).

---

## Phase 2 & 3 Rejections Summary (9 Killed — Zero Quota Padding)
- **8 Killed in Phase 2 (Hard Gates A–E):** Connect-to-Forge migration fixer (`C3-CAND-02`), Atlassian Data Center EOL audit (`C3-CAND-04`), Confluence Mermaid/Tables (`C3-CAND-05`), AI Jira test case generators (`C3-CAND-06`), WP subscriptions (`C3-CAND-09`), WP form builders (`C3-CAND-10`), WP page builders/SEO (`C3-CAND-11`), WP static/MCP hosting (`C3-CAND-12`).
- **1 Killed in Phase 3 by Fatal Flaw Critic (`P0`):** `C3-CAND-08` (Offloaded WooCommerce Ad/Feed/Tax Sync SaaS) — `Product Feed PRO` Free & `CTX Feed` Free already provide unlimited products & feeds for `$0` without Jetpack, plus `0` autocomplete pull & `0` HN velocity.
