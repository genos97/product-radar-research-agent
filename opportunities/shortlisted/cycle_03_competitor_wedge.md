# Cycle 03 — 3-Layer Competitor & 10x Wedge Dossier

**Analyst:** `product-radar-competitor-wedge`  
**Date:** 2026-12-26  
**Scope:** Live pricing, 3-layer competitive existence check, switching triggers, and 10x wedges for `C3-CAND-01`, `C3-CAND-03`, `C3-CAND-07`, and `C3-CAND-08`.

---

## Summary Comparison

| Candidate | Primary Incumbent Pain | Crowding Risk | Wedge Score | Confidence |
| :--- | :--- | :--- | :---: | :---: |
| **C3-CAND-01** (Jira Test Mgmt) | Whole-instance Jira seat tax (`$7,280/yr` @ 100 users) + Connect EOL (`Jan 31, 2027`) | Medium-High (Qase, Testmo, QA Sphere exist) | **7.5 / 10** | High |
| **C3-CAND-03** (Tempo Timesheets) | Whole-instance billing + `15–25%` Sep 2025 hike + JQL/export timeouts | High (Clockify, Everhour, Harvest exist) | **6.5 / 10** | High |
| **C3-CAND-07** (Woo Stripe/Disputes) | Auto-enabled Adaptive Pricing losing paid orders + `25%` Chargeflow cut | Low-Medium (gap between webhook/order & dispute tools) | **8.0 / 10** | High |
| **C3-CAND-08** (Woo Ad/Feed/CAPI) | Google for WooCommerce Action Scheduler MySQL crashes + Jetpack OAuth loops | Medium-High (CTX Feed, AdTribes, DataFeedWatch exist) | **7.0 / 10** | High |

---

## 1. C3-CAND-01 — Jira Test Management (Zephyr/Xray) Per-User Tier Tax, Excel Fallback & Connect-to-Forge EOL

### 3-Layer Competitor Matrix

| Name | Layer | Live Pricing (Verified) | Strengths | Verified Weakness / 1–3★ Complaints | Source URL |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **TestRail** | Layer 1 (Direct Paid SaaS) | Essentials `~$22.50/user/mo` (5-user cap); Pro `~$38.95/user/mo`; Enterprise `~$77.90/user/mo` (annual) | Mature 2-way Jira connector, industry-standard traceability & reporting | Dated/clunky UI; slow on large test suites; steep price jump past 5 users | [testrail.com](https://www.testrail.com/), [qasphere.com](https://qasphere.com/) |
| **Qase** | Layer 1 (Direct Paid SaaS) | Free (up to 4 users, no integrations); Teams `~$35/user/mo` annual (`$42` monthly, 5-seat min); Collaborators `$10/user/mo` | Modern UI, bidirectional Jira/Linear sync, AI test generation | Strict 5-seat minimum (`$175/mo` floor); AI credit overages (`$0.40/credit`) | [practitest.com](https://www.practitest.com/), [testmuai.com](https://www.testmuai.com/) |
| **Testmo** | Layer 1 (Direct Paid SaaS) | Team `~$59/mo` base (includes 5 users; `~$50/mo` annual); Business bundles 15 users | Unified manual + CLI/CI automation + exploratory testing | Bundled seat tiers penalize `<5` user teams; early Jira project widget friction | [testmo.com](https://www.testmo.com/), [atlassian.com](https://marketplace.atlassian.com/) |
| **QA Sphere** | Layer 1 (Direct Paid SaaS) | Freemium / 30-day free trial; competitive per-seat scaling | Keyboard-first UI, fast AI test/bug generation, Jira sync | Newer entrant; fewer advanced reporting customizations and templates | [qasphere.com](https://qasphere.com/), [testguild.com](https://testguild.com/) |
| **Xray (Atlassian Marketplace)** | Layer 2 (Ecosystem Plugin) | `~$100/yr` (`<=10` Jira users); `~$7,280/yr` (`$728/mo`) at 100 Jira users (Standard); Advanced/Enterprise higher | Native Jira issue types, strong BDD/Cucumber & CI REST ingestion | Whole-instance Jira seat tax even for 5 QA testers; weeks-long admin setup; Forge Remote migration complexity | [marketplace.atlassian.com/apps/1211769](https://marketplace.atlassian.com/apps/1211769/com.xpandit.plugins.xray?tab=reviews), [qasphere.com](https://qasphere.com/) |
| **Zephyr Essential / Standard (Scale)** | Layer 2 (Ecosystem Plugin) | `~$10/mo` (`<=10` users); `~$6.35–$9.52/Jira user/mo` (up to 100 users) across whole Jira site | Deep Jira story/epic linking, cross-project folders & versioning | Whole-instance Jira seat tax; API/UI lag at 100k+ execution scale; feature gating | [marketplace.atlassian.com/apps/1213259](https://marketplace.atlassian.com/apps/1213259/com.kanoah.test-manager?tab=reviews), [qasphere.com](https://qasphere.com/) |
| **Jira Custom Issue Types + Excel/Playwright HTML** | Layer 3 (Free Default / Workaround) | `$0` (native Jira + Excel/Sheets + GitHub Actions JUnit/Playwright) | Zero extra license cost; no Marketplace vendor lock-in | Manual copy-paste between CI reports, spreadsheets, and Jira tickets; zero flaky-test trend tracking | — |

### Exact 10x Wedge Statement
**1/5th Price / Zero Seat-Tax + 10x Speed:** A flat-tier, QA-seat-only SaaS (`$39/mo` flat for up to 10 QA seats + unlimited Jira-user read-only links) with 2-way Jira Cloud REST/OAuth sync, 1-command Playwright/JUnit CI ingestion, and 1-click Xray/Zephyr/Excel import—cutting a 100-user org's bill from `$7,280/yr` (Xray) to `$468/yr` while bypassing Atlassian Connect EOL risk.

### Switching Trigger & Switching Cost
- **Switching Trigger (Why Today):** Atlassian blocked new Connect listings on **Sep 17, 2025**, froze Connect feature updates in **March 2026**, and reaches Connect End of Support on **Jan 31, 2027**—forcing renewals and audits at the exact moment 50–250 user orgs hit Xray/Zephyr whole-instance renewal sticker shock.
- **Switching Cost Mitigation:** Provide a zero-friction 1-click importer for Xray/Zephyr JSON/XML exports and Excel/CSV test matrices, plus OAuth2 Jira Cloud linking that preserves existing Jira issue keys without creating custom Jira issue types.

### Wedge Score: **7.5 / 10** (`Confidence: High`)
*Note:* Whole-instance Jira tax is severe and verified, but Layer 1 is already contested by Qase, Testmo, and QA Sphere. Winning requires sharp positioning on **flat-tier pricing (`$39/mo` vs `$175+/mo` Qase floor)** and **zero-friction Xray/Zephyr/Excel migration**.

---

## 2. C3-CAND-03 — Tempo Timesheets & Jira Financial/Capacity Addon Instability & JQL/Export Breakage

### 3-Layer Competitor Matrix

| Name | Layer | Live Pricing (Verified) | Strengths | Verified Weakness / 1–3★ Complaints | Source URL |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **Toggl Track** | Layer 1 (Direct Paid SaaS) | Free (`<=3` users); Starter `$9/user/mo`; Premium `$18/user/mo` (annual) | Best-in-class timer UX, idle detection, browser extension | **Jira integration and timesheet approvals gated behind `$18/user/mo` Premium tier** | [timely.com](https://timely.com/), [addons.mozilla.org](https://addons.mozilla.org/en-US/firefox/addon/toggl-button-time-tracker/reviews/) |
| **Everhour** | Layer 1 (Direct Paid SaaS) | Free (`<=5` users, limited); Team `~$8.50/user/mo` (5-seat minimum) | Embeds timers directly inside Jira cards; strong budget alerts | Forced 5-seat minimum (`$42.50/mo` floor); external billing feel | [everhour.com](https://everhour.com/) |
| **Harvest** | Layer 1 (Direct Paid SaaS) | Free (1 seat); Teams `~$9–$14/seat/mo` | Gold standard for client invoicing & QuickBooks/Xero sync | Jira integration feels like an afterthought; weak sprint/JQL analytics | [keito.ai](https://keito.ai/), [emergent.sh](https://emergent.sh/) |
| **Clockify** | Layer 1 (Direct Paid SaaS) | Free (`<=5` users); Basic `$3.99/user/mo`; Standard `$5.49/user/mo`; Pro `$7.99/user/mo` (annual) | Very cheap active-user billing; free Jira Marketplace connector | Clunky/disconnected Jira UI; desktop-to-extension sync quirks; approvals gated behind Standard | [clockify.me](https://clockify.me/), [atlassian.com](https://marketplace.atlassian.com/) |
| **Tempo Timesheets (Atlassian Marketplace)** | Layer 2 (Ecosystem Plugin) | `~$10/mo` (`<=10` users); `~$5.99/user/mo` (11–100 users) across whole Jira site; **+15% to +25% hike effective Sep 15, 2025** | Deep Jira native worklogs, CapEx/OpEx & BI connectors | Whole-instance Jira seat tax; compounding add-on costs (Capacity Planner); **JQL/raw-data export timeouts & crashes** from external cloud storage sync | [tempo.io](https://www.tempo.io/pricing), [marketplace.atlassian.com/apps/6572](https://marketplace.atlassian.com/apps/6572/is.origo.jira.tempo-plugin?tab=reviews) |
| **Clockwork (HeroCoders)** | Layer 2 (Ecosystem Plugin) | Free (`<=10` Jira users); Pro scales by total Jira user count | Lives natively inside Jira; generous 10-user free tier | Whole-instance Marketplace seat tax above 10 users; Jira-only | [planim.app](https://planim.app/) |
| **Native Jira Worklogs + JQL + Python/Excel** | Layer 3 (Free Default / Workaround) | `$0` (Jira `Time Spent` + CSV export + Tempo/Jira REST scripts) | No per-seat cost; direct data access | No timesheet approval, no CapEx/OpEx rollups, manual JQL/API pagination scripts needed to avoid timeouts | — |

### Exact 10x Wedge Statement
**1/5th Price / Zero Seat-Tax + 10x Export Reliability:** An active-tracker-only / flat-tier (`$29/mo` for up to 15 active trackers) Jira Cloud worklog, capacity, and async paginated JQL-to-CSV/CapEx export SaaS via Jira REST API—undercutting Tempo's whole-instance billing (`~$5.99/user/mo` + `15–25%` hike) and eliminating browser export timeouts.

### Switching Trigger & Switching Cost
- **Switching Trigger (Why Today):** Tempo's **Sep 15, 2025** list price hike (`+15%` for 1–250 users, `+20%` for 251–5,000, `+25%` for 5,000+) combined with whole-site Jira billing and recurring raw-data/JQL export crashes.
- **Switching Cost Mitigation:** Sync directly with native Jira `worklog` objects via Jira Cloud REST API (no proprietary data lock-in) and provide a 1-click Tempo CSV/REST historical backfill importer.

### Wedge Score: **6.5 / 10** (`Confidence: High`)
*Note:* Clockify (`$3.99–$7.99/user/mo`) and Everhour (`$8.50/user/mo`) already solve the "active-user-only Jira time tracking" wedge in Layer 1. Differentiation must center specifically on **async paginated JQL/CapEx/OpEx financial exports without Tempo UI crashes** + **flat-tier pricing**.

---

## 3. C3-CAND-07 — WooCommerce Stripe & WooPayments Checkout/Webhook/Dispute Breakage

### 3-Layer Competitor Matrix

| Name | Layer | Live Pricing (Verified) | Strengths | Verified Weakness / 1–3★ Complaints | Source URL |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **Chargeflow** | Layer 1 (Direct Paid SaaS) | `$0/mo` base + **25% success fee** on won disputes + **`$29` per pre-dispute alert** | Hands-off AI evidence compilation & Verifi/Ethoca alerts | **25% recovery cut is steep** for easy wins; mixed friendly-fraud win rates; **does not monitor Stripe Adaptive Pricing regressions or lost paid orders** | [chargeflow.io](https://www.chargeflow.io/), [reddit.com](https://www.reddit.com/) |
| **DisputeGuard / DisputeProof** | Layer 2 (Ecosystem WP Plugins) | Plugin license / SaaS tier (varies) | Syncs WooCommerce order/tracking metadata into Stripe dispute evidence checklists (Visa CE 3.0) | WordPress-side plugins only; **zero protection against Stripe Adaptive Pricing checkout-session regressions or cached/dropped webhooks** | [wordpress.org (DisputeGuard)](https://wordpress.org/), [wordpress.org (DisputeProof)](https://wordpress.org/) |
| **WooCommerce Stripe Gateway / WooPayments** | Layer 2 (Official Gateways) | Free plugin (Stripe transaction + `$15` dispute fees) | Native inline checkout, Apple/Google Pay, WP Admin dispute UI | **v10.8.x+ auto-enabled Adaptive Pricing**, switching `PaymentIntent` to `Checkout Session` and dropping `order_id` metadata—leaving paid orders stuck in `Pending payment` until auto-cancelled; aggressive caches return `200 OK` HTML on `/?wc-api=wc_stripe` | [woocommerce.com/products/stripe](https://woocommerce.com/products/stripe/), [wordpress.org/support](https://wordpress.org/support/topic/features-magically-turn-on-and-the-support-is-useless/) |
| **Manual Stripe Dashboard + Cache Exclusions** | Layer 3 (Free Default / Workaround) | `$0` (Stripe's built-in 3-day webhook retry + manual Dashboard dispute uploads + Cloudflare/WP Rocket rules) | No extra subscription | Merchants only notice silent webhook/cache drops or Adaptive Pricing regressions **after paid orders auto-cancel** or 7–21 day dispute windows expire | — |

### Exact 10x Wedge Statement
**Newly Unlocked Capability + 1/5th Price (0% Recovery Cut):** A `$29/mo` flat-rate external watchdog SaaS that polls Stripe `Checkout Sessions` and `PaymentIntents` against WooCommerce REST orders every 5 minutes to auto-reconcile "paid but pending/cancelled" orders, locks/alerts on auto-enabled Stripe Adaptive Pricing drift, and auto-builds Visa CE 3.0 dispute evidence packets without Chargeflow's 25% cut.

### Switching Trigger & Switching Cost
- **Switching Trigger (Why Today):** WooCommerce Stripe Gateway `10.8.x+` silently auto-enabled Adaptive Pricing for merchants, breaking `order_id` webhook metadata and leaving paid customers with cancelled orders—exposing the blind spot in Stripe's `200 OK` webhook reporting.
- **Switching Cost Mitigation:** Zero WordPress plugin required (connects externally via Stripe Restricted API Key + WooCommerce REST API keys in `<3 min`), eliminating WP caching/firewall interference entirely.

### Wedge Score: **8.0 / 10** (`Confidence: High`)
*Note:* Strongest wedge in this batch. Layer 1 (Chargeflow) charges `25%` of recovered funds and ignores checkout/webhook order loss; Layer 2 (DisputeGuard/DisputeProof) runs inside WP and cannot detect external Stripe-vs-Woo order drift.

---

## 4. C3-CAND-08 — WooCommerce Ad/Feed/Tax Sync Plugins Causing MySQL Crashes, OAuth Loops & Hidden Jetpack Lock-in

### 3-Layer Competitor Matrix

| Name | Layer | Live Pricing (Verified) | Strengths | Verified Weakness / 1–3★ Complaints | Source URL |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **DataFeedWatch** | Layer 1 (Direct Paid SaaS) | `~$53–$70/mo` (1k–5k SKUs) up to `$198+/mo` (Agency) | Offloaded cloud feed rules, 60+ countries, strong diagnostics | **Expensive for variant-heavy WooCommerce stores** because every product variant counts as a separate SKU | [adsparadise.com](https://adsparadise.com/), [datafeedwatch.com](https://www.datafeedwatch.com/) |
| **Channable** | Layer 1 (Direct Paid SaaS) | Starts `~$35–$49/mo` (500 items); modular add-ons | Enterprise multi-marketplace & PPC automation | **Add-on creep makes scaling expensive**; steep pricing/UI learning curve | [wisepim.com](https://wisepim.com/), [capterra.com](https://www.capterra.com/) |
| **Google for WooCommerce (ex-Google Listings & Ads)** | Layer 2 (Official WP Plugin) | `$0` (Free) | Official Google Merchant Center & Ads integration | **Bloats `wp_actionscheduler_actions`/`_logs` causing MySQL crashes** (`Table is marked as crashed`, `Commands out of sync`); **Jetpack/WordPress.com OAuth redirect loops** & mandatory Jetpack lock-in | [woocommerce.com/products/google-listings-and-ads](https://woocommerce.com/products/google-listings-and-ads/), [wordpress.org/support](https://wordpress.org/support/topic/caused-multiple-site-crashes/) |
| **CTX Feed Pro (WebAppick)** | Layer 2 (Ecosystem WP Plugin) | `~$119/yr` (`~$107` discounted) single site; `$199/yr` 5 sites | Unlimited products/feeds, 220+ channels, flat annual fee | Runs feed generation locally on WordPress PHP workers/WP-Cron | [webappick.com](https://webappick.com/), [g2.com](https://www.g2.com/) |
| **Product Feed PRO (AdTribes)** | Layer 2 (Ecosystem WP Plugin) | `$0` Free; `~$99.50/yr` Elite (single site) | 90k+ installs (`~4.7★`), handles variable product price mismatches | Runs inside WordPress; renewal tier price jumps | [adtribes.io](https://www.adtribes.io/), [wordpress.org](https://wordpress.org/) |
| **PixelYourSite** | Layer 2 (Ecosystem WP Plugin) | `$0` Free (basic CAPI); Pro/All Access `$150–$199+/yr` (`$500+/yr` agency) | Reliable Meta Pixel + CAPI deduplication, high EMQ | Subscription fatigue for single-channel stores; **no Google/Meta product feed or tax sync** | [pixelyoursite.com](https://www.pixelyoursite.com/) |
| **Manual GMC CSV/Sheets + WP-CLI `action-scheduler clean` + GTM** | Layer 3 (Free Default / Workaround) | `$0` (or `$25–$100` Upwork gig) | Zero plugin bloat | Requires DevOps/MySQL repair (`REPAIR TABLE`, `DISABLE_WP_CRON`), manual feed updates | — |

### Exact 10x Wedge Statement
**10x Reliability / Zero-Glue + 1/3rd Price (vs DataFeedWatch):** A `$25/mo` flat-rate, variant-unlimited (up to 25k SKUs) offloaded SaaS that syncs WooCommerce REST API deltas to Google Merchant Center, Meta Catalog + server-side CAPI, and tax feeds—eliminating Action Scheduler MySQL crashes, Jetpack OAuth loops, and DataFeedWatch's per-variant SKU tax.

### Switching Trigger & Switching Cost
- **Switching Trigger (Why Today):** Merchants uninstalling `Google for WooCommerce` after `wp_actionscheduler` table crashes take down checkout/MySQL or trap them in Jetpack/WordPress.com OAuth loops.
- **Switching Cost Mitigation:** Connect via standard WooCommerce REST API read-only consumer keys + direct Google/Meta OAuth (zero WordPress plugin, zero Jetpack account required), generating a live Merchant Center feed URL in `<3 min`.

### Wedge Score: **7.0 / 10** (`Confidence: High`)
*Note:* CTX Feed Pro (`$119/yr`) and Product Feed PRO (`$99.50/yr`) are entrenched, well-reviewed Layer 2 options, and DataFeedWatch/Channable cover Layer 1. The wedge only holds if positioned strictly as **offloaded SaaS (zero WP/MySQL load, zero Jetpack) + flat variant-unlimited pricing + bundled Meta CAPI**.
