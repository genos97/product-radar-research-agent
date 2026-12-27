# Cycle 3 Distribution & Crowd Attention Analysis

**Ranking (Zero-Ad-Budget Distribution Potential):**
1. **C3-CAND-01 (Jira QA-Seat-Only Test Management + Playwright/JUnit Sync): 25/30**
2. **C3-CAND-03 (Active-Tracker-Only Jira Worklog, `asUser` JQL & Clean CSV Export): 21/30**
3. **C3-CAND-07 (WooCommerce Stripe Checkout-Lock, Webhook Replay & Dispute Evidence): 21/30**
4. **C3-CAND-08 (Offloaded WooCommerce Ad/Feed/Tax Sync via REST API): 16/30**

| Candidate | Crowd Attention | Pull Distribution | Self-Serve Conversion | Total | Primary Bottleneck |
| :--- | :---: | :---: | :---: | :---: | :--- |
| **C3-CAND-01** | 8/10 | 9/10 | 8/10 | **25/30** | External `K > 0` relies on agency/client sign-off links; orgs may restrict third-party Jira OAuth |
| **C3-CAND-03** | 6/10 | 7/10 | 8/10 | **21/30** | Dry timesheet/CSV demo; internal payroll exports limit external `K > 0` spread |
| **C3-CAND-07** | 7/10 | 7/10 | 7/10 | **21/30** | `K ≈ 0` (private store ops); requires both WooCommerce REST + Stripe Restricted Key |
| **C3-CAND-08** | 4/10 | 6/10 | 6/10 | **16/30** | Invisible backend middleware (`<= 4/10` demo penalty); zero `K > 0` loop; 3-way OAuth friction |

---

## C3-CAND-01: Jira Test Management (Zephyr/Xray) Per-User Tier Tax, Excel Fallback & Connect-to-Forge EOL

- **Wedge:** Standalone QA-seat-only SaaS with 2-way Jira Cloud REST/OAuth sync and native Playwright/JUnit ingestion, eliminating Atlassian Marketplace whole-instance per-user tier tax ($10 flat <=10 users, then whole-instance scaling) and Jan 2027 Connect EOL risk.

### 15-Second Silent Demo Script
- **Shot 1 (0–5s — Before):** Split screen. Left: Jira Billing shows `"120 Jira Users x Xray = $600+/mo (for 5 QA engineers)"` beneath a red Jira warning banner (`"runs on a platform we'll no longer support after January 2027"`). Right: CI terminal throws `"POST /execution -> 500 Internal Server Error"` on Playwright upload.
- **Shot 2 (5–10s — 1-Click Action):** User clicks `"Connect Jira Cloud (OAuth)"` and drags-and-drops a `playwright-report.json` / `junit.xml` file onto the canvas.
- **Shot 3 (10–15s — After):** Interactive Test Cycle Bar Chart snaps into view; Jira issue `PROJ-412` auto-updates with a linked failed test + stack trace; top-right pricing badge flips to `"5 QA Seats = $49/mo (Saved $551/mo)"`.

### Growth Loop Diagram & Bottleneck
- **Loop:** `[QA runs Playwright/JUnit or Test Cycle] -> [Clicks "Share Interactive Run Report"] -> [Read-only interactive bar-chart link posted in Jira ticket / Slack / PR] -> [Devs, PMs, & external clients/agencies view without a QA seat + see "Powered by [Tool] — Pay only for QA seats"] -> [Signup]`
- **Bottleneck:** Intra-org viewers (devs/PMs) share the same Jira instance, so cross-org `K > 0` virality depends on QA agencies, contractors, or release sign-off links shared with external stakeholders.

### Primary Pull Channel + Free-Tool Wedge
- **Marketplace ASO & Autocomplete Evidence (`verify_trends_and_killcheck.py`):**
  - Google Autocomplete confirms active buyer search: `"xray jira alternative"` -> `["xray jira alternatives", "jira xray free alternative"]`; `"xray jira pricing"` -> `["xray jira pricing", "xray jira plugin pricing", "xray test management jira pricing", "xray for jira cloud pricing"]`; `"zephyr jira alternative"` -> `["zephyr jira alternative", "zephyr vs jira"]`; `"zephyr jira pricing"` -> `["zephyr jira pricing", "zephyr scale jira pricing", "zephyr jira plugin pricing"]`.
  - HN velocity for `"xray jira"` is **rising** (`173` hits last 12m vs `132` prior 12m, `1.31x` YoY).
  - Target channels: Atlassian Marketplace (`qa seat only test management`, `playwright jira sync`), npm / GitHub Marketplace (`playwright-jira-reporter`, `junit-jira-sync`).
- **Free-Tool Wedge:** **Jira QA Tier-Tax & Connect EOL Calculator** (`/tools/jira-qa-tax-calculator`) — user inputs total Jira seats and active QA seats; tool outputs annual Xray/Zephyr whole-instance overcharge + Jan 2027 Atlassian Connect EOL migration checklist.
- **Programmatic SEO & ORB Targets:** `/alternatives/xray-jira-pricing`, `/alternatives/zephyr-scale-without-all-users`, `/integrations/playwright-to-jira-cloud`. Launch on `r/QualityAssurance`, `r/jira`, Playwright Discord, and Show HN.

### `<3 Min` Self-Serve Onboarding Path
1. **Click 1 (0:30):** `"Sign in with Atlassian OAuth"` and select Jira Cloud workspace.
2. **Click 2 (1:15):** `"Import Xray/Zephyr CSV or Drop Playwright/JUnit XML"`.
3. **Click 3 (2:15):** `"Map 1 Jira Project"` -> interactive Test Execution dashboard and 2-way Jira issue link live on real data.

- **Crowd Attention Score:** `8/10`
- **Pull Distribution Score:** `9/10`
- **Self-Serve Conversion Score:** `8/10`

---

## C3-CAND-03: Tempo Timesheets & Jira Financial/Capacity Addon Instability & JQL/Export Breakage

- **Wedge:** Active-tracker-only / flat-tier Jira Cloud worklog, capacity, and clean CSV/financial export SaaS via Jira REST API, undercutting Tempo's whole-instance per-seat billing (~$5.99/user/mo + 15–25% recent price hike) and fixing `asApp` JQL breakage.

### 15-Second Silent Demo Script
- **Shot 1 (0–5s — Before):** Three-panel pain: Tempo lockout screen (`"Choose which apps you would like on your Jira instance"`), Jira JQL `worklogAuthor = currentUser()` returning `0 results` (logged by `Tempo Service`), and an Excel export with merged `"PROJ-12 Fix login"` ticket/title columns.
- **Shot 2 (5–10s — 1-Click Action):** User clicks `"Log 2.5h as Me"` in the standalone timesheet grid and clicks `"Export Clean Financial CSV"`.
- **Shot 3 (10–15s — After):** Jira JQL `worklogAuthor = currentUser()` turns green with the user's real name; Excel opens with clean separated `Key | Summary | Hours | Rate` columns; billing badge reads `"12 Active Trackers = $59/mo (vs. 150 Jira Seats)"`.

### Growth Loop Diagram & Bottleneck
- **Loop:** `[Agency/Consultancy logs billable Jira hours] -> [Clicks "Share Client Timesheet Portal"] -> [Read-only branded approval link sent to external client/finance] -> [Client approves hours without Jira login + sees "Verified Jira Worklogs via [Tool] — Pay only for active trackers"] -> [Signup]`
- **Bottleneck:** Many teams export Tempo CSVs strictly for internal payroll/ERP rather than external client approval, which suppresses natural `K > 0` unless the shareable Client Portal is the default workflow.

### Primary Pull Channel + Free-Tool Wedge
- **Marketplace ASO & Autocomplete Evidence (`verify_trends_and_killcheck.py`):**
  - Google Autocomplete confirms direct switching intent: `"tempo timesheets alternative"` -> `["tempo timesheets alternative in jira", "tempo timesheets alternative", "tempo timesheets pricing"]`; `"tempo timesheets pricing"` -> `["tempo timesheets pricing", "tempo timesheets jira pricing"]`.
  - HN velocity is minimal (`1` hit last 12m vs `0` prior 12m).
  - Target channels: Chrome/Firefox Web Store (`jira worklog timer`, `toggl jira sync`), Atlassian Marketplace (`tempo alternative`, `jira clean csv export`).
- **Free-Tool Wedge:** **Tempo Seat-Tax & JQL `asApp` Auditor** (`/tools/tempo-seat-calculator`) — calculates whole-instance waste (total Jira users vs. active trackers) and checks whether existing Jira worklogs are broken under `worklogAuthor = currentUser()`.
- **Programmatic SEO & ORB Targets:** `/alternatives/tempo-timesheets-pricing`, `/fix-jira-jql-worklogauthor-tempo`, `/tools/toggl-to-jira-worklog-sync`. Launch on `r/jira`, Atlassian Community forums, and agency ops communities.

### `<3 Min` Self-Serve Onboarding Path
1. **Click 1 (0:30):** `"Connect Jira Cloud (OAuth)"` with user-scoped worklog permissions (`asUser`).
2. **Click 2 (1:15):** `"Select Active Projects & Billable Rates"`.
3. **Click 3 (2:15):** `"Log 1st Worklog & Download Clean CSV"` -> immediate `currentUser()` JQL verification.

- **Crowd Attention Score:** `6/10`
- **Pull Distribution Score:** `7/10`
- **Self-Serve Conversion Score:** `8/10`

---

## C3-CAND-07: WooCommerce Stripe & WooPayments Checkout/Webhook/Dispute Breakage

- **Wedge:** Lightweight WooCommerce Stripe checkout-lock, webhook replay/order-reconciliation, and chargeback dispute-evidence layer that prevents auto-enabled Adaptive Checkout regressions and lost paid orders.

### 15-Second Silent Demo Script
- **Shot 1 (0–5s — Before):** Split screen. Left: Stripe Dashboard shows `"$284.00 Succeeded"`. Right: WooCommerce Order shows `"Cancelled (Webhook Timeout)"` alongside a checkout page cluttered with unrequested Adaptive Checkout buttons.
- **Shot 2 (5–10s — 1-Click Action):** Merchant toggles `"Lock Checkout Methods"` and clicks `"Reconcile & Replay Missed Webhooks"`.
- **Shot 3 (10–15s — After):** Cancelled order flips to `"Processing ($284.00 Recovered)"`, checkout snaps to clean Card + Apple Pay only, and 1-click `"Generate Dispute Evidence PDF"` compiles tracking, AVS, and IP logs.

### Growth Loop Diagram & Bottleneck
- **Loop:** `[Agency/Developer audits WooCommerce store] -> [Exports "Checkout & Webhook Health Report" PDF/link] -> [Merchant views recovered revenue & locked checkout] -> [Installs on store / recommends in Woo groups]`
- **Bottleneck:** **Weak (`K ≈ 0`).** Checkout locking, webhook replay, and bank dispute PDFs are private store-owner operations with no natural external viewer touchpoint; cross-store spread relies on WooCommerce agencies managing multiple client sites.

### Primary Pull Channel + Free-Tool Wedge
- **Marketplace ASO & Autocomplete Evidence (`verify_trends_and_killcheck.py`):**
  - Google Autocomplete shows thin direct alternative queries: `"woocommerce stripe alternative"` -> `["woocommerce stripe alternative"]`; `"woocommerce stripe pricing"` -> `["woocommerce stripe pricing", "woocommerce stripe fees"]`.
  - HN velocity for `"woocommerce stripe"` is **rising** (`17` hits last 12m vs `9` prior 12m, `1.89x` YoY).
  - Target channels: WordPress.org Plugin Directory (`woocommerce stripe webhook`, `woocommerce stripe cancelled order`, `woopayments dispute`).
- **Free-Tool Wedge:** **WooCommerce Stripe Webhook & Adaptive Checkout Drift Checker** (`/tools/woo-stripe-webhook-check`) — tests store webhook endpoint latency/HTTP status and flags auto-enabled checkout payment methods.
- **Programmatic SEO & ORB Targets:** `/fix-woocommerce-stripe-paid-order-cancelled`, `/disable-woocommerce-stripe-adaptive-checkout`, `/woocommerce-chargeback-evidence-template`. Launch on `r/woocommerce`, WordPress.org support threads, and Woo agency communities.

### `<3 Min` Self-Serve Onboarding Path
1. **Click 1 (0:45):** Connect WooCommerce Store (REST API OAuth) + paste Stripe Restricted Read/Dispute Key.
2. **Click 2 (1:30):** Click `"Scan Last 30 Days Stripe vs. Woo Orders"`.
3. **Click 3 (2:30):** Review mismatched paid-but-cancelled orders -> click `"Replay & Lock Checkout"`.

- **Crowd Attention Score:** `7/10`
- **Pull Distribution Score:** `7/10`
- **Self-Serve Conversion Score:** `7/10`

---

## C3-CAND-08: WooCommerce Ad/Feed/Tax Sync Plugins Causing MySQL Crashes, OAuth Loops & Hidden Jetpack Lock-in

- **Wedge:** Offloaded SaaS Google Merchant/Meta product feed + CAPI + tax sync via WooCommerce REST API, eliminating Action Scheduler MySQL crashes, OAuth loops, and Jetpack lock-in.

### 15-Second Silent Demo Script
- **Shot 1 (0–5s — Before):** WP Admin error screen showing `"MySQL CPU 100% — 7.7M Failed Action Scheduler Jobs"` next to a looping Meta/Google OAuth popup and a mandatory Jetpack connection wall.
- **Shot 2 (5–10s — 1-Click Action):** User pastes Store URL + WooCommerce REST key and clicks `"Offload Feed & CAPI to Cloud"`.
- **Shot 3 (10–15s — After):** Server CPU bar drops from `100%` to `4%`; status badge reads `"4,200 SKUs Synced to Google & Meta — 0 WP Cron Jobs, No Jetpack"`.

### Growth Loop Diagram & Bottleneck
- **Loop:** `[Merchant connects store] -> [Offloaded cloud syncs XML/JSON feeds to Google Merchant & Meta] -> [Automated bot ingestion only]`
- **Bottleneck:** **Zero (`K = 0`).** Product feeds, server-side CAPI events, and tax calculations are invisible backend middleware consumed by ad platforms, generating zero human-facing external artifacts.

### Primary Pull Channel + Free-Tool Wedge
- **Marketplace ASO & Autocomplete Evidence (`verify_trends_and_killcheck.py`):**
  - Google Autocomplete returned **0 suggestions** for `"woocommerce google listings and ads alternative/pricing"` and **0 suggestions** for `"woocommerce product feed alternative/pricing"`.
  - HN velocity is `0` (`flat_zero`) for `"woocommerce google listings and ads"` and `5` vs `5` (`stable`, `1.0x`) for `"woocommerce product feed"`.
  - Target channels: WordPress.org Plugin Directory (`woocommerce product feed without jetpack`, `google merchant feed woocommerce`), WooCommerce Marketplace.
- **Free-Tool Wedge:** **WooCommerce Product Feed & Action Scheduler Bloat Auditor** (`/tools/woo-feed-bloat-audit`) — validates public product feed output and flags Action Scheduler / WP-Cron bottleneck risks.
- **Programmatic SEO & ORB Targets:** `/fix-google-for-woocommerce-action-scheduler-crash`, `/woocommerce-google-merchant-without-jetpack`, `/meta-for-woocommerce-not-connecting-fix`. Launch on `r/woocommerce` and managed WP hosting forums (Kinsta, Cloudways, WP Engine).

### `<3 Min` Self-Serve Onboarding Path
1. **Click 1 (0:45):** Enter Store URL -> approve WooCommerce REST API OAuth.
2. **Click 2 (1:45):** Connect Google Merchant / Meta Business via standalone OAuth (bypassing Jetpack).
3. **Click 3 (2:45):** Click `"Generate & Push Feed"` -> inspect first synced SKU batch.

- **Crowd Attention Score:** `4/10` *(penalized `<= 4/10` per rubric: invisible backend cron/middleware)*
- **Pull Distribution Score:** `6/10`
- **Self-Serve Conversion Score:** `6/10`
