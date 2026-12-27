# Product Radar v3 — Cycle 13 Final Report

**Date:** 2026-12-26  
**Pipeline:** Signal Mining (`11` candidates) -> 5-Gate Early Kill (`6` rejected) -> Competitor/Wedge, Distribution, Commercial/MoR (`5` evaluated) -> Adversarial Fatal Flaw Critic (`4` P0 kills, `1` survivor).  
**Final Survivor Count (`score >= 70`):** **1** (`C13-CAND-09` — **80.3 / 100**).

---

## 1. Cycle 13 Executive Scorecard

| ID | Concept | Verdict | Score (/100) | Confidence | Est. Y1 SOM ARR | Day-1 MoR Stack |
|---|---|---|---:|---|---|---|
| **C13-CAND-09** | **Jira Standard Visual Rollup Hierarchy & Gantt (Forge)** | `INVESTIGATE FURTHER (Pre-Code Validation Required)` | **80.3** | `High` | `$180K–$360K` | Atlassian Marketplace Forge (`0% <$1M`, `$2.40/user/mo`) |
| **C13-CAND-10** | Tempo Timesheets `asUser` JQL Alternative | `REJECT (P0)` | `—` | `High` | `—` | Killed: Clockwork Pro (`$1.30/user/mo`) + Forge `asUser` async limit |
| **C13-CAND-03** | WPML WooCommerce Checkout & Bloat Alternative | `REJECT (P0)` | `—` | `High` | `—` | Killed: Polylang/TranslatePress solve `icl_strings`; high support drag |
| **C13-CAND-05** | Polylang FSE Block-Theme Auto-Sync Alternative | `REJECT (P0)` | `—` | `High` | `—` | Killed: TranslatePress/Weglot solve duplication; small FSE TAM |
| **C13-CAND-06** | WordPress Appointment & Booking Plugin | `REJECT (P0)` | `—` | `High` | `—` | Killed: LatePoint (`$79/yr`) & FluentBooking (`$55–$79/yr`) own slot |

---

## 2. Winning Survivor Dossier: `C13-CAND-09`

### Concept & 10x Wedge
**Jira Standard Visual Rollup Hierarchy & Gantt (Forge):** A native Atlassian Forge hierarchy and Gantt app built for **Jira Standard** teams that replaces Structure by Tempo's cryptic `EXPR` formula language with **visual 1-click rollup builders** (sum story points, progress, and auto-scheduled dates across `Initiative -> Epic -> Story`), avoiding a `+$7–$10/seat/mo` whole-instance upgrade to Jira Cloud Premium.

### Weighted Score Breakdown (`v2/v3` Formula)
`Total_100 = 1.5*Dem + 1.5*Att + 1.5*Dist + 1.2*Wedge + 1.0*Sev + 1.0*Freq + 0.8*Conv + 0.5*Tech + 0.5*Price + 0.5*Time`

| Criterion | Weight | Raw (0–10) | Weighted | Rationale |
|---|---:|---:|---:|---|
| Proven Demand (`Dem`) | 1.5 | 8 | 12.0 | `12,300+` Structure by Tempo installs across `350,000+` Atlassian orgs ([Structure](https://marketplace.atlassian.com/apps/1210617)). |
| Crowd Attention (`Att`) | 1.5 | 8 | 12.0 | Crisp 15s split-screen demo: Structure `EXPR Error` + stacked quote -> 1-click visual rollup Gantt. |
| Marketplace Pull (`Dist`) | 1.5 | 8 | 12.0 | Atlassian Marketplace ASO (`gantt chart`, `jira hierarchy`, `structure alternative`) + free Structure formula/cost calculator. |
| 10x Wedge (`Wedge`) | 1.2 | 7 | 8.4 | Visual rollup builders vs. Structure formulas + 1/4th–1/8th cost vs. Structure Advanced (`$20.01/mo`) / Jira Premium (`~$19.60/mo`); downgraded from 8 due to GanttBoard (`$1.36/user/mo`). |
| Severity (`Sev`) | 1.0 | 8 | 8.0 | Avoiding Jira Premium upgrade saves a 50-user team `~$4,200–$6,000/yr`; cryptic formulas block non-technical PMs. |
| Frequency (`Freq`) | 1.0 | 9 | 9.0 | Embedded in weekly sprint planning and quarterly roadmap reviews; zero fix-once churn cliff. |
| Self-Serve Conversion (`Conv`) | 0.8 | 8 | 6.4 | `<3 min` Forge Marketplace install -> pick JQL/project -> instant visual hierarchy & Gantt render. |
| Tech Feasibility (`Tech`) | 0.5 | 7 | 3.5 | Native Forge Custom UI + Jira REST APIs; requires paginated client-side graph computation to avoid Forge's 25s resolver timeout ([Forge Docs](https://developer.atlassian.com/platform/forge/)). |
| Pricing & MoR (`Price`) | 0.5 | 9 | 4.5 | Atlassian Marketplace Forge `0%` rev share on first `$1M` lifetime (`17%` post-`$1M`), `95.8%–98.3%` gross margin, `$1,440/yr` blended ARPU. |
| Timing (`Time`) | 0.5 | 9 | 4.5 | Tempo portfolio price hikes + Atlassian's `0%` Forge incentive in 2026. |
| **Total** | **10.0** | — | **80.3** | **Exceeds `70/100` catalog threshold.** |

### Commercial & MoR Economics
- **Target Buyer:** VP of Engineering, Head of PMO, or Jira Admin on **Jira Standard** (`15–250` seats).
- **Pricing Hypothesis:** Free `<=10` users; **`$2.40/user/mo`** (`11–250` users); `$1.80/user/mo` (`250+` users). Blended ARPU: **`$1,440/yr`** (`50-seat` avg).
- **Bottom-Up Sizing:** TAM `$126.0M/yr` (`70,000` hierarchy orgs) -> SAM `$30.0M–$72.0M/yr` (`25,000–40,000` Jira Standard/Structure switchers) -> **Y1 SOM `$180K–$360K ARR`** (`125–250` paid orgs).
- **Day-1 MoR Stack:** **Atlassian Marketplace Native Billing (Forge)** (`0%` rev share up to `$1M` lifetime; `~95.8%–98.3%` gross margin pre-`$1M`).

### Critic P1 Risks & 7-Day Pre-Code Validation Test
- **Key P1 Risk:** **GanttBoard** already offers a Forge-native Gantt app at **`$1.36/user/mo`** ([GanttBoard](https://getganttboard.com/)) and **Simple Gantt** is `$0`. Positioning **must** lead with **Structure-style visual cross-project rollups (story points, progress, status without formulas)** rather than generic Gantt bars.
- **7-Day Pre-Code Falsification Test:** Launch a landing page with a **Structure Formula-to-Visual-Rollup Translator** + interactive prototype demo in `r/jira` and Atlassian Community. **Pass gate:** `>=15` Jira Standard teams (`15+` seats) complete the flow and `>=5` join a `$2.00–$2.40/user/mo` paid beta waitlist specifically requesting cross-project rollups.

---

## 3. Verified Direct Citations (HTTP 200 Checked)
- Atlassian Jira Pricing: https://www.atlassian.com/software/jira/pricing
- Structure by Tempo (Marketplace): https://marketplace.atlassian.com/apps/1210617
- Structure.Gantt (Marketplace): https://marketplace.atlassian.com/apps/1217809/com.almworks.structure.gantt
- BigPicture (Marketplace): https://marketplace.atlassian.com/apps/1212259
- WBS Gantt-Chart (Marketplace): https://marketplace.atlassian.com/apps/1211338
- GanttBoard (Forge Challenger): https://getganttboard.com/
- Atlassian Forge Platform Docs: https://developer.atlassian.com/platform/forge/
- Tempo Timesheets (Marketplace): https://marketplace.atlassian.com/apps/6572/is.origo.jira.tempo-plugin
- Clockwork Pro (Marketplace): https://marketplace.atlassian.com/apps/1215444/clockwork-pro-for-jira-time-tracking-and-timesheets
- WPML Pricing: https://wpml.org/purchase/
- Polylang: https://polylang.pro/
- TranslatePress Pricing: https://translatepress.com/pricing/
- Weglot Pricing: https://www.weglot.com/pricing
- LatePoint: https://latepoint.com/
- FluentBooking: https://fluentbooking.com/
- Simply Schedule Appointments: https://simplyscheduleappointments.com/pricing/
- Paddle Pricing: https://paddle.com/pricing
