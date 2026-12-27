# Cycle 13 — Competitor & Wedge Dossier (`product-radar-competitor-wedge`)

**Evaluation Date:** 2026-12-26  
**Scope:** 3-layer competitive existence check (Layer 1 Direct Paid, Layer 2 Ecosystem Plugins/Extensions, Layer 3 Free Defaults/Human Workarounds) + 10x Wedge Verification across 5 Cycle 13 candidates.

---

## Summary Scorecard

| Candidate ID | Candidate Name | Primary Wedge Axis | Wedge Score | Confidence | Verdict |
| :--- | :--- | :--- | :---: | :---: | :--- |
| **C13-CAND-09** | Structure by Tempo / Gantt Charts Billing & Formula Friction | 1/5th Price + 10x Speed (Visual Rollups vs. Cryptic Formulas) | **8.0 / 10** | High | **Advance** — Strong Forge + Jira Standard unbundling wedge |
| **C13-CAND-10** | Tempo Timesheets App-Access Lockout & JQL Worklog Breakage | Newly Unlocked (`asUser` Forge API) + 1/4th Price vs. Tempo | **7.5 / 10** | High | **Advance** — Clear architectural break in Tempo; differentiate vs. Clockwork Pro |
| **C13-CAND-03** | WPML WooCommerce Checkout Breakage & Database Bloat | HPOS-Native Checkout Isolation + Transparent MoR Billing | **5.5 / 10** | Medium-High | **Hold / Narrow** — Polylang for WooCommerce & TranslatePress already avoid `icl_strings` |
| **C13-CAND-05** | WordPress Multilingual Manual Duplication Friction (Polylang) | FSE Block-Theme Auto-Sync (Zero Manual Page Duplication) | **5.0 / 10** | High | **Hold / Narrow** — TranslatePress & Weglot already eliminate page duplication |
| **C13-CAND-06** | WordPress Appointment & Booking Plugin Reliability & Support Decay | Clean Uninstall + All-in-One Pricing + Intl Phone Validation | **3.5 / 10** | High | **Kill / Reject** — "Cleaner UI/reliability"; LatePoint & FluentBooking already fill this exact slot |

---

## 1. C13-CAND-03 — WPML WooCommerce Checkout Breakage & Database Bloat

### 3-Layer Competitor Matrix

| Competitor | Layer | Live Pricing | Verified Weakness (1–3★ / Docs) | Source URL |
| :--- | :--- | :--- | :--- | :--- |
| **Weglot** | Layer 1 (Direct Paid SaaS) | €15/mo (€150/yr, 10k words, 1 lang) to €699/mo (€6,990/yr, 5M words); Business €290/yr (50k words, 3 langs) | Word-count & language-count SaaS tax scales steeply for large WooCommerce catalogs; proxy-hosted translations | [Weglot Pricing](https://www.weglot.com/pricing) |
| **TranslatePress** | Layer 1/2 (Paid Plugin + AI Quota) | Free (1 lang, manual); Personal €99/yr (1 site, 50k AI words); Business €199/yr (3 sites); Developer €349/yr (unlimited) | Visual string-by-string editing is tedious for huge SKU catalogs; higher tiers required for translator roles | [TranslatePress Pricing](https://translatepress.com/pricing/) |
| **MultilingualPress** | Layer 1/2 (Multisite Architecture) | Starter €149/yr (2 langs); Pro €499/yr (6 langs); Advanced €899/yr (12 langs); Enterprise €1,499/yr | Requires WordPress Multisite network setup; overkill and high migration friction for single-site WooCommerce stores | [MultilingualPress](https://multilingualpress.org/) |
| **WPML** | Layer 2 (Ecosystem Incumbent) | Blog €39/yr; CMS €99/yr (3 sites, WooCommerce); Agency €199/yr + AI PAYG (€0.40–€3.00 / 1k words) | `wp_icl_strings` / `wp_icl_translations` table bloat slows WooCommerce checkouts & Action Scheduler renewals; surprise auto-renewal billing complaints | [WPML Pricing](https://wpml.org/purchase/) / [WP.org Topic](https://wordpress.org/support/topic/speed-performance-issues-database-bloat-limited-support) |
| **Polylang + Polylang for WooCommerce** | Layer 2 (Ecosystem Plugin) | Core Free; Polylang Pro €99/yr (1 site); Business/WooCommerce Pack ~€139/yr (1 site) | Free version breaks WooCommerce cart sync & checkout; minor WP/Woo updates can break slug routing; rigid refund policy complaints | [Polylang](https://polylang.pro/) / [WP.org Reviews](https://wordpress.org/support/plugin/polylang/reviews/) |
| **Bogo / Falang / Multisite + Fiverr** | Layer 3 (Free Defaults & Workarounds) | $0 (Bogo, Polylang Free) or $15–$50 Fiverr setup/cleanup gigs | Bogo lacks WooCommerce support; Polylang Free breaks checkout flows; manual `wp_icl_strings` pruning + Redis object caching needed to bandage WPML | [WP.org Bogo](https://wordpress.org/plugins/bogo/) |

### Exact 10x Wedge Statement
An HPOS-native WooCommerce multilingual plugin that **completely bypasses `icl_strings`-style runtime database lookups on checkout and Action Scheduler renewal hooks**, paired with a 1-click WPML-to-native-taxonomy migrator and transparent MoR billing (zero surprise auto-renewals).

### Switching Trigger & Switching Cost
- **Switching Trigger:** WooCommerce store owners hit checkout timeouts, failed WooCommerce Subscriptions auto-renewals, or database bloat (`wp_icl_strings` growing to millions of rows) after enabling WPML String Translation, or get hit by an unexpected WPML annual auto-renewal charge.
- **Switching Cost:** High today without tooling—WPML stores language relationships in proprietary `icl_*` tables, so uninstalling it orphans translated products/orders. A zero-friction **1-click WPML `icl_*` importer** that maps existing product/order translations into native WooCommerce/WP taxonomy tables and preserves `hreflang` URLs is mandatory to unlock switching.

### Wedge Score: `5.5 / 10` — Evidence Confidence: **Medium-High**
*Rationale:* The WPML `icl_strings` bloat and auto-renewal pain is 100% real and well-documented, **but** Polylang for WooCommerce (~€139/yr) and TranslatePress (€99/yr) already exist as lighter alternatives without `icl_strings` bloat. Without a **10x** hook (such as a 1-click WPML migrator + guaranteed sub-50ms checkout isolation), this risks being "Polylang with nicer billing."

---

## 2. C13-CAND-05 — WordPress Multilingual Manual Duplication Friction (Polylang)

### 3-Layer Competitor Matrix

| Competitor | Layer | Live Pricing | Verified Weakness (1–3★ / Docs) | Source URL |
| :--- | :--- | :--- | :--- | :--- |
| **Weglot** | Layer 1 (Direct Paid SaaS) | €15/mo (€150/yr) to €699/mo (€6,990/yr) | High recurring word-count tax; external SaaS proxy dependency; not native to WordPress Site Editor | [Weglot Pricing](https://www.weglot.com/pricing) |
| **TranslatePress** | Layer 1/2 (Visual Plugin) | Free (1 lang); Personal €99/yr; Business €199/yr; Developer €349/yr | Avoids page duplication, but requires manual front-end clicking per string or paid AI quotas | [TranslatePress Pricing](https://translatepress.com/pricing/) |
| **Polylang / Polylang Pro** | Layer 2 (Ecosystem Incumbent) | Core Free; Pro €99/yr (1 site) | Duplication strategy forces separate posts, pages, and FSE template parts per language; Site Editor clutter with 4+ languages; free tier paywalls Woo/REST/slugs | [Polylang](https://polylang.pro/) / [WP.org Topic](https://wordpress.org/support/topic/painful-avoid-at-all-costs) |
| **WPML** | Layer 2 (Ecosystem Incumbent) | €39 / €99 / €199 / yr + AI word PAYG | Heavy admin UI and `icl_strings` database overhead | [WPML](https://wpml.org/purchase/) |
| **Bogo / Manual Site Editor Duplication / WP Phase 4** | Layer 3 (Free Defaults & Workarounds) | $0 (native Block Editor copy-paste / Bogo) | WordPress Core Phase 4 (Multilingual) remains long-term roadmap with no native data model; manual duplication breaks layout parity whenever templates change | [WP Roadmap](https://wordpress.org/about/roadmap/) |

### Exact 10x Wedge Statement
A Full Site Editing (FSE) block-theme native multilingual plugin that **syncs `theme.json`, block template parts, and Navigation blocks automatically across languages**—eliminating both Polylang's manual page-by-page duplication and Weglot's €150–€6,990/yr word-count SaaS tax.

### Switching Trigger & Switching Cost
- **Switching Trigger:** Agencies and site builders adopting WordPress Block Themes (FSE) discover that Polylang forces them to duplicate headers, footers, navigation menus, and pages for every language, causing layout drift whenever a block template is updated.
- **Switching Cost:** Moderate—exporting Polylang term-relationship mappings into block-attribute or post-meta language bindings is straightforward for sites with `<500` pages, but agencies already standardize on TranslatePress (€99/yr) or Weglot (€150+/yr) when they want to avoid duplication.

### Wedge Score: `5.0 / 10` — Evidence Confidence: **High**
*Rationale:* Eliminating manual page duplication is **already solved** by Layer 1/2 incumbents (TranslatePress and Weglot). The only unserved slice is **FSE-native template-part / Navigation-block sync at flat plugin pricing**, which is a narrow feature wedge rather than a clear 10x standalone product.

---

## 3. C13-CAND-06 — WordPress Appointment & Booking Plugin Reliability & Support Decay

### 3-Layer Competitor Matrix

| Competitor | Layer | Live Pricing | Verified Weakness (1–3★ / Docs) | Source URL |
| :--- | :--- | :--- | :--- | :--- |
| **Calendly** | Layer 1 (Direct Paid SaaS) | Free (1 event); Standard $10/seat/mo annual; Teams $16/seat/mo annual | Per-seat SaaS tax scales linearly with staff; external iframe breaks native WP checkout/branding | [Calendly Pricing](https://calendly.com/pricing) |
| **Acuity Scheduling** | Layer 1 (Direct Paid SaaS) | Starter $16/mo (1 cal); Standard $27/mo (6 cals); Premium $55/mo (36 cals) | Strictly gated by calendar/staff count; no free tier | [Acuity Pricing](https://acuityscheduling.com/) |
| **Cal.com** | Layer 1 (Open-Source SaaS) | Free (1 user); Teams $12/user/mo annual; Orgs $28/user/mo annual | Per-user fee for team routing/round-robin; metered AI/SMS credits | [Cal.com Pricing](https://cal.com/pricing) |
| **Bookly** | Layer 2 (Ecosystem Incumbent) | Free (1 staff, 5 services); Pro $39–$99/yr; Business $69–$129/yr; Ultimate $159–$199/yr + paid add-ons | Nickel-and-dimed add-on ecosystem (Stripe/PayPal gated); slow/canned support asking for admin logins; orphan DB tables | [WP.org Reviews](https://wordpress.org/support/plugin/bookly-responsive-appointment-booking-tool/reviews/) |
| **Amelia** | Layer 2 (Ecosystem Incumbent) | Free; Starter ~$49/yr; Standard ~$89–$99/yr; Pro ~$199–$285/yr (LTD $269–$649) | Heavy codebase; major updates frequently break front-end booking widgets; 4–7 day support delays reported | [WP.org Reviews](https://wordpress.org/support/plugin/ameliabooking/reviews/) |
| **LatePoint / FluentBooking** | Layer 2 (Modern Ecosystem Challengers) | **LatePoint:** $79/yr or $199 LTD (all features included). **FluentBooking:** $55–$79/yr or $199 LTD | Minor cache/REST modal conflicts (LatePoint); newer ecosystems than Bookly/Amelia | [LatePoint](https://latepoint.com/) / [FluentBooking](https://fluentbooking.com/) |
| **Simply Schedule Appointments (SSA)** | Layer 2 (Ecosystem Plugin) | Free (no payments); Plus $99/yr; Pro $199/yr (Stripe/PayPal); Business $399/yr | No lifetime option; Stripe/PayPal gated to $199/yr tier | [SSA Pricing](https://simplyscheduleappointments.com/pricing/) |
| **WPForms / CF7 + Google Calendar / Fiverr** | Layer 3 (Free Defaults & Workarounds) | $0 (free form + Calendly embed) or $15–$50 Fiverr setup | No real-time two-way slot locking or native WooCommerce/Stripe appointment deposits | [WP.org](https://wordpress.org/plugins/) |

### Exact 10x Wedge Statement
A zero-bloat WordPress booking plugin with built-in international phone validation, clean database uninstall, and all-in-one Stripe/PayPal pricing—**however, this fails the 10x Wedge Rule because LatePoint ($79/yr) and FluentBooking ($55–$79/yr) already deliver all-in-one modern UIs without Bookly's add-on tax.**

### Switching Trigger & Switching Cost
- **Switching Trigger:** Bookly users hit add-on paywalls or broken updates/DB clutter and look for an all-in-one replacement.
- **Switching Cost:** Low-to-moderate (rebuilding services/staff schedules), **but** switching traffic already flows directly to **LatePoint**, **FluentBooking**, or **Cal.com** embeds.

### Wedge Score: `3.5 / 10` — Evidence Confidence: **High**
*Rationale:* Rejected per Wedge Verification Rules ("same app with slightly cleaner UI / better reliability"). International phone validation and clean uninstall are table-stakes polish, not a 10x wedge against LatePoint ($79/yr all-in) or FluentBooking ($55–$79/yr).

---

## 4. C13-CAND-09 — Structure by Tempo / Gantt Charts Billing & Formula Friction

### 3-Layer Competitor Matrix

| Competitor | Layer | Live Pricing | Verified Weakness (1–3★ / Docs) | Source URL |
| :--- | :--- | :--- | :--- | :--- |
| **Jira Cloud Premium (Plans / Advanced Roadmaps)** | Layer 1 (Native Atlassian Upgrade) | ~$19.60/user/mo (monthly) or ~17% less annually (entire Jira instance) | Forces whole-instance upgrade from Jira Standard just to get cross-project hierarchy & capacity planning | [Atlassian Jira Pricing](https://www.atlassian.com/software/jira/pricing) |
| **Structure by Tempo** | Layer 2 (Marketplace Incumbent) | **Standard:** $10.00/user/mo; **Advanced (Gantt):** $20.01/user/mo (all Jira users) | Steep learning curve (cryptic formulas, generators, transformers); high instance-wide seat cost ($20/user/mo for Gantt); Cloud vs. DC feature parity complaints | [Atlassian Marketplace](https://marketplace.atlassian.com/apps/1210617) / [Gantt](https://marketplace.atlassian.com/apps/1217809/com.almworks.structure.gantt) |
| **BigPicture (Appfire)** | Layer 2 (Marketplace Incumbent) | Tiered per-user across entire Jira instance (5–10% recent price hike; thousands/yr at 50–100+ users) | Overwhelming setup ("Boxes", custom field sync); dense/outdated docs; performance lag on large backlogs; bill shock for inactive users | [Atlassian Marketplace](https://marketplace.atlassian.com/apps/1212259) |
| **WBS Gantt-Chart (Ricksoft)** | Layer 2 (Marketplace Incumbent) | Free ≤10 users; tiered per-user for 11+ users across entire Jira instance | Heavy MS Project-style UI (3.5★ avg); high admin config overhead; lags on massive issue sets | [Atlassian Marketplace](https://marketplace.atlassian.com/apps/1211338) |
| **Jira Standard Timeline + Excel/Sheets + Upwork** | Layer 3 (Free Defaults & Workarounds) | $0 (native Timeline / CSV export) or $50+ Upwork Jira consultant | Native Timeline lacks multi-project rollups & dependencies; CSV/Excel exports go stale immediately | [Jira Standard](https://www.atlassian.com/software/jira) |

### Exact 10x Wedge Statement
A native **Jira Cloud Forge** hierarchy and Gantt app for **Jira Standard** teams that replaces Structure's cryptic formula language with **visual 1-click date/rollup builders at ~1/4th the price ($4–$5/user/mo vs. Structure Advanced's $20.01/user/mo or Jira Premium's ~$19.60/user/mo)**.

### Switching Trigger & Switching Cost
- **Switching Trigger:** Engineering/PMO leads on Jira Standard hit the wall of native Timeline's lack of cross-project hierarchy, or balk at paying **$20.01/user/mo** for Structure Advanced / **$19.60/user/mo** for Jira Premium across 50–200 seats when only PMs need rollups and Gantt dependencies.
- **Switching Cost:** Low if built on **Atlassian Forge** reading native Jira parent/link/date fields directly—teams get instant hierarchy & Gantt rendering in `<3 minutes` without migrating data or configuring BigPicture "Boxes."

### Wedge Score: `8.0 / 10` — Evidence Confidence: **High**
*Rationale:* Hits **two 10x axes simultaneously**: (1) **1/4th–1/5th price** vs. Structure Advanced ($20.01/user/mo) and Jira Premium (~$19.60/user/mo), and (2) **10x Speed / Zero-Glue** (visual rollup builders vs. Structure's formula syntax and BigPicture's multi-week configuration).

---

## 5. C13-CAND-10 — Tempo Timesheets App-Access Lockout & JQL Worklog Breakage

### 3-Layer Competitor Matrix

| Competitor | Layer | Live Pricing | Verified Weakness (1–3★ / Docs) | Source URL |
| :--- | :--- | :--- | :--- | :--- |
| **Everhour** | Layer 1 (External SaaS + Jira Sync) | Free ≤5 users (no Jira); Team $8.50/user/mo annual ($10/mo monthly, min 5 seats) | External SaaS UI outside Jira; separate billing & user management | [Everhour Pricing](https://everhour.com/pricing) |
| **Toggl Track + Jira Connector** | Layer 1 (External SaaS + Connector) | Toggl Premium **$16/user/mo** annual (required for Jira) + Appfire connector (~$578/yr for 25 users, ~$1,155/yr for 50 users) | Requires $16/user/mo Premium tier just to unlock Jira sync; double-subscription overhead | [Toggl Pricing](https://toggl.com/track/pricing/) |
| **Tempo Timesheets** | Layer 2 (Marketplace Incumbent) | $10/mo (≤10 users); **~$5.99/user/mo** (11–100 users, recent 10–15% price hike; all Jira users) | **Anonymizes synced Jira worklogs** as *"Timesheets by Tempo"*, breaking `worklogAuthor = currentUser()` JQL; external data lock-in; strict instance-wide seat tax | [Atlassian Marketplace](https://marketplace.atlassian.com/apps/6572/is.origo.jira.tempo-plugin?tab=reviews) / [Tempo Docs](https://help.tempo.io/) |
| **Clockwork Pro (HeroCoders)** | Layer 2 (Marketplace Challenger) | Free ≤10 users; **~$1.30/user/mo** at 50-user tier (all Jira users) | Syncs native worklogs, but auto-timers triggered by "In Progress" status cause inflated/dirty logs if devs forget status hygiene | [Atlassian Marketplace](https://marketplace.atlassian.com/apps/1219129) |
| **Jira Native Time Tracking + CSV/Excel** | Layer 3 (Free Defaults & Workarounds) | $0 (native) or $25–$50 Fiverr JQL/export script | No timesheet grid, no approval locking, and no dated billing rates for invoicing | [Atlassian Support](https://support.atlassian.com/) |

### Exact 10x Wedge Statement
A native **Jira Cloud Forge** timesheets and dated billing-rate app that writes every entry via `asUser()` directly into Jira's native worklog table—**preserving `worklogAuthor` JQL queries and dashboard gadgets natively while costing ~1/3rd–1/4th of Tempo Timesheets ($1.50–$2.00/user/mo vs. ~$5.99/user/mo)**.

### Switching Trigger & Switching Cost
- **Switching Trigger:** Jira admins and finance leads discover that Tempo's cloud architecture anonymizes worklog authors as *"Timesheets by Tempo"*, breaking native `worklogAuthor` JQL filters and Jira dashboard gadgets—or face Tempo's 10–15% price hike across their entire Jira instance.
- **Switching Cost:** Moderate when migrating *out* of Tempo (requires Tempo API export to backfill native Jira worklogs), **zero** for teams currently on native Jira Time Tracking or Clockwork Pro since native Jira worklogs are already stored in Jira's core database.

### Wedge Score: `7.5 / 10` — Evidence Confidence: **High**
*Rationale:* Tempo's `worklogAuthor` JQL breakage is a verified architectural flaw caused by its external Connect middleware, and its ~$5.99/user/mo pricing leaves wide room for a Forge `asUser()` challenger. **Key caveat:** Clockwork Pro (~$1.30/user/mo) already writes native Jira worklogs, so positioning must anchor specifically on **explicit manual/grid logging + dated billing rates + locked approval periods without fragile auto-timers**.
