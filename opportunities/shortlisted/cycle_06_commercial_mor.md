# Cycle 06 — Commercial & Merchant-of-Record (MoR) Evaluation

**Evaluator:** `product-radar-commercial-mor`  
**Date:** 2026-12-26  
**MoR Constraint:** Lemon Squeezy wound down; Day-1 global MoR rails evaluated are **Paddle** (5% + \$0.50), **Polar.sh** (Starter 5% + \$0.50; Pro \$20/mo + 3.8% + \$0.40), **Dodo Payments** (4% + \$0.40 US / +1.5% intl / +0.5% subs), and **Atlassian Marketplace native billing** (0% rev-share on Forge apps up to \$1M lifetime revenue starting Jan 1, 2026; 17% standard Forge rev-share from July 1, 2026).

---

## Executive Summary & Commercial Ranking

| Rank | ID | Candidate (Wedge) | WTP Class | Year-1 SOM (ARR) | Gross Margin | Churn Cliff Risk | Avg Score (/10) |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :---: |
| **1** | **C6-CAND-06** | Flat-Rate BYO-Stripe Agency Time-Tracking & Invoicing (Harvest/FreshBooks wedge) | **Strong** | \$180K–\$360K `[Bottom-Up Estimate]` | **90%–93%** | **Low** (weekly timesheets + monthly invoicing) | **7.8** |
| **2** | **C6-CAND-01** | Predictable Flat-Rate B2B Video Hosting (Vimeo Studio \$4,800/yr wedge) | **Strong** | \$210K–\$420K `[Bottom-Up Estimate]` | **72%–86%** (bandwidth-sensitive) | **Low** (embedded video playback lock-in) | **7.5** |
| **3** | **C6-CAND-08** | Privacy-First Forge Jira Cloud Timesheet & Clean CSV/Excel Exporter | **Moderate–Strong** | \$72K–\$144K `[Bottom-Up Estimate]` | **92%–96%** (under \$1M Forge 0% tier) | **Low** (weekly sprint/payroll exports) | **6.7** *(Timing penalized by Atlassian rollback)* |
| **4** | **C6-CAND-05** | Gutenberg-Native WordPress Quiz, Survey & Dynamic Form Plugin (QSM/Kadence wedge) | **Moderate** | \$59K–\$118K `[Bottom-Up Estimate]` | **89%–93%** | **Medium–High** (annual license "set-and-forget" renewal cliff) | **6.3** |

---

## 1. C6-CAND-01 — PE-Acquired SaaS Renewal Price-Hike (Bending Spoons / Vimeo Studio Wedge)

*Note: Candidate wedge spans Vimeo video hosting or Harvest time-tracking; since C6-CAND-06 covers Harvest/FreshBooks directly, this evaluation focuses on the **B2B Video Hosting** wedge (teams fleeing Bending Spoons' \$400/mo [\$4,800/yr] Vimeo Studio migration).*

### WTP Proof & Pricing Hypothesis
- **Buyer vs. User:**
  - **User:** Marketing managers, course creators, SaaS onboarding/docs teams, and agency video producers embedding non-public/domain-locked videos.
  - **Buyer (Card Swiper):** Marketing/Ops Director or agency founder.
  - **Replaced Budget Line:** Existing Vimeo Business/Pro/Studio annual subscription. Under Bending Spoons (acquired Vimeo Sept 2025 for \$1.38B `[Verified Fact]`), teams >10 employees or legacy business accounts are pushed onto **Vimeo Studio at \$400/mo billed annually (\$4,800/yr upfront)** for 10 seats, 10 TB storage, and 36 TB/yr bandwidth `[Verified Fact]`, while **Vimeo Professional** sits at ~\$71/mo (\$852/yr) and **Core** at ~\$24.50/mo (\$294/yr) `[Verified Fact]`.
- **WTP Classification:** **Strong**. Buyers are already paying \$294–\$852/yr and facing forced \$4,800/yr renewal quotes. Saving \$3,600–\$4,200/yr at a \$49–\$99/mo flat rate is an immediate, CFO-approvable budget win rather than net-new spend.
- **Pricing Hypothesis (All via MoR, Monthly or Annual):**
  - **Free / Migration Trial:** Up to 25 videos / 10 GB storage, 1-click Vimeo API importer preview (no credit card).
  - **Pro (\$29/mo or \$290/yr):** 3 seats, 500 GB storage, 2 TB/mo bandwidth, domain-locked embeds, custom player, zero branding.
  - **Team / Studio Escape (\$79/mo or \$790/yr):** 10 seats, 2 TB storage, 5 TB/mo bandwidth (hard-capped or \$10/TB overage), 1-click Vimeo API + embed-redirect/shim migration, chapters/captions.

### Bottom-Up TAM / SAM / SOM Table

| Tier | Formula & Assumptions | Value | Tag |
| :--- | :--- | :--- | :--- |
| **TAM** | 1,550,000 Vimeo paying subscribers `[Verified Fact]` (midpoint of 1.5M–1.6M) × ~\$350 blended annual ARPU `[Bottom-Up Estimate]` | **\$542.5M / yr** | `[Bottom-Up Estimate]` |
| **SAM** | ~300,000 Vimeo Business/Team/Enterprise subscribers `[Bottom-Up Estimate]` ("several hundred thousand business/enterprise subscribers" `[Verified Fact]`) × 25% reachable SMBs facing Pro/Studio renewal shock (`75,000` teams) × \$600/yr blended ARPU (`\$50/mo`) | **\$45.0M / yr** | `[Bottom-Up Estimate]` |
| **Year-1 SOM** | 0.5%–1.0% of reachable SAM = **375–750 paying teams** × \$588/yr avg ARPU (`\$49/mo` blended) | **\$220.5K–\$441.0K ARR** | `[Bottom-Up Estimate]` |

### Retention Loop vs. Churn Risk
- **Recurring Retention Trigger:** Every new product demo, help-center tutorial, client deliverable, or course lesson uploaded and embedded on customer domains. Once `<iframe src="...">` or JS player embeds live across 50–500 web pages/LMS lessons, switching costs create strong natural retention.
- **6-Month Fix-Once Churn Cliff Check:** **No fix-once cliff** for active B2B/LMS accounts—they continuously host and stream existing libraries. *Risk:* Dormant archive accounts that only want cold storage without embeds may churn once they download MP4s locally.

### Day-1 MoR Stack & Gross Margin
- **MoR Stack:** **Paddle** (5% + \$0.50/txn) or **Polar.sh Pro** (\$20/mo + 3.8% + \$0.40/txn) for global B2B SaaS VAT/GST compliance and annual invoicing.
- **Variable COGS / User / Mo (at \$49/mo blended ARPU):**
  - Infrastructure on **Bunny Stream**: Storage \$0.01/GB/mo `[Verified Fact]`; CDN egress \$0.01/GB (NA/EU) to \$0.03–\$0.06/GB (APAC/LATAM/MEA), or \$0.005/GB on Volume Tier `[Verified Fact]`. (Alternative: **Cloudflare Stream** at \$5/1,000 min stored + \$1/1,000 min delivered `[Verified Fact]`, which protects against high-bitrate abuse).
  - Typical SMB account (250 GB stored, 500 GB/mo NA/EU egress on Bunny): `\$2.50 storage + \$5.00 egress + \$2.95 Paddle fee (5% + \$0.50) = \$10.45/mo`.
  - **Gross Margin:** **78.7%–86.0%** at \$49–\$79/mo for typical SMBs `[Bottom-Up Estimate]`.
  - **Margin Warning:** Uncapped "flat-rate" video hosting is dangerous—a single customer pushing 5 TB/mo on APAC/LATAM Bunny edges (\$0.03–\$0.045/GB) costs \$150–\$225/mo in egress alone. **Must enforce soft/hard bandwidth quotas (e.g., 2 TB–5 TB/mo) or Cloudflare Stream per-minute caps** to hold >=80% gross margin.

### Scores (`0–10`)
- **Demand:** 8.5 | **Severity:** 8.0 | **Frequency/Retention:** 8.0 | **Pricing/MoR:** 7.0 *(egress COGS risk)* | **Tech Feasibility:** 6.5 *(transcoding, DRM/domain lock, Vimeo API migration)* | **Timing:** 7.0 *(Bending Spoons repricing active in 2026)*  
- **Composite Average:** **7.5 / 10**

---

## 2. C6-CAND-05 — WordPress Page-Builder & Interactive Content Pro Stability Decay (Kadence Blocks Pro / QSM Wedge)

### WTP Proof & Pricing Hypothesis
- **Buyer vs. User:**
  - **User:** WordPress site builders, solo marketers, course/lead-gen site owners, and freelance WP devs.
  - **Buyer (Card Swiper):** Small business site owner or freelance WP agency.
  - **Replaced Budget Line:** **QSM Pro Bundle (\$249/yr)** or **All Access Pass (\$299/yr; \$897 lifetime)** `[Verified Fact]`, or **Kadence WP Suite (\$350+/yr single-site)** `[Verified Fact]` when bought primarily for dynamic forms/interactive content.
- **WTP Classification:** **Moderate**. WordPress users expect a free `.org` core plugin and resist high monthly SaaS fees, preferring \$49–\$149/yr licenses. QSM's 30K–40K active installs `[Verified Fact]` and Kadence Blocks' 500K+ free installs `[Verified Fact]` prove ecosystem scale, but WordPress free-to-paid conversion is typically low (1%–3% `[Bottom-Up Estimate]`).
- **Pricing Hypothesis (Annual License + Auto-Renew):**
  - **Free (.org repo):** Core Gutenberg Quiz & Form blocks (unlimited quizzes, basic conditional logic, local results).
  - **Pro (\$79/yr, 1 site):** Advanced branching logic, email/webhook integrations, CSV/PDF scorecards, 1-click QSM & Kadence Form importer.
  - **Agency (\$199/yr, 25 sites):** Multisite/client handoff, white-label exports, priority support.

### Bottom-Up TAM / SAM / SOM Table

| Tier | Formula & Assumptions | Value | Tag |
| :--- | :--- | :--- | :--- |
| **TAM** | ~36,000,000 active WordPress sites `[Bottom-Up Estimate]` (midpoint of 35M–37M `[Verified Fact]`) × 5% needing quiz/survey/dynamic form plugins (`1,800,000` sites) × \$79/yr | **\$142.2M / yr** | `[Bottom-Up Estimate]` |
| **SAM** | 40,000 QSM active installs `[Verified Fact]` + 500,000 Kadence Blocks active installs `[Verified Fact]` (`540,000` base) × 15% reachable active buyers needing lightweight quiz/form replacement (`81,000` sites) × \$99/yr blended ARPU | **\$8.02M / yr** | `[Bottom-Up Estimate]` |
| **Year-1 SOM** | 0.75%–1.5% of reachable SAM = **600–1,200 paid licenses** × \$99/yr blended ARPU | **\$59.4K–\$118.8K ARR** | `[Bottom-Up Estimate]` |

### Retention Loop vs. Churn Risk
- **Recurring Retention Trigger:** Ongoing lead-gen quizzes, course assessments, and customer intake forms embedded on live WordPress pages requiring WordPress core/PHP compatibility updates and webhook syncs.
- **6-Month Fix-Once Churn Cliff Check:** **Medium–High Churn Risk (Annual License Cliff).** WordPress plugin buyers frequently install a plugin, build 1–2 quizzes, and cancel auto-renewal before Year 2 because the plugin continues running locally without a SaaS backend. Mitigate by tying Pro value to hosted/cloud-assisted features (e.g., webhook/CRM sync reliability, PDF scorecard generation, or spam/bot protection) rather than pure local PHP code.

### Day-1 MoR Stack & Gross Margin
- **MoR Stack:** **Paddle** (5% + \$0.50/txn) or **Dodo Payments** (4% + \$0.40 US / 5.5% intl + 0.5% subs) paired with a lightweight license-key server (or **Polar.sh**, which includes built-in license key management `[Verified Fact]` at 5% + \$0.50 Starter or \$20/mo + 3.8% + \$0.40 Pro).
- **Variable COGS / User / Mo (on \$99/yr = \$8.25/mo effective):**
  - WordPress plugin runs on customer's own hosting (`\$0` compute/storage COGS). Only update-server CDN + license API (`<\$0.05/customer/yr`).
  - MoR fee on \$99 annual charge via Polar Pro (`3.8% + \$0.40` = \$4.16/yr = \$0.35/mo) or Paddle (`5% + \$0.50` = \$5.45/yr = \$0.45/mo).
  - **Gross Margin:** **92%–95%** `[Bottom-Up Estimate]`.

### Scores (`0–10`)
- **Demand:** 6.0 | **Severity:** 6.0 | **Frequency/Retention:** 5.5 *(annual WP renewal cliff)* | **Pricing/MoR:** 6.5 *(low ARPU, strong margin)* | **Tech Feasibility:** 7.5 *(Gutenberg React blocks + QSM DB importer)* | **Timing:** 6.5  
- **Composite Average:** **6.3 / 10**

---

## 3. C6-CAND-06 — Small-Business Invoicing & Time-Tracking Forced Payment Switching & Per-Client Gotchas (FreshBooks / Harvest Wedge)

### WTP Proof & Pricing Hypothesis
- **Buyer vs. User:**
  - **User:** Agency owners, project managers, developers/designers logging daily hours and sending monthly client invoices.
  - **Buyer (Card Swiper):** Agency founder, managing partner, or solo consultant.
  - **Replaced Budget Line:** **Harvest Teams (\$9–\$11/seat/mo)** or **Enterprise (\$14–\$17.50/seat/mo)** `[Verified Fact]` (plus usage-based active project/client/invoice rules `[Verified Fact]`), or **FreshBooks (\$21–\$23/mo base + \$11/extra user/mo)** `[Verified Fact]` (Lite caps at 5 billable clients `[Verified Fact]`). For a 5-person agency, Harvest/FreshBooks runs **\$55–\$87.50/mo** before payment add-ons.
- **WTP Classification:** **Strong**. Time-tracking + invoicing sits directly on the agency's revenue collection path ("cash register"). Every 5–15 person agency already budgets \$50–\$150/mo for this stack and experiences immediate ROI if flat-rate pricing removes per-seat/per-client creep and forced payment-processor lock-in.
- **Pricing Hypothesis (Flat-Rate Team Pricing, BYO-Stripe):**
  - **Free (Solo):** 1 user, 3 active clients, basic timer + PDF invoice.
  - **Studio Flat (\$29/mo or \$290/yr):** Up to **5 team seats**, **unlimited clients & projects**, BYO-Stripe/ACH direct payouts (0% platform markup), 1-click Harvest/FreshBooks CSV+API importer.
  - **Agency Flat (\$59/mo or \$590/yr):** Up to **15 team seats**, budget burn-rate alerts, timesheet approvals, Xero/QuickBooks export.

### Bottom-Up TAM / SAM / SOM Table

| Tier | Formula & Assumptions | Value | Tag |
| :--- | :--- | :--- | :--- |
| **TAM** | US small creative/digital/dev employer firms: ~35,000 ad/PR (NAICS 5418) `[Verified Fact]` + ~145,000 computer systems/dev (NAICS 5415) `[Verified Fact]` + ~30,000 specialized design (NAICS 5414) `[Bottom-Up Estimate]` = `210,000` US employer firms (× ~2.5x for global English-speaking SMBs = `525,000` firms `[Bottom-Up Estimate]`) × \$588/yr ARPU (`\$49/mo`) | **\$308.7M / yr** | `[Bottom-Up Estimate]` |
| **SAM** | `525,000` English-speaking agencies × 20% using legacy/per-seat trackers (Harvest/FreshBooks/Toggl) & frustrated by seat/client caps (`105,000` firms) × \$420/yr blended ARPU (`\$35/mo`) | **\$44.1M / yr** | `[Bottom-Up Estimate]` |
| **Year-1 SOM** | 0.5%–1.0% of reachable SAM = **525–1,050 paying agencies** × \$348/yr blended ARPU (`\$29/mo` avg) | **\$182.7K–\$365.4K ARR** | `[Bottom-Up Estimate]` |

### Retention Loop vs. Churn Risk
- **Recurring Retention Trigger:** **Daily/weekly timesheet logging** (habit loop) + **monthly client invoicing & retainer burn-rate tracking** (revenue loop). Once an agency's active projects, historical billable rates, and Stripe invoice links live in the tool, switching is painful.
- **6-Month Fix-Once Churn Cliff Check:** **None.** Financial/billing ops are permanent monthly workflows.

### Day-1 MoR Stack & Gross Margin
- **MoR Stack:** **Paddle** (5% + \$0.50/txn) or **Dodo Payments** (4% + \$0.40 US / 5.5% + \$0.40 intl + 0.5% subs) for the SaaS subscription itself. Client-to-agency invoices use **BYO-Stripe** (OAuth Stripe Connect Standard or API key), so the startup never touches client funds or assumes invoice chargeback liability.
- **Variable COGS / User / Mo (at \$29–\$59/mo, blended \$35/mo ARPU):**
  - Lightweight CRUD Postgres + PDF generation + transactional email (`~\$0.40–\$0.80/agency/mo` `[Bottom-Up Estimate]`).
  - Paddle fee on \$35/mo = `\$1.75 + \$0.50 = \$2.25/mo` (6.4%).
  - **Gross Margin:** **91%–93%** `[Bottom-Up Estimate]`.

### Scores (`0–10`)
- **Demand:** 8.5 | **Severity:** 7.5 | **Frequency/Retention:** 9.0 | **Pricing/MoR:** 8.5 | **Tech Feasibility:** 7.0 *(Harvest/FreshBooks API importers + BYO-Stripe + clean invoicing)* | **Timing:** 6.5  
- **Composite Average:** **7.8 / 10**

---

## 4. C6-CAND-08 — Jira Time-Tracking & Timesheet Add-on Export Breakage & Privacy Regressions

### Critical Timing & Market Check
> [!WARNING]
> **Atlassian Rollback Flag:** Initial in-product notices slated Jira Cloud's legacy native Time Tracking Reports for retirement on July 31 / August 30, 2026 `[Verified Fact]`. However, **Atlassian rolled back the deprecation and removed the retirement warning lozenges** following heavy user feedback `[Verified Fact]`. Therefore, the "forced August 2026 displacement" catalyst is **no longer active**, shifting this candidate from an urgent forced-migration wave to a steady-state Marketplace quality/privacy wedge.

### WTP Proof & Pricing Hypothesis
- **Buyer vs. User:**
  - **User:** Engineering managers, Scrum masters, and Jira admins exporting weekly/monthly worklogs to Excel/CSV for client billing or payroll.
  - **Buyer (Card Swiper):** Jira Site Admin / Engineering VP / Procurement (via existing Atlassian Cloud billing).
  - **Replaced Budget Line:** Existing Atlassian Marketplace time-tracking apps: **Worklogs by SolDevelo** (~\$5/user/mo for advanced tiers; ~5,184 active installs `[Verified Fact]`), **Planyway** (~\$3–\$5/user/mo; ~1,352–1,500+ installs `[Verified Fact]`), **STAGIL/Everit Timetracker** (~\$0.83/user/mo or \$150–\$500/yr for 15–50 users `[Verified Fact]`), or **Timesheet Tracking for Jira** (`com.tda.timesheet.report` lineage).
- **WTP Classification:** **Moderate–Strong**. Jira Cloud buyers already pay per-seat Marketplace bills via one-click Atlassian billing, so WTP is proven—*but* Everit/STAGIL sets a low price anchor (~\$0.83/user/mo) for basic timesheet export, and native Jira reports remain alive.
- **Pricing Hypothesis (Atlassian Marketplace Per-User Tiered):**
  - **Free:** Up to 10 Jira users (\$0/mo — standard Atlassian Marketplace expectation `[Verified Fact]`).
  - **Standard (11–100 users):** **\$1.50/user/mo** (e.g., 25-user team = \$37.50/mo; 50-user team = \$75/mo).
  - **Scale (101+ users):** Tiered volume discount dropping to **\$0.80–\$1.00/user/mo**, Forge-native (zero external egress, zero analytics/tracking).

### Bottom-Up TAM / SAM / SOM Table

| Tier | Formula & Assumptions | Value | Tag |
| :--- | :--- | :--- | :--- |
| **TAM** | 350,000+ total Atlassian customers `[Verified Fact]` × 35% using Jira Cloud for billable/tracked work (`122,500` sites `[Bottom-Up Estimate]`) × \$450/yr avg app spend | **\$55.1M / yr** | `[Bottom-Up Estimate]` |
| **SAM** | ~20,000 active installs across target mid-tier timesheet apps (`5,184` Worklogs + `~12,000` Timesheet Tracking + `~1,500` Planyway + `~2,000` Everit lineage `[Verified Fact]`) × 25% dissatisfied with export formatting/tracking privacy (`5,000` sites) × \$480/yr avg ARPU (`~27 paid seats @ \$1.50/user/mo`) | **\$2.40M / yr** | `[Bottom-Up Estimate]` |
| **Year-1 SOM** | 3%–6% of dissatisfied SAM = **150–300 paid Jira Cloud sites** × \$480/yr avg ARPU | **\$72.0K–\$144.0K ARR** | `[Bottom-Up Estimate]` |

### Retention Loop vs. Churn Risk
- **Recurring Retention Trigger:** Weekly sprint retrospectives and monthly payroll/client-billing CSV/Excel exports. Once saved report templates and Jira custom-field mappings are configured, Marketplace uninstall friction works *in favor* of retention.
- **6-Month Fix-Once Churn Cliff Check:** **None.** Recurring weekly/monthly reporting workflow.

### Day-1 MoR Stack & Gross Margin
- **MoR Stack:** **Native Atlassian Marketplace Billing** (Atlassian acts as MoR globally, handling enterprise POs, VAT/GST, and procurement).
  - **2026 Rev-Share Advantage:** Starting Jan 1, 2026, **Forge-native apps pay 0% Atlassian revenue share up to \$1M in lifetime Forge revenue** `[Verified Fact]` (after \$1M, standard Forge rev-share is 17% from July 1, 2026, vs. 25% for Connect `[Verified Fact]`).
- **Variable COGS / User / Mo (at \$40/mo avg site ARPU):**
  - Forge backend consumption (compute/SQL/KVS) is covered by Forge's free tier at low/moderate volume, with minor overage fees for heavy sites `[Verified Fact]` (`~\$1–\$2/site/mo` `[Bottom-Up Estimate]`).
  - **Gross Margin:** **92%–96%** under the \$1M Forge 0% rev-share window `[Bottom-Up Estimate]` (drops to ~78%–80% post-\$1M at 17% rev-share).

### Scores (`0–10`)
- **Demand:** 6.0 *(diluted by native report rollback)* | **Severity:** 6.5 | **Frequency/Retention:** 8.0 | **Pricing/MoR:** 8.5 *(0% Forge rev-share <\$1M)* | **Tech Feasibility:** 7.0 *(Forge UI Kit / Custom UI + ExcelJS export)* | **Timing:** 4.0 *(Aug 2026 retirement cancelled)*  
- **Composite Average:** **6.7 / 10**
