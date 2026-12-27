# Cycle 13 Distribution & Crowd Attention Analysis

**Ranking (Zero-Ad-Budget Distribution Potential):**
1. **C13-CAND-09 (Structure by Tempo / Gantt Charts Billing & Formula Friction): 24/30**
2. **C13-CAND-06 (WordPress Appointment & Booking Plugin Reliability & Support Decay): 23/30**
3. **C13-CAND-10 (Tempo Timesheets App-Access Lockout & JQL Worklog Breakage): 23/30**
4. **C13-CAND-03 (WPML WooCommerce Checkout Breakage & Database Bloat): 22/30**
5. **C13-CAND-05 (WordPress Multilingual Manual Duplication Friction (Polylang)): 22/30**

| Candidate | Crowd Attention | Pull Distribution | Self-Serve Conversion | Total | Primary Bottleneck |
| :--- | :---: | :---: | :---: | :---: | :--- |
| **C13-CAND-09** | 8/10 | 8/10 | 8/10 | **24/30** | Views stay mostly inside a single Jira tenant unless shared via external stakeholder links or Atlassian Solution Partners |
| **C13-CAND-06** | 7/10 | 8/10 | 8/10 | **23/30** | Paid tiers typically remove the `"Powered by"` booking widget footer, dampening consumer-to-SMB `K > 0` spread |
| **C13-CAND-10** | 6/10 | 8/10 | 9/10 | **23/30** | Back-office timesheet and JQL fixes have lower muted-feed visual drama and limited external non-user touchpoints |
| **C13-CAND-03** | 7/10 | 8/10 | 7/10 | **22/30** | WooCommerce stores strip badges from checkout/switchers, and live checkout cutover requires careful staging checks |
| **C13-CAND-05** | 7/10 | 7/10 | 8/10 | **22/30** | Admin-only Site Editor sync creates minimal frontend viral surface; relies on FSE agency and theme-builder reuse |

---

## C13-CAND-09: Structure by Tempo / Gantt Charts Billing & Formula Friction

- **Wedge:** Lightweight Jira Cloud Forge hierarchy & Gantt app with visual date/rollup builders (no cryptic Structure formulas) for Jira Standard teams avoiding Jira Premium upgrades.

### 15-Second Silent Demo Script
- **Shot 1 (0–5s — Before):** Split screen of Jira PM pain: a cryptic Structure formula column throws a red syntax error (`"EXPR Error in Story Points Rollup"`), next to a stacked Tempo quote (`"Structure + Structure.Gantt: 2 Apps × Full Jira User Tier"` vs. `"Jira Premium Upgrade"`).
- **Shot 2 (5–10s — 1-Click Action):** PM installs the single Forge app from Atlassian Marketplace, selects `"Initiative -> Epic -> Story"`, and clicks `"Visual Rollup: Sum Story Points + Auto-Schedule Gantt"`.
- **Shot 3 (10–15s — After):** Interactive Gantt timeline renders natively inside Jira Cloud with live progress bars, dependency lines, and a green status pill: `"Runs on Jira Standard • 1 App • Built on Atlassian Forge"`.

### Growth Loop Diagram & Bottleneck
- **Loop:** `[PM builds cross-project Gantt & hierarchy view in Jira] -> [Shares read-only timeline link or embeds Jira Dashboard gadget in sprint/exec reviews] -> [Other Jira project leads, stakeholders, and Atlassian Solution Partners see "Built with [App]" attribution] -> [Teams install via Atlassian Marketplace]`
- **Bottleneck:** Project timelines mostly circulate inside a single company's Jira tenant, limiting external cross-org `K > 0` exposure unless paired with client-shareable timeline links and Atlassian Solution Partner referrals.

### Primary Pull Channel + Free-Tool Wedge
- **Marketplace ASO Keywords:** `gantt chart`, `jira hierarchy`, `structure alternative`, `wbs gantt`, `jira plans alternative`, `forge gantt`.
- **Free-Tool Wedge:** **Jira Structure + Gantt vs. Premium Cost & Formula Translator** (`/tools/jira-gantt-calculator`) — enter Jira user tier to compare `Structure + Structure.Gantt` stacked billing vs. `Jira Premium` vs. single Forge app, and convert common Structure formula snippets into 1-click visual rollup rules.
- **Programmatic SEO & ORB Targets:** `/alternatives/structure-by-tempo-gantt`, `/alternatives/jira-plans-standard-tier`, `/guides/jira-rollup-without-formulas`. Launch on Atlassian Marketplace, Atlassian Community Forums, `r/jira`, and PM/Engineering Manager X (`#jira`, `#atlassian`).

### `<3 Min` Self-Serve Onboarding Path
1. **Click 1 (0:30):** Click `"Try it free"` on Atlassian Marketplace (1-click Forge install into Jira Cloud with zero external hosting).
2. **Click 2 (1:30):** Pick an existing Jira project or JQL filter and select a preset hierarchy (`Epic -> Story -> Sub-task`).
3. **Click 3 (2:30):** Toggle `"Visual Rollup (Progress / Story Points)"` to render live Gantt bars and rolled-up dates on real Jira issues.

- **Crowd Attention Score:** `8/10`
- **Pull Distribution Score:** `8/10`
- **Self-Serve Conversion Score:** `8/10`

---

## C13-CAND-06: WordPress Appointment & Booking Plugin Reliability & Support Decay

- **Wedge:** Reliable, zero-bloat WordPress appointment booking plugin with built-in international phone validation, clean uninstall, and all-in-one Stripe/PayPal pricing.

### 15-Second Silent Demo Script
- **Shot 1 (0–5s — Before):** Split screen of WordPress booking pain: a customer booking form rejects `+44 / +91` phone numbers (`"Invalid format"`), a paywall modal demands `"Stripe Add-on: $49/yr extra"`, and phpMyAdmin shows 18 orphaned `wp_*` tables left after plugin deletion.
- **Shot 2 (5–10s — 1-Click Action):** Site owner installs the plugin from WordPress.org, toggles `"Auto Country-Code Phone Input + All-In-One Stripe/PayPal"`, and drops in the Booking block.
- **Shot 3 (10–15s — After):** Customer selects a time slot, enters an international phone number with auto-flag validation, completes Stripe checkout in 10 seconds, and an admin toggle reads `"Clean Uninstall: 0 Orphaned Tables"`.

### Growth Loop Diagram & Bottleneck
- **Loop:** `[Service business embeds booking widget on WordPress site] -> [Every end-customer books an appointment & views confirmation/calendar page] -> [Subtle "Powered by [App]" widget footer on free/starter tier + WP agency referral link] -> [Freelancers, clinics, and local businesses booking slots click through and install]`
- **Bottleneck:** Every booked client is a potential SMB buyer, giving this the strongest external touchpoint among the WordPress candidates, though paid tiers typically allow white-labeling the `"Powered by"` footer.

### Primary Pull Channel + Free-Tool Wedge
- **Marketplace ASO Keywords:** `appointment booking`, `booking calendar`, `amelia alternative`, `bookly alternative`, `stripe appointment booking`, `wordpress scheduling`.
- **Free-Tool Wedge:** **WordPress Booking Add-On Cost & Orphaned Table Auditor** (`/tools/wp-booking-auditor`) — select an incumbent plugin (Amelia, Bookly, BookingPress) + required features (Stripe, PayPal, SMS, Zoom) to reveal true annual add-on cost and generate a safe SQL cleanup script for leftover `wp_*` tables.
- **Programmatic SEO & ORB Targets:** `/alternatives/amelia-booking-wordpress`, `/alternatives/bookly-addons-pricing`, `/guides/remove-orphaned-wordpress-booking-tables`. Launch on WordPress.org Plugin Directory, `r/WordPress`, WP Tavern / WP agency newsletters, and YouTube WP tutorials.

### `<3 Min` Self-Serve Onboarding Path
1. **Click 1 (0:30):** Click `"Install Now"` and `"Activate"` in WP Admin from the WordPress.org directory.
2. **Click 2 (1:30):** Enter service duration, working hours, and connect Stripe/PayPal in one unified setup card.
3. **Click 3 (2:30):** Insert the `[Booking]` Gutenberg block onto a page and submit a live test appointment with international phone validation.

- **Crowd Attention Score:** `7/10`
- **Pull Distribution Score:** `8/10`
- **Self-Serve Conversion Score:** `8/10`

---

## C13-CAND-10: Tempo Timesheets App-Access Lockout & JQL Worklog Breakage

- **Wedge:** Native Jira Cloud Forge timesheets & dated billing-rate app writing worklogs via `asUser` so `worklogAuthor` JQL queries work natively.

### 15-Second Silent Demo Script
- **Shot 1 (0–5s — Before):** Jira Issue Search runs `worklogAuthor = currentUser()` and returns `0 results`, while the worklog tab shows `"Logged by: Timesheets by Tempo"` (generic app user) alongside an `"App Access / API Token Expired"` error banner.
- **Shot 2 (5–10s — 1-Click Action):** Admin installs the Forge app (zero external database) and logs `2h` on a Jira issue using native `asUser` mode.
- **Shot 3 (10–15s — After):** `worklogAuthor = currentUser()` immediately returns the issue with the user's real Jira avatar, paired with a `"Dated Billing Rate: $150/hr"` timesheet export.

### Growth Loop Diagram & Bottleneck
- **Loop:** `[Team logs worklogs via native asUser Forge app] -> [PMs/Finance share Jira JQL dashboard gadgets or export dated billing-rate timesheets for clients] -> [External clients and neighboring Jira teams see working worklogAuthor JQL + rate breakdowns] -> [Org-wide expansion & Atlassian Marketplace installs]`
- **Bottleneck:** Internal timesheet logging has narrow external visibility; `K > 0` relies mainly on agency/consultancy client billing exports and Atlassian Community threads about broken `worklogAuthor` JQL.

### Primary Pull Channel + Free-Tool Wedge
- **Marketplace ASO Keywords:** `tempo timesheets alternative`, `jira time tracking`, `worklogauthor jql`, `jira billing rates`, `forge timesheets`.
- **Free-Tool Wedge:** **Jira `worklogAuthor` JQL & App-User Attribution Checker** (`/tools/jira-worklog-jql-checker`) — paste a JQL query or Jira worklog JSON snippet to detect generic app-user attribution (`Timesheets by Tempo`) and output native JQL-compatible reporting queries.
- **Programmatic SEO & ORB Targets:** `/alternatives/tempo-timesheets-jira-cloud`, `/guides/fix-worklogauthor-jql-tempo`, `/guides/jira-dated-billing-rates`. Launch on Atlassian Marketplace, Atlassian Community (`worklogAuthor` Q&A threads), and `r/jira`.

### `<3 Min` Self-Serve Onboarding Path
1. **Click 1 (0:30):** Click `"Try it free"` on Atlassian Marketplace (Forge native install with `asUser` scope).
2. **Click 2 (1:30):** Add a default team billing rate with an effective start date.
3. **Click 3 (2:30):** Log a `15m` test worklog on any Jira issue and run `worklogAuthor = currentUser()` in Jira Issue Search to verify immediate native attribution.

- **Crowd Attention Score:** `6/10`
- **Pull Distribution Score:** `8/10`
- **Self-Serve Conversion Score:** `9/10`

---

## C13-CAND-03: WPML WooCommerce Checkout Breakage & Database Bloat

- **Wedge:** Lightweight, zero-bloat WooCommerce multilingual & checkout-safe translation plugin with transparent annual MoR billing (no `icl_strings` table bloat or surprise auto-renewals).

### 15-Second Silent Demo Script
- **Shot 1 (0–5s — Before):** Split screen of WooCommerce multilingual pain: phpMyAdmin shows `wp_icl_strings` (`1,420,000 rows • 680 MB`), a translated WooCommerce checkout spins/errors out, and an email shows a surprise WPML auto-renewal charge.
- **Shot 2 (5–10s — 1-Click Action):** Merchant installs the plugin in WP Admin, clicks `"Import WPML Products (Zero icl_strings)"`, and toggles `"Checkout-Safe String Cache"`.
- **Shot 3 (10–15s — After):** Translated WooCommerce checkout completes in `<0.8s`, database row count stays flat (`0 icl_strings rows`), and billing status reads `"Transparent Annual MoR • Renewal Reminder On"`.

### Growth Loop Diagram & Bottleneck
- **Loop:** `[WooCommerce store launches multilingual storefront] -> [Shoppers & competing store owners / WP agencies inspect the fast translated checkout & language switcher] -> [Optional subtle "Translated with [App]" switcher attribution + WooCommerce agency partner referral] -> [Other WooCommerce merchants & agencies install via WordPress.org]`
- **Bottleneck:** High-converting ecommerce stores almost universally remove `"Powered by"` badges from checkout and language switchers, capping direct shopper-to-merchant `K > 0` virality unless paired with agency partner incentives.

### Primary Pull Channel + Free-Tool Wedge
- **Marketplace ASO Keywords:** `woocommerce multilingual`, `wpml alternative`, `lightweight translation`, `translate woocommerce`, `zero bloat translation`.
- **Free-Tool Wedge:** **WPML `icl_strings` Bloat & Renewal Cost Auditor** (`/tools/wpml-bloat-auditor`) — paste table row/MB counts or enter product/language counts to estimate orphaned `wp_icl_strings` query overhead and annual renewal savings.
- **Programmatic SEO & ORB Targets:** `/alternatives/wpml-woocommerce-bloat`, `/guides/fix-wp-icl-strings-database-bloat`, `/guides/migrate-wpml-to-lightweight-woocommerce`. Launch on WordPress.org Plugin Directory, `r/woocommerce`, `r/WordPress`, and WooCommerce agency communities.

### `<3 Min` Self-Serve Onboarding Path
1. **Click 1 (0:30):** Install & activate from WordPress.org Plugins directory.
2. **Click 2 (1:30):** Run `"Safe Store Scan"` to detect WooCommerce products, cart/checkout endpoints, and target languages without generating `icl_strings` rows.
3. **Click 3 (2:30):** Click `"Preview Translated Checkout"` in sandbox mode to verify payment gateway and shipping string rendering before switching live.

- **Crowd Attention Score:** `7/10`
- **Pull Distribution Score:** `8/10`
- **Self-Serve Conversion Score:** `7/10`

---

## C13-CAND-05: WordPress Multilingual Manual Duplication Friction (Polylang)

- **Wedge:** Block-theme (FSE) native WordPress multilingual plugin with automated page/template sync instead of manual page-by-page duplication.

### 15-Second Silent Demo Script
- **Shot 1 (0–5s — Before):** WordPress Site Editor (FSE) shows a builder manually copying blocks (`Shift+Alt+O -> Copy block`) across 4 language variants of a Header/Page template, with a broken Navigation Menu block in the secondary language header.
- **Shot 2 (5–10s — 1-Click Action):** Builder clicks `"Sync FSE Templates & Patterns"` in the Site Editor sidebar and checks `ES / FR / DE`.
- **Shot 3 (10–15s — After):** All 4 language templates update in 1 click with auto-mapped Navigation Menu blocks and a green `"Synced • 0 Manual Duplicates"` badge.

### Growth Loop Diagram & Bottleneck
- **Loop:** `[WP agency or block-theme builder ships an FSE multilingual site] -> [Client editors & theme developers inspect the Site Editor sync workflow] -> [Exported FSE Blueprint / Pattern pack attribution + WordPress.org listing] -> [Other FSE agencies & theme authors install the plugin]`
- **Bottleneck:** Template synchronization happens inside the private WP Site Editor rather than on public frontend pages, limiting organic viewer-to-signup virality to developer/agency word-of-mouth.

### Primary Pull Channel + Free-Tool Wedge
- **Marketplace ASO Keywords:** `fse multilingual`, `block theme translation`, `polylang alternative`, `wordpress site editor translate`, `sync block templates`.
- **Free-Tool Wedge:** **WordPress FSE Template Translation Readiness Checker** (`/tools/fse-translation-checker`) — paste a `theme.json` or block template HTML to flag hardcoded strings, unmapped Navigation blocks, and manual duplication count across target languages.
- **Programmatic SEO & ORB Targets:** `/alternatives/polylang-fse-block-themes`, `/guides/translate-wordpress-fse-templates-automatically`, `/guides/sync-navigation-blocks-multilingual-wordpress`. Launch on WordPress.org Plugin Directory, `r/WordPress`, WordPress FSE Slack channels, and block-theme YouTube tutorials.

### `<3 Min` Self-Serve Onboarding Path
1. **Click 1 (0:30):** Install & activate from WordPress.org Plugins directory.
2. **Click 2 (1:30):** Select target languages and click `"Scan FSE Templates & Template Parts"`.
3. **Click 3 (2:30):** Click `"Auto-Sync Header/Footer & Page Layout"` to preview synced language templates directly in the Site Editor.

- **Crowd Attention Score:** `7/10`
- **Pull Distribution Score:** `7/10`
- **Self-Serve Conversion Score:** `8/10`
