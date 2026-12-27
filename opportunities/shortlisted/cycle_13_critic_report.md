# Cycle 13 — Fatal Flaw Critic Report (`product-radar-fatal-flaw-critic`)

**Evaluation Date:** 2026-12-26  
**Scope:** Independent zero-sycophancy adversarial teardown of all 5 Cycle 13 shortlisted candidates (`C13-CAND-03`, `C13-CAND-05`, `C13-CAND-06`, `C13-CAND-09`, `C13-CAND-10`) using live `search_web` checks against incumbent pricing, Marketplace challengers, and platform API limits.

---

## Executive Summary

| Candidate ID | Concept | Verdict | Highest Severity | Primary Blocker / Key Risk |
| :--- | :--- | :--- | :---: | :--- |
| **C13-CAND-09** | Structure by Tempo / Gantt Charts Forge Alternative | **INVESTIGATE FURTHER (Pre-Code Validation Required)** | **P1** | `GanttBoard` ($1.36/user/mo Forge-native) & `Simple Gantt` ($0) already undercut `$2.40/user/mo`; must anchor strictly on visual cross-project Structure-style rollups without cryptic formulas. |
| **C13-CAND-10** | Tempo Timesheets Forge Alternative (`asUser` JQL) | **REJECT (P0)** | **P0** | **Clockwork Pro** ($1.30/user/mo) already writes native Jira worklogs with `worklogAuthor` JQL, billing rates & locked approvals at less than half of proposed `$3.00/user/mo`; Forge async tasks cannot use `asUser()`. |
| **C13-CAND-03** | WPML WooCommerce Checkout & Bloat Alternative | **REJECT (P0)** | **P0** | **Polylang for WooCommerce** (~€139/yr, native WP tables) & **TranslatePress** (€99/yr) already avoid `icl_strings` bloat; WPML already supports HPOS; live checkout migration support drag is prohibitive at `$89/yr`. |
| **C13-CAND-05** | Polylang FSE Block-Theme Auto-Sync Alternative | **REJECT (P0)** | **P0** | **TranslatePress** (€99/yr) & **Weglot** (€150+/yr) already eliminate manual page/template duplication across FSE themes; FSE-only TAM (`12%–18%` of WP) + 6-mo fix-once churn cliff. |
| **C13-CAND-06** | WordPress Appointment & Booking Plugin | **REJECT (P0)** | **P0** | **LatePoint** ($79/yr all-in, free Stripe/PayPal) & **FluentBooking** ($55–$79/yr all-in) already own the exact zero-bloat, all-in-one pricing slot; zero 10x wedge. |

---

## 1. C13-CAND-09 — Structure by Tempo / Gantt Charts Billing & Formula Friction

- **Verdict:** `INVESTIGATE FURTHER (Pre-Code Validation Required)`

### Graded Findings
- **[P1] Forge-Native Gantt Price Compression (`GanttBoard` & `Simple Gantt`):** Independent Marketplace checks show **GanttBoard** already ships as a Forge-native Gantt + Critical Path + Capacity app at **$1.36/user/mo** (11–100 users, free `<=10` users) ([GanttBoard](https://getganttboard.com/)), and **Simple Gantt** is **$0** on Atlassian Marketplace. Pitching `$2.40/user/mo` purely as "cheap Forge Gantt on Jira Standard" will lose on price unless the wedge is strictly **visual cross-project Structure-style rollups (sum story points, progress, status aggregations without cryptic `EXPR` formulas)**.
- **[P1] Atlassian Forge 25-Second Execution Timeout:** Standard Forge UI resolvers enforce a strict **25-second timeout** ([Atlassian Forge Docs](https://developer.atlassian.com/platform/forge/)). Rendering cross-project trees (`1,000+` issues) with recursive rollups and dependency auto-scheduling requires aggressive client-side graph computation and paginated Jira REST API batching.
- **[P1] Single-Tenant Distribution Ceiling:** Internal Jira roadmaps stay inside a single company tenant, limiting organic external `K > 0` spread unless paired with read-only stakeholder share links and Atlassian Solution Partner referrals.
- **[P2] Jira Cloud Premium Bundling Squeeze:** Teams already paying for Jira Premium (`~$15.56–$19.60/user/mo`) get native Plans (Advanced Roadmaps) ([Atlassian Jira Pricing](https://www.atlassian.com/software/jira/pricing)), restricting the addressable wedge to cost-sensitive Jira Standard orgs avoiding the `+$7–$10/seat/mo` upgrade.

### Strongest Single Argument Against Building This
`GanttBoard` already delivers Forge-native Gantt charts on Jira Standard at **$1.36/user/mo** (43% cheaper than `$2.40/user/mo`), so if Jira Standard PMs only want Gantt timelines rather than Structure's multi-level visual rollups, the price-and-Forge wedge is already occupied.

### Exact Falsification Test (7-Day Pre-Code)
Run a 7-day interactive Figma/Loom prototype + Jira Structure formula-translator landing page test targeting Jira Standard admins & PMs (`r/jira`, Atlassian Community). **Pass criteria:** `>=15` Jira Standard teams (`15+` seats) complete the Structure-to-visual-rollup flow and `>=5` commit to a paid `$2.00–$2.40/user/mo` beta waitlist specifically citing cross-project rollups over GanttBoard/native Timeline.

---

## 2. C13-CAND-10 — Tempo Timesheets App-Access Lockout & JQL Worklog Breakage

- **Verdict:** `REJECT (P0)`

### Graded Findings
- **[P0] Incumbent Challenger Already Solves Exact Wedge at Less Than Half the Price:** Independent verification confirms **Clockwork Pro** (by HeroCoders) on Atlassian Marketplace is **$1.30/user/mo** (50 users = `$65/mo`, free `<=10` users) ([Clockwork Pro](https://marketplace.atlassian.com/apps/1215444/clockwork-pro-for-jira-time-tracking-and-timesheets)), **already syncs 100% with Jira's native worklogs**, **already preserves `worklogAuthor` and `worklogDate` JQL**, and **already includes manual entry, one-click timers, cost & billing rates, manager approvals, locked billing periods, and payroll exports**. `C13-CAND-10`'s proposed `$3.00/user/mo` (`$150/mo` for 50 users) is **2.3x more expensive** than Clockwork Pro.
- **[P0] Atlassian Forge `asUser()` Async Architectural Trap:** Forge Async Events and background scheduled triggers **cannot call `api.asUser()`**—they are restricted to `api.asApp()` ([Atlassian Forge Docs](https://developer.atlassian.com/platform/forge/)). Any bulk worklog backfill or Tempo migration running in the background (`>25s` resolver limit) cannot write native worklogs attributed to individual users via `asUser()`.
- **[P1] High Tempo Switching Friction:** Teams already locked into Tempo Timesheets' external database must export and backfill historical worklogs, while teams who only want `worklogAuthor` JQL can switch to Clockwork Pro (`$1.30/user/mo`) or Clockwork Lite (`~$0.35–$0.40/user/mo`) today.

### Strongest Single Argument Against Building This
You are proposing to charge **$3.00/user/mo** for native `worklogAuthor` JQL + billing rates + locked approvals when **Clockwork Pro** already ships every one of those features natively on Atlassian Marketplace for **$1.30/user/mo**.

### Exact Falsification Test
N/A — P0 killed. Only revisit if `>=10` Clockwork Pro customers (`50+` seats) explicitly demonstrate a willingness to pay `2.3x` more (`$3.00/user/mo`) solely to avoid optional status-based auto-timers.

---

## 3. C13-CAND-03 — WPML WooCommerce Checkout Breakage & Database Bloat

- **Verdict:** `REJECT (P0)`

### Graded Findings
- **[P0] Already Solved by Layer 2 Incumbents (`Polylang for WooCommerce` & `TranslatePress`):** **Polylang** stores translations in native WordPress core post/taxonomy tables (zero `icl_strings` table bloat) and **Polylang for WooCommerce** (`~€139/yr`) already syncs products, variations, stock, and checkout ([Polylang](https://polylang.pro/)). **TranslatePress** (`€99/yr` flat, no word-count tax) also avoids `icl_strings` ([TranslatePress Pricing](https://translatepress.com/pricing/)). Meanwhile, **WPML** itself already supports WooCommerce HPOS and mitigates `icl_strings` latency with Redis/Memcached object caching ([WPML](https://wpml.org/purchase/)).
- **[P0] Prohibitive Support Drag vs. `$89/yr` ARPU:** Migrating live WooCommerce stores off WPML (`wp_icl_translations`, `wp_icl_strings`, `hreflang` slugs, multi-currency order meta, Subscriptions renewals) creates high-touch checkout breakage support tickets that cannot be profitably supported by a 1–2 dev team at `$89/yr` (`$7.42/mo`).
- **[P1] Static-Catalog Renewal Cliff:** WooCommerce stores with stable SKU catalogs frequently let annual translation plugin licenses expire once initial translation is complete.

### Strongest Single Argument Against Building This
Polylang for WooCommerce (`~€139/yr`) and TranslatePress (`€99/yr`) already deliver `icl_strings`-free WooCommerce translation; building a 1-click WPML checkout migrator at `$89/yr` invites mission-critical payment/order support tickets for `$7.42/mo` ARPU.

### Exact Falsification Test
N/A — P0 killed.

---

## 4. C13-CAND-05 — WordPress Multilingual Manual Duplication Friction (Polylang)

- **Verdict:** `REJECT (P0)`

### Graded Findings
- **[P0] Problem Already Solved by TranslatePress & Weglot:** Eliminating manual page and template duplication is **already solved** by **TranslatePress** (`€99/yr`, front-end DOM translation works across FSE headers/footers with zero page duplication) ([TranslatePress Pricing](https://translatepress.com/pricing/)) and **Weglot** (`€150+/yr`, zero structural sync required) ([Weglot Pricing](https://www.weglot.com/pricing)). Even **Polylang Pro** (`€99/yr`) already supports FSE Site Editor template-part translation.
- **[P0] Narrow FSE TAM (`12%–18%`) + Fix-Once Churn Cliff:** Restricting the wedge to FSE block themes shrinks Year-1 SOM to `$37.4K–$74.8K ARR` (`~$3K–$6K/mo`) at `$79/yr` (`$6.58/mo`), with high 6–12 month churn once brochure site templates are synced.

### Strongest Single Argument Against Building This
TranslatePress (`€99/yr`) already eliminates page and template duplication for FSE *and* classic themes alike, leaving no standalone market for an FSE-only Polylang clone at `$79/yr`.

### Exact Falsification Test
N/A — P0 killed.

---

## 5. C13-CAND-06 — WordPress Appointment & Booking Plugin Reliability & Support Decay

- **Verdict:** `REJECT (P0)`

### Graded Findings
- **[P0] Zero 10x Wedge — LatePoint & FluentBooking Already Own This Exact Slot:** **LatePoint** (`$79/yr` all-in; free tier even includes Stripe/PayPal/Razorpay for 1 agent) ([LatePoint](https://latepoint.com/)) and **FluentBooking** (`$55–$79/yr` all-in, built by WPManageNinja) ([FluentBooking](https://fluentbooking.com/)) already deliver modern, zero-bloat WordPress booking with all-in-one pricing—directly invalidating the Bookly/Amelia add-on fatigue wedge.
- **[P0] Brutally Saturated Marketplace + Table-Stakes Features:** International phone validation (`libphonenumber`) and clean table uninstall are minor polish, not a 10x wedge against LatePoint, FluentBooking, Simply Schedule Appointments ([SSA Pricing](https://simplyscheduleappointments.com/pricing/)), and Cal.com/Calendly.

### Strongest Single Argument Against Building This
LatePoint (`$79/yr` all-in) and FluentBooking (`$55–$79/yr` all-in) already solved Bookly's add-on tax and Amelia's bloat with modern UIs; launching another WordPress booking plugin with better phone validation is a textbook "slightly cleaner UI" commodity.

### Exact Falsification Test
N/A — P0 killed.
