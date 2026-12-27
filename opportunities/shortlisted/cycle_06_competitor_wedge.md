# Cycle 06 — Competitor & 10x Wedge Analysis

**Date:** 2026-12-26  
**Analyst Role:** `product-radar-competitor-wedge`  
**Scope:** 3-Layer Competitive Existence Check & 10x Switching Wedge Verification for `C6-CAND-01`, `C6-CAND-05`, `C6-CAND-06`, and `C6-CAND-08`.

---

## Executive Comparison & Wedge Ranking

| Rank | Candidate ID | Name | Primary 10x Axis | Wedge Score | Confidence | Verdict |
| :--- | :--- | :--- | :--- | :---: | :---: | :--- |
| **1** | `C6-CAND-08` | Jira Forge Timesheet & Clean Export | **Newly Unlocked Capability + Privacy** (Aug 2026 native report retirement + Forge-native data residency) | **8.5 / 10** | High | Strongest structural wedge: hard platform deadline + clean CSV/Excel + zero tracking. |
| **2** | `C6-CAND-01` | Vimeo Studio Refugee Video Hosting | **1/5th Price / Zero Seat-Tax + 10x Speed** ($400/mo forced Studio migration vs. flat-rate + 1-click API import) | **8.0 / 10** | High | Acute pricing rug-pull ($4,800/yr upfront); crowded mid-tier (Gumlet, Bunny), so 1-click Vimeo API + embed-link preservation is the decisive moat. |
| **3** | `C6-CAND-06` | Flat-Rate BYO-Stripe Agency Time & Invoicing | **1/5th Price / Zero Client-Cap** (Escaping FreshBooks client caps & Harvest Flex/seat creep) | **6.5 / 10** | Medium-High | Real pain, but Layer 1/3 competition is brutal (Clockify, Invoice Ninja, Kimai, Wave). Must narrow to agency retainer/budgeting + Harvest/FreshBooks import. |
| **4** | `C6-CAND-05` | Lightweight Gutenberg Quiz/Survey Plugin | **1/5th Price / Unbundling** (Replacing QSM $249/yr & Kadence $350+/yr bundles) | **5.5 / 10** | Medium | Weakest 10x wedge: Fluent Forms Pro ($79/yr) and free Forminator already deliver fast Gutenberg quizzes/surveys without suite lock-in. |

---

## 1. C6-CAND-01 — PE-Acquired SaaS Renewal Price-Hike & Legacy-Plan Extinction (Vimeo Studio / Bending Spoons)

### 3-Layer Competitor Matrix

| Name | Layer | Live Pricing | Verified Weakness | Source URL |
| :--- | :--- | :--- | :--- | :--- |
| **Vimeo (Bending Spoons)** | Layer 1 (Incumbent) | Free; Creator $9/mo ($16 monthly); Core $24.50/mo ($40 monthly); Pro $71/mo ($120 monthly); **Studio $400/mo ($4,800/yr upfront)** | Automatically flags business/commercial accounts on renewal and forcibly migrates them to $400/mo Studio; legacy Starter/Standard/Advanced plans retired. | https://vimeo.com/upgrade |
| **Wistia** | Layer 1 (Direct Paid) | Business starts ~$79/mo (annual) | Steep bandwidth/user caps; CRM integrations and advanced analytics gated behind expensive upper tiers. | https://heygen.com (via Wistia pricing review) / https://wistia.com/pricing |
| **Gumlet** | Layer 1 (Direct Paid) | Starts ~$9/mo + usage add-ons (Multi-DRM $99/mo) | Storage/minute calculations can surprise heavy video libraries; smaller marketing/template ecosystem than Wistia. | https://www.gumlet.com/pricing |
| **Bunny Stream** | Layer 1 (Direct Paid) | Pay-as-you-go (fractions of a cent per GB storage/egress) | Infrastructure-first developer tool; no out-of-the-box marketing player UI, lead forms, or hand-holding support. | https://bunny.net/pricing/ |
| **Mux** | Layer 1 (Direct Paid) | Usage-based API (100k free delivery mins/mo; per-min encoding/delivery) | Developer-only API; zero non-technical UI, no player builder, unpredictable viral bandwidth spikes. | https://www.mux.com/pricing |
| **Cloudflare Stream** | Layer 1 / Layer 2 (Infra Plugin) | $5/mo per 1,000 mins stored + $1 per 1,000 mins delivered ($5 min) | No free tier; delivery billed per minute watched, which spikes unexpectedly on high-view courses/embeds; requires API/SDK wiring. | https://www.cloudflare.com/products/cloudflare-stream/ |
| **WordPress / LMS Video Embed Plugins (e.g., Presto Player)** | Layer 2 (Ecosystem Plugin) | Freemium / paid WP add-on | Tied to WordPress only; still requires external CDN/bucket (Bunny/S3) configuration for non-WP or multi-site agencies. | https://wordpress.org/plugins/ |
| **YouTube (Unlisted) / PeerTube (Self-Hosted)** | Layer 3 (Free Default / OSS) | $0 (YouTube Unlisted) or $10–$100+/mo VPS (PeerTube) | YouTube leaks unlisted URLs, shows competitor/related UI & ads, fails GDPR; PeerTube requires heavy DevOps, FFmpeg transcoding, and WebTorrent breaks behind corporate firewalls. | https://github.com/Chocobozzz/PeerTube |

### Exact 10x Wedge Statement
A predictable **$29–$49/mo flat-rate B2B video host** (1/8th–1/13th the cost of Vimeo's $400/mo Studio tier) with a **<3-minute 1-click Vimeo API importer** that pulls videos, folders, privacy/domain-whitelist rules, and generates drop-in embed/redirect mappings so agencies and course creators never break existing client site embeds.

### Switching Trigger & Switching Cost
- **Switching Trigger:** Bending Spoons' automated renewal classification forcing legacy Vimeo Standard/Advanced/Pro business users onto **$4,800/yr ($400/mo annual-only) Studio** plans (also echoed across HN threads `50421076`, `50420826`, `50570415`, `49375701`, `50742865`).
- **Switching Cost & Friction Removal:** Main lock-in is *not* storage—it is hundreds of hardcoded `player.vimeo.com/video/{id}` embeds across client websites, LMS courses, and password-protected review links. Zero-friction migration requires OAuth Vimeo API bulk pull + a 1-line drop-in JS/WordPress/Webflow embed swapper (or custom CNAME proxy) that preserves video IDs, captions, and domain-level privacy settings in <3 minutes.

### Wedge Score & Confidence
- **Wedge Score:** `8.0 / 10`
- **Evidence Confidence:** `High` (verified live Vimeo Studio $400/mo annual-only pricing, forced commercial migration policy, and Layer 1–3 alternatives).

---

## 2. C6-CAND-05 — WordPress Page-Builder & Interactive Content Pro Stability and Support Decay (Kadence Blocks Pro / QSM)

### 3-Layer Competitor Matrix

| Name | Layer | Live Pricing | Verified Weakness | Source URL |
| :--- | :--- | :--- | :--- | :--- |
| **Kadence Blocks Pro (StellarWP)** | Layer 1 (Incumbent) | Bundled in memberships starting ~$350/yr up to $599+/yr | No standalone single-plugin purchase; Advanced Form Block lacks native quiz grading/exam scoring; steep learning curve and support friction reported on WP.org. | https://www.kadencewp.com/kadence-blocks/pro/ |
| **Quiz and Survey Master (QSM)** | Layer 1 (Incumbent) | Free core; Pro Bundle ~$249/yr (individual/lower tiers ~$149+/yr) | Heavy add-on sprawl, stability/support complaints ("save your money, avoid QSM at all costs" on WP.org), dated UI outside native Gutenberg. | https://quizandsurveymaster.com/pricing/ |
| **WPForms (Pro)** | Layer 1 (Direct Paid) | Basic ~$99/yr, Plus ~$199/yr; **Pro ~$399/yr** (required for Surveys/Polls & Quizzes) | Quizzes and Surveys locked behind the $399/yr Pro tier; lower tiers charge 3% payment fee. | https://wpforms.com/pricing/ |
| **Gravity Forms (Elite)** | Layer 1 (Direct Paid) | Basic ~$59/yr, Pro ~$159/yr; **Elite ~$259/yr** (required for Quiz/Survey add-ons) | No free version; Quiz and Survey add-ons strictly gated behind the $259/yr Elite tier. | https://www.gravityforms.com/pricing/ |
| **Fluent Forms** | Layer 1 (Direct Paid) | Free Lite; **Pro ~$79/yr** (1 site) + LTDs | Already lightweight, fast, and loads minimal scripts; includes conversational layouts, NPS, and multi-step forms without suite lock-in. | https://fluentforms.com/pricing/ |
| **Formidable Forms** | Layer 1 (Direct Paid) | Free Lite; Basic ~$79/yr; **Business ~$199/yr** (required for quizzes/surveys) | Steeper learning curve; quiz/survey styling and logic gated at $199/yr Business tier. | https://formidableforms.com/pricing/ |
| **Forminator (WPMU DEV)** | Layer 2 (WP.org Plugin) | Free on WP.org (with native Gutenberg block) | Database bloat on high-volume submissions if cleanup isn't configured; busy backend UI, but covers quizzes/polls free. | https://wordpress.org/plugins/forminator/ |
| **Spectra (Brainstorm Force)** | Layer 2 (WP.org Block Plugin) | Free / Pro bundle | Form block is basic; lacks native quiz scoring or branching exam logic; stylesheet bloat on heavy pages. | https://wordpress.org/plugins/ultimate-addons-for-gutenberg/ |
| **WordPress Core Gutenberg + Google Forms / Typeform Free** | Layer 3 (Free Default / Workaround) | $0 | WP core has no native quiz/survey block; external embeds (Google Forms) break site styling and hurt conversion/SEO. | https://wordpress.org/gutenberg/ |

### Exact 10x Wedge Statement
A **$39–$49/yr standalone Gutenberg-native Quiz, Survey & Dynamic Form plugin** (1/5th the price of QSM's $249/yr bundle and 1/7th of Kadence's $350+/yr membership) with **1-click QSM/Kadence JSON/shortcode migration** and zero frontend script bloat on pages without forms.

### Switching Trigger & Switching Cost
- **Switching Trigger:** Annual renewal shock on $249–$399/yr bundles (QSM, Kadence, WPForms Pro, Gravity Elite) combined with plugin breakage/support decay in WP.org support forums.
- **Switching Cost & Friction Removal:** **Warning — Wedge Vulnerability:** Fluent Forms Pro ($79/yr) and free Forminator already solve lightweight Gutenberg forms/quizzes at low cost, weakening the "10x" claim unless the product specifically nails **1-click QSM quiz/question-bank migration + native Gutenberg block editing** (where Forminator uses a separate dashboard and Fluent Forms is form-first rather than quiz/exam-first).

### Wedge Score & Confidence
- **Wedge Score:** `5.5 / 10`
- **Evidence Confidence:** `Medium` (verified pricing for Kadence, QSM, Fluent Forms, WPForms, Gravity Forms, Forminator; crowded Layer 1/2 limits 10x differentiation).

---

## 3. C6-CAND-06 — Small-Business Invoicing & Time-Tracking Forced Payment Switching & Per-Client Gotchas (FreshBooks / Harvest)

### 3-Layer Competitor Matrix

| Name | Layer | Live Pricing | Verified Weakness | Source URL |
| :--- | :--- | :--- | :--- | :--- |
| **FreshBooks** | Layer 1 (Incumbent) | Lite ~$23/mo (5 clients); Plus ~$43/mo (50 clients); Premium ~$70/mo (unlimited clients) — **all 1 user**, +$11/mo per extra team member | Punitive per-client caps (5 clients on Lite) + $11/mo seat tax for every collaborator/contractor + ~2.9%+$0.30 payment fees. | https://www.freshbooks.com/pricing |
| **Harvest** | Layer 1 (Incumbent) | Free (1 seat/2 projects); Teams $9–$11/seat/mo; Enterprise $14–$17.50/seat/mo + Flex usage meters | Dated/rigid UI; per-seat tax scales fast for agencies with part-time contractors; Flex usage-based meters trigger overage surprises on active clients/projects; Forecast costs extra. | https://www.getharvest.com/pricing |
| **Bonsai (Hello Bonsai) / Moxie** | Layer 1 (Direct Paid) | Starts ~$25/user/mo (Bonsai Essentials) | Per-user pricing escalates for multi-seat agencies; slow support on contract-to-invoice bugs; broad all-in-one modules feel shallow. | https://www.hellobonsai.com/pricing |
| **Toggl Track** | Layer 1 (Direct Paid) | Free (up to 3 users); Paid ~$9–$12/user/mo | Fundamentally a time tracker, not an invoicing/accounting tool; agencies must glue it to Xero/QuickBooks/Harvest. | https://toggl.com/track/pricing/ |
| **Clockify** | Layer 1 (Direct Paid) | Free (unlimited users); Paid ~$3.99–$10+/user/mo | Clunky UI at scale; invoicing feels bolted-on; aggressive employee-monitoring add-ons alienate privacy-conscious teams. | https://clockify.me/pricing |
| **Invoice Ninja** | Layer 1 (Direct Paid / OSS) | Free (5 clients); **Pro $14/mo ($140/yr)** unlimited clients; Enterprise $18+/mo | Primarily invoicing/payments; lacks deep agency retainer budgeting and native Harvest-style team timesheet approvals. | https://invoiceninja.com/pricing/ |
| **Wave** | Layer 1 (Direct Paid) | Free Starter; **Pro $19/mo** | Zero native time tracking; lacks team permissions and project budgeting. | https://www.waveapps.com/pricing |
| **Browser Timer Extensions (Toggl/Harvest Chrome Ext)** | Layer 2 (Ecosystem Extension) | Tied to parent SaaS seat pricing | Only solves start/stop button inside Jira/Asana/Linear; still forces full per-seat SaaS subscription for invoicing/budgeting. | https://chromewebstore.google.com/ |
| **Kimai (OSS) / Google Sheets Templates / Fiverr** | Layer 3 (Free Default / OSS / Manual) | $0 (Kimai self-hosted / Sheets) or $15–$50 Fiverr setup | Kimai requires self-hosting/DevOps; Google Sheets lacks live timers, automated Stripe payment links, and client portals. | https://www.kimai.org/ |

### Exact 10x Wedge Statement
A **$29/mo flat-rate (unlimited clients, up to 10–15 team/contractor seats) BYO-Stripe agency time-tracking, retainer-budgeting, and invoicing SaaS** that eliminates FreshBooks' per-client caps and Harvest's per-seat/Flex-usage tax, with **<3-minute Harvest/FreshBooks API + CSV import**.

### Switching Trigger & Switching Cost
- **Switching Trigger:** Agencies hitting FreshBooks' 5-client / 50-client walls and $11/mo contractor seat fees, or Harvest teams hit by Flex usage-based billing escalations and per-seat costs for occasional contractors (HN `50421868`, `49376164`, `50420826`).
- **Switching Cost & Friction Removal:** Historical unbilled hours, active client rate cards, and recurring retainer schedules. Migration is zero-friction via OAuth Harvest/FreshBooks API + CSV import that maps clients, projects, hourly rates, and unbilled time entries in <3 minutes, while BYO-Stripe avoids forced payment-gateway switching.

### Wedge Score & Confidence
- **Wedge Score:** `6.5 / 10`
- **Evidence Confidence:** `Medium-High` (verified FreshBooks client/seat pricing and Harvest Flex/seat pricing; however, Layer 1/3 has strong low-cost incumbents like Invoice Ninja $14/mo, Clockify, and Kimai, requiring tight focus on *agency retainer budgeting + BYO-Stripe + zero contractor seat tax*).

---

## 4. C6-CAND-08 — Jira Time-Tracking & Timesheet Add-on Export Breakage, Tracking Privacy Regressions & Uninstall Friction

### 3-Layer Competitor Matrix

| Name | Layer | Live Pricing | Verified Weakness | Source URL |
| :--- | :--- | :--- | :--- | :--- |
| **Timesheets by Tempo** | Layer 1 (Marketplace Incumbent) | Free/base up to 10 users; ~$5.99+/user/mo (11–100 users) across **all Jira seats** | Whole-site Jira license cost shock (paying for 50 Jira seats when 5 engineers log time); UI sluggishness on large instances; custom attributes don't map back to native Jira fields on uninstall. | https://marketplace.atlassian.com/apps/6572/tempo-timesheets |
| **Worklogs (SolDevelo)** | Layer 1 (Marketplace Incumbent) | Free (up to 10 users Standard); Advanced ~$5.00/user/mo | Whole-site Jira billing; performance lag on large historical datasets; complex permission schemes accidentally lock out users/leads; custom metadata purged on uninstall. | https://marketplace.atlassian.com/apps/1219004/com.soldevelo.apps.worklogs |
| **Everit Timetracker (QServices)** | Layer 1 (Marketplace Incumbent) | Tiered per-Jira-user/mo | Steep learning curve for simple timer users; external server processing of issue summaries/worklogs (30-day deletion wait on uninstall); Jira Cloud update sync hiccups. | https://marketplace.atlassian.com/apps/1211243/org.everit.jira.timetracker.plugin |
| **Planyway** | Layer 1 (Marketplace Incumbent) | Tiered per-Jira-user/mo | Whole-site seat pricing complaints; UI clutter when merging multi-board Jira hierarchies; app-specific rates/views lost on uninstall. | https://marketplace.atlassian.com/apps/1221297/com.planyway |
| **Clockwork Pro (HeroCoders)** | Layer 2 (Marketplace Add-on) | Free up to 10 users; scales per-Jira-user/mo | Custom billable/financial tags stored outside native Jira fields require manual Excel/API backup before uninstall or data is lost. | https://marketplace.atlassian.com/apps/1218824/clockwork-automated-time-tracking-timesheets-pro |
| **TDA Timesheet Report & Forge Newcomers (openTimesheet, Logline)** | Layer 2 (Marketplace Add-on) | Free up to 10 users; ~$0.85–$3.99/user/mo | Lightweight exporters often lack grid editing, or suffer from merged issue-key/summary columns and external telemetry. | https://marketplace.atlassian.com/apps/1216988/com.tda.timesheet.report |
| **Jira Native Reports / Native CSV Export / Workload Pie Chart** | Layer 3 (Platform Default / Manual) | $0 (included in Jira Cloud) | **Atlassian retired native Time Tracking Report, User Workload Report, and Version Workload Report on August 30, 2026**; native CSV export only dumps rolled-up seconds per issue with broken/merged formatting; Atlassian Analytics requires expensive Premium/Enterprise plans. | https://confluence.atlassian.com/ |

### Exact 10x Wedge Statement
A **Forge-native, zero-telemetry Jira Cloud timesheet grid & clean Excel/CSV exporter** (free up to 10 users, ~$1.50/user/mo above) that stores 100% of worklogs in native Jira fields (zero lock-in on uninstall), never tracks user actions, and outputs pivot-ready spreadsheets (separate issue-key, summary, author, and decimal-hour columns) to replace Atlassian's retired August 2026 native Time Tracking Reports.

### Switching Trigger & Switching Cost
- **Switching Trigger:** Atlassian's **August 30, 2026 retirement** of native Jira Time Tracking Report, User Workload Report, and Version Workload Report forces Standard Jira Cloud teams onto Marketplace apps—just as users are revolting against Tempo/SolDevelo/Everit bloat, external data processing, and broken CSV exports.
- **Switching Cost & Friction Removal:** **Zero switching cost** because a Forge-native app reads/writes directly to native Jira `worklog` storage (so JQL `worklogAuthor` and existing history work immediately on install in <60 seconds, and zero data is lost if uninstalled).

### Wedge Score & Confidence
- **Wedge Score:** `8.5 / 10`
- **Evidence Confidence:** `High` (verified August 30, 2026 Atlassian retirement of native Time Tracking Reports, verified Marketplace whole-site billing and custom-metadata uninstall friction, and verified competitor pricing).
