# Cycle 14 — Commercial & MoR Evaluation Dossier

Evaluated candidates: `C14-CAND-01` (Confluence Cloud Table & Macro Freeze/Failure), `C14-CAND-05` (Jira Test Management API 500s & Missing CI/CD Hooks), and `C14-CAND-11` (EU 2026 Regulatory Compliance Tooling Gaps).
Assessment date: 2026-12-26. Note: Lemon Squeezy has wound down and is excluded from Day-1 MoR options.

---

## Executive Summary Comparison

| Candidate | WTP Classification | Bottom-Up SAM (Annual) | Realistic Y1 SOM | Day-1 MoR Rail | Gross Margin at Target Tier | Overall Commercial Viability |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **C14-CAND-01:** Confluence Cloud Table & Macro Freeze/Failure | **Strong** (`14,900+` Stiltsoft installs @ `$79/mo` 1–100 tier; `3,500+` Appfire Advanced Tables installs) `[Verified Fact]` | **$10.6M – $17.6M** `[Bottom-Up Estimate]` | **$70.6K – $141.1K ARR** (120–240 paid orgs @ `$588/yr` blended ARPU) `[Bottom-Up Estimate]` | **Atlassian Marketplace Native Billing (Forge)** (`0%` rev share on first `$1M` lifetime; `17%` post-`$1M` from July 2026) `[Verified Fact]` | **~95% – 98%** pre-`$1M` (`~80%–82%` post-`$1M`) `[Bottom-Up Estimate]` | **Strong Commercial Fit** (proven incumbent pricing umbrella, native Forge 0% MoR to `$1M`, zero churn cliff) |
| **C14-CAND-05:** Jira Test Management API 500s & Missing CI/CD Hooks | **Strong** (`9,500+` Zephyr Essential installs @ `$6.35–$7.42/host-user/mo`; `14,300+` Zephyr Scale installs) `[Verified Fact]` | **$21.4M – $34.3M** `[Bottom-Up Estimate]` | **$128.5K – $257.0K ARR** (90–180 paid orgs @ `$1,428/yr` blended ARPU) `[Bottom-Up Estimate]` | **Atlassian Marketplace Native Billing (Forge)** (`0%` rev share on first `$1M` lifetime) or hybrid Forge + **Paddle** (`5% + $0.50`) for tester-seat billing `[Verified Fact]` | **~93% – 97%** pre-`$1M` (`~79%–82%` post-`$1M`) `[Bottom-Up Estimate]` | **Top-Tier Commercial Fit** (huge `$600+/mo` incumbent tax wedge, daily CI/CD Playwright loop, high B2B ARPU) |
| **C14-CAND-11:** EU 2026 Regulatory Compliance Tooling Gaps | **Moderate** (real 2026–2027 EU fines/deadlines, but OSS kits show dev interest rather than self-serve `$29–$79/mo` card-swipe proof) `[Bottom-Up Estimate]` | **$8.4M – $16.8M** (narrowed to single-wedge Pay Transparency or CRA) `[Bottom-Up Estimate]` | **$44.8K – $89.6K ARR** (150–300 paid orgs @ `$299/yr` annual pass) `[Bottom-Up Estimate]` | **Paddle** (`5% + $0.50`) or **Dodo Payments** (`4% + $0.40` + `1.5%` intl + `0.5%` sub) `[Verified Fact]` | **~91% – 94%** (deterministic CSV/SBOM parser; minimal compute) `[Bottom-Up Estimate]` | **High Churn-Cliff Risk** (1–3 yr reporting cadence causes severe fix-once cancellation unless sold as annual-only or continuous CI/HRIS monitor; fragmented 3-buyer scope) |

---

## Candidate 1: `C14-CAND-01` — Confluence Cloud Table & Macro Freeze/Failure

### 1. Buyer vs. User & WTP Signal Ladder
* **User (Experiences Pain):** Engineering Leads, Product Managers, Operations Analysts, and Technical Writers whose Confluence Cloud pages freeze, lag, or break embedded Jira issue macros inside legacy Connect-based table macros.
* **Buyer (Swipes Card):** IT / Atlassian Workspace Admin or Engineering/Operations Budget Owner approving Marketplace app spend on the unified Atlassian Cloud invoice.
* **Budget Line Replaced:**
  * **Stiltsoft Table Filter, Charts & Spreadsheets for Confluence:** Free up to `10` users; **`$79/mo`** for the `1–100` user tier on Confluence Cloud Standard (`$948/yr`, recently raised from `$73/mo`), scaling progressively up to `20,000` users `[Verified Fact]`.
  * **Appfire Advanced Tables for Confluence (Bob Swift):** Tiered Confluence Cloud pricing across `3,500+` active installations `[Verified Fact]`.
* **WTP Classification:** **`Strong`**
  * *Evidence:* Stiltsoft commands **`14,900+` active instances** (`4.9/5` across `440+` reviews) and Appfire commands **`3,500+` active installs** `[Verified Fact]`. Organizations already pay `$79+/mo` on Confluence Cloud for table filtering and formatting; replacing a freezing Connect macro with a faster, cheaper Forge-native alternative requires zero new budget creation.

### 2. WTP Proof & Pricing Hypothesis
Atlassian Cloud bills apps by host Confluence user tier under Maximum Quantity Billing `[Verified Fact]`. Price 35%–50% below Stiltsoft's `$79/mo` (`1–100` users) anchor while staying Forge-native:

| Tier | Confluence Host User Tier | Price | Target Segment | Included Capabilities |
| :--- | :--- | :--- | :--- | :--- |
| **Free** | `1–10` users | `$0/mo` | Small teams / evaluation | Core Forge-native table filter, sort, and sticky headers (zero Connect iframe overhead). |
| **Starter** | `11–25` users | **`$24/mo`** | Seed startups / single squads | Editor-mode live filtering, CSV/JSON export, Jira Issue Macro pass-through without DOM freeze. |
| **Standard** | `26–100` users | **`$49/mo`** (vs. Stiltsoft `$79/mo`) | Growth eng & ops teams | Multi-table pivot/aggregation, frozen columns, large-page (`500+` row) virtualized rendering, conditional row formatting. |
| **Scale** | `101–250` users | **`$99/mo`** | Mid-market orgs | Everything in Standard + cross-page table excerpt aggregation, audit/admin macro usage diagnostics. |

* **Blended Paid ARPU Hypothesis:** **`$49/mo`** (`$588/yr`) assuming 35% Starter (`$24/mo`), 50% Standard (`$49/mo`), and 15% Scale (`$99/mo`) `[Unvalidated Hypothesis]`.

### 3. Bottom-Up TAM / SAM / SOM Table

| Metric | Formula & Assumptions | Value | Tag |
| :--- | :--- | :--- | :--- |
| **Universe (Atlassian Cloud Orgs)** | Atlassian serves `300,000+` total customers, with `~99%` operating or migrating in Cloud (`~297,000` Cloud orgs) `[Verified Fact]`. | `300,000+` customers | `[Verified Fact]` |
| **TAM (Confluence Cloud Table-Macro Orgs)** | `~55%` of Atlassian orgs actively run Confluence Cloud (`~165,000` orgs), and `~40%` need structured table filtering/reporting (`66,000` orgs) × `$588/yr` blended ARPU. | **$38.8M / yr** (`66,000` orgs) | `[Bottom-Up Estimate]` |
| **SAM (Reachable Paid Market >10 Users)** | `~45%` of Confluence table orgs sit above the `10`-user free tier and run heavy/Jira-embedded pages (`29,700` orgs; anchored by `18,400+` combined Stiltsoft + Appfire installs `[Verified Fact]`), with `~60%–100%` of `18,000–30,000` orgs reachable via Marketplace search/Forge badge × `$588/yr`. | **$10.6M – $17.6M / yr** (`18,000–30,000` orgs) | `[Bottom-Up Estimate]` |
| **Year-1 SOM (Marketplace Install-to-Paid Math)** | `1,500–3,000` free/trial installs via Atlassian Marketplace (`Runs on Atlassian` Forge badge) × `8%` paid conversion above 10 users = `120–240` paid orgs × `$588/yr` ARPU. | **$70.6K – $141.1K ARR** (`120–240` paid orgs) | `[Bottom-Up Estimate]` |

### 4. Retention Loop vs. Churn Risk
* **Recurring Retention Trigger:** Every sprint review, incident postmortem, release checklist, and roadmap page embedded in Confluence embeds the table macro directly into living documentation. Uninstalling breaks live page rendering across dozens of team spaces.
* **6-Month Fix-Once Churn Cliff?** **None.** Table macros are permanent structural UI components inside Confluence pages; switching cost rises every month as more pages adopt the macro.

### 5. Day-1 MoR Stack & Gross Margin
* **Day-1 MoR Rail:** **Atlassian Marketplace Native Billing (Forge)** (`0%` revenue share on the first `$1M` in lifetime Forge earnings effective Jan 1, 2026; `17%` post-`$1M` from July 1, 2026; no Stripe/Paddle entity setup or VAT filing required) `[Verified Fact]`.
* **Variable COGS / Org / Month (at `$49/mo` Blended ARPU):**
  * Atlassian Marketplace Fee (pre-`$1M` Forge incentive): `$0.00/mo` `[Verified Fact]`
  * Forge Platform Consumption (client-side UI Kit / Custom UI virtualized rendering keeps server compute inside the generous `200,000` GB-sec/mo free allowance; overage `$0.000025/GB-sec`): `~$0.50 – $1.50/mo` `[Bottom-Up Estimate]`
  * **Total Variable COGS:** `~$1.00 / org / mo` pre-`$1M` (`~$9.33/mo` post-`$1M` at `17%` rev share) `[Bottom-Up Estimate]`
  * **Gross Margin:** **`~97.9%`** pre-`$1M` (`~81.0%` post-`$1M`, exceeding `>=80%` threshold) `[Bottom-Up Estimate]`.

### 6. Candidate 1 Scores (`0–10`)

| Dimension | Score | Rationale |
| :--- | :---: | :--- |
| **Demand** | **8 / 10** | `14,900+` Stiltsoft installs and `3,500+` Appfire installs prove sustained Confluence table-macro demand. |
| **Severity** | **7 / 10** | Page freezes and broken Jira macros degrade daily team velocity, though teams can fall back to native Confluence tables for simple grids. |
| **Frequency / Retention** | **9 / 10** | Embedded in living Confluence pages; uninstalling breaks existing docs, creating near-zero voluntary churn. |
| **Pricing / MoR** | **9 / 10** | `0%` Atlassian Forge rev share up to `$1M` lifetime + `$79/mo` incumbent price umbrella yields `~98%` early gross margin. |
| **Tech Feasibility** | **8 / 10** | Virtualized Forge Custom UI table + client-side filtering is very tractable for a 1–2 person team without heavy backend infra. |
| **Timing** | **8 / 10** | Atlassian's 2026 push away from Connect (`25%` rev share penalty vs. `0%` Forge) creates an immediate architectural and pricing edge. |

---

## Candidate 2: `C14-CAND-05` — Jira Test Management API 500s & Missing CI/CD Hooks

### 1. Buyer vs. User & WTP Signal Ladder
* **User (Experiences Pain):** QA Engineers, SDETs, and CI/CD Platform Engineers hitting Zephyr Essential REST API `500` errors, broken Playwright/GitHub Actions ingestion, and flaky-test noise inside Jira.
* **Buyer (Swipes Card):** VP of Engineering, QA Director, or Jira Admin justifying test-management spend against Jira's seat-tier bill.
* **Budget Line Replaced:**
  * **Zephyr Essential (formerly Zephyr Squad, `com.thed.zephyr.je`):** `$10/mo` up to `10` users, then **`$6.35–$7.42 per host-Jira-user/mo`** (`~$635–$742/mo` for a `100`-user Jira site, even if only `8` QA engineers use Zephyr) `[Verified Fact]`.
  * **Zephyr Scale / Standard:** `14,300+` active installs `[Verified Fact]`.
* **WTP Classification:** **`Strong`**
  * *Evidence:* Zephyr Essential alone has **`9,500+` active installs** (`14,300+` on Zephyr Scale) paying `$6.35+/user/mo` across entire Jira instances `[Verified Fact]`. Eliminating the "all-Jira-users tax" for a `100`-person org saves `$500+/mo` immediately while fixing CI/CD reliability.

### 2. WTP Proof & Pricing Hypothesis
*Critical Marketplace Pricing Note:* Standard Atlassian Marketplace billing forces apps to charge by **host Jira user count** (`100` Jira users = `100`-user tier). To deliver **tester-only pricing**, either (a) use Forge free-tier Marketplace listing + **Paddle** external seat licensing for CI/CD/tester seats, or (b) price the Marketplace host-tier aggressively (`$1.20–$1.50/Jira-user/mo`, still `75%–80%` cheaper than Zephyr). Below models the **tester-only external MoR / hybrid** wedge:

| Tier | Price | Target Segment | Included Capabilities |
| :--- | :--- | :--- | :--- |
| **Free** | `$0/mo` | Up to `3` active testers / `1,000` test runs/mo | Native Jira Forge issue panel + Playwright JSON/JUnit CLI uploader. |
| **Pro (Team)** | **`$69/mo`** | Up to `10` active testers (unlimited Jira viewers) | Unlimited Playwright/GitHub Actions/GitLab CI webhooks, flaky-test quarantine & auto-Jira-issue linking. |
| **Growth** | **`$149/mo`** | Up to `25` active testers (unlimited Jira viewers) | Historical flakiness trends, PR-level test coverage gates, artifact/trace preview links, role permissions. |
| **Scale** | **`$299/mo`** | Up to `60` active testers | Multi-project Jira rollups, SSO/audit logs, priority webhook SLA. |

* **Blended Paid ARPU Hypothesis:** **`$119/mo`** (`$1,428/yr`) assuming 50% Pro (`$69/mo`), 35% Growth (`$149/mo`), and 15% Scale (`$299/mo`) `[Unvalidated Hypothesis]`.

### 3. Bottom-Up TAM / SAM / SOM Table

| Metric | Formula & Assumptions | Value | Tag |
| :--- | :--- | :--- | :--- |
| **Universe (Jira Cloud Software Orgs)** | `300,000+` Atlassian customers (`~99%` Cloud); `~80%` run Jira Software (`~240,000` orgs) `[Verified Fact]`. | `240,000` Jira orgs | `[Bottom-Up Estimate]` |
| **TAM (Jira Orgs Running Automated/QA Test Management)** | `~25%` of Jira Software orgs maintain formal QA/automated test tracking (`60,000` orgs) × `$1,428/yr` blended ARPU. | **$85.7M / yr** (`60,000` orgs) | `[Bottom-Up Estimate]` |
| **SAM (Reachable Playwright / CI-First Jira Teams)** | `23,800+` combined Zephyr Essential (`9,500+`) + Zephyr Scale (`14,300+`) installs `[Verified Fact]`; `~15,000–24,000` orgs running Playwright/Cypress/CI pipelines frustrated by Zephyr API 500s and host-user taxes × `$1,428/yr`. | **$21.4M – $34.3M / yr** (`15,000–24,000` orgs) | `[Bottom-Up Estimate]` |
| **Year-1 SOM (Install-to-Paid Math)** | `1,500–3,000` installs via Atlassian Marketplace + npm/GitHub Playwright reporter × `6%` paid conversion = `90–180` paid orgs × `$1,428/yr` ARPU. | **$128.5K – $257.0K ARR** (`90–180` paid orgs) | `[Bottom-Up Estimate]` |

### 4. Retention Loop vs. Churn Risk
* **Recurring Retention Trigger:** Every CI/CD pull request and nightly Playwright run pushes test results via webhook/CLI into Jira issues. Removing the app breaks release sign-off and QA traceability.
* **6-Month Fix-Once Churn Cliff?** **None.** CI/CD test execution is a daily/hourly operational loop.

### 5. Day-1 MoR Stack & Gross Margin
* **Day-1 MoR Rail:**
  * *Option A (Pure Marketplace):* **Atlassian Marketplace Native Billing (Forge)** (`0%` rev share up to `$1M` lifetime) `[Verified Fact]` — simplest 1-click procurement, though requires flat host-tier pricing rather than true tester-only seats.
  * *Option B (Tester-Only Hybrid):* Free Forge Jira app + **Paddle** (`5% + $0.50`, zero monthly fee) `[Verified Fact]` for tester-seat API/webhook keys.
* **Variable COGS / Org / Month (at `$119/mo` Blended ARPU):**
  * MoR Fee: `$0.00/mo` on Forge pre-`$1M` (or **`$6.45/mo`** via Paddle `5% + $0.50`) `[Verified Fact]`
  * Webhook Ingestion & Test Run Storage (Cloudflare Workers/R2 + Postgres or Forge SQL `$0.0007685/GB-hr` overage): `~$2.50 – $4.50/mo` (store parsed JSON summaries + trace links, not raw video blobs) `[Bottom-Up Estimate]`
  * **Total Variable COGS:** `~$3.50/mo` on Forge pre-`$1M` (`~$9.95/mo` on Paddle) `[Bottom-Up Estimate]`
  * **Gross Margin:** **`97.1%`** on Forge pre-`$1M` / **`91.6%`** on Paddle (`~80%` post-`$1M` Forge `17%` fee) `[Bottom-Up Estimate]`.

### 6. Candidate 2 Scores (`0–10`)

| Dimension | Score | Rationale |
| :--- | :---: | :--- |
| **Demand** | **9 / 10** | `23,800+` combined Zephyr Essential/Scale installs and rapid Playwright CI adoption create strong pull. |
| **Severity** | **9 / 10** | API `500` errors break CI pipelines, and `$6.35–$7.42/host-user/mo` overcharges non-QA Jira seats by `5x–10x`. |
| **Frequency / Retention** | **9 / 10** | Triggered on every PR and nightly CI run; deeply sticky release-gate workflow. |
| **Pricing / MoR** | **8 / 10** | High `$119/mo` B2B ARPU and `91%–97%` gross margin; minor friction if bypassing Atlassian's native host-tier billing via Paddle. |
| **Tech Feasibility** | **7 / 10** | Forge UI + lightweight CLI/webhook ingestion is buildable by 1–2 devs, though high-volume JUnit/Playwright ingestion needs careful rate-limiting. |
| **Timing** | **9 / 10** | Playwright dominance + Atlassian's `0%` Forge incentive vs. Connect's `25%` penalty make 2026–2027 ideal. |

---

## Candidate 3: `C14-CAND-11` — EU 2026 Regulatory Compliance Tooling Gaps

### 1. Buyer vs. User & WTP Signal Ladder
* **User (Experiences Pain):** *Fragmented across 3 distinct personas:*
  1. **Pay Transparency (2023/970):** HR Ops / Compensation Analyst exporting payroll CSVs to compute `<5%` gender pay-gap thresholds ahead of **June 7, 2027** reporting (`150+` employees) `[Verified Fact]`.
  2. **Cyber Resilience Act (CRA):** Product Security / DevOps Engineer generating SBOMs and vulnerability-handling workflows (active reporting **Sept 11, 2026**; full CE marking **Dec 11, 2027**) `[Verified Fact]`.
  3. **PPWR:** Packaging / Supply Chain Compliance Lead (core rules active **Aug 12, 2026**) `[Verified Fact]`.
* **Buyer (Swipes Card):** VP of People / CFO (Pay Transparency), CISO / VP Eng (CRA), or Head of Operations (PPWR). *No single buyer owns all three.*
* **Budget Line Replaced:** External legal/HR audit consultants (`€3,000–€15,000/audit`) or enterprise compliance platforms (e.g., Ravio, Figures, Drata/Vanta) `[Bottom-Up Estimate]`.
* **WTP Classification:** **`Moderate`**
  * *Evidence:* Legal penalties are severe (CRA fines up to `€15M` or `2.5%` global turnover; Pay Transparency mandatory joint pay assessments at `>=5%` gap) `[Verified Fact]`. However, the cited GitHub/HN signals (`pay-transparency-readiness-kit`, `resilkit`, `deltatech`) prove developer/OSS interest in *free scripts*, not self-serve `$29–$79/mo` MoR card swipes. Enterprise buyers also distrust uncertified `<3-min` micro-tools for statutory CE/HR filings.

### 2. WTP Proof & Pricing Hypothesis
*Must avoid monthly subscriptions* due to extreme fix-once churn; price as an **Annual Compliance Pass** (and pick **one** vertical—e.g., Pay Transparency 2023/970 OR CRA SBOM/CE Pack—rather than bundling 3 unrelated regulations):

| Tier | Price | Target Segment | Included Capabilities |
| :--- | :--- | :--- | :--- |
| **Free Diagnostic** | `$0` | Any EU employer / dev team | Client-side CSV or CycloneDX/SPDX SBOM validator flagging missing 2023/970 or CRA fields in `<3 min`. |
| **Annual Compliance Pass** | **`$299/yr`** (one-time annual billing) | `100–249` employee EU firms / SaaS vendors | Audit-ready PDF/Excel Pay-Gap report (or CRA Technical File + EU Declaration of Conformity pack), 12-month legislative template updates. |
| **Continuous Monitor** | **`$799/yr`** | `250+` employee firms (annual mandatory reporting) `[Verified Fact]` | Automated quarterly/CI-CD drift alerts, multi-country EU member-state localization templates, role-based export history. |

* **Blended Paid ARPU Hypothesis:** **`$299/yr`** (`~$24.92/mo` eq.) assuming 100% annual-pass structure (80% Pass `$299/yr`, 20% Monitor `$799/yr` would yield `$399/yr`, discounted to `$299/yr` for conservative Year-1 SMB mix) `[Unvalidated Hypothesis]`.

### 3. Bottom-Up TAM / SAM / SOM Table
*(Scoped to EU Pay Transparency 2023/970 as the largest unified buyer pool; bundling CRA/PPWR does not stack cleanly into one buyer)*:

| Metric | Formula & Assumptions | Value | Tag |
| :--- | :--- | :--- | :--- |
| **Universe (EU-27 Mid & Large Enterprises)** | Eurostat (`sbs_sc_ovw`) reports `54,762` large enterprises (`250+` employees) + `250,765` medium enterprises (`50–249` employees) `[Verified Fact]`. | `305,527` EU firms (`50+` emp) | `[Verified Fact]` |
| **TAM (Firms Subject to 2027–2031 Reporting)** | `54,762` (`250+` emp, annual from June 2027) + `~40%` of medium firms (`~100,300` in `100–249` emp bracket, reporting 2027/2031) = `~155,000` firms `[Bottom-Up Estimate]` × `$299/yr`. | **$46.3M / yr** (`~155,000` firms) | `[Bottom-Up Estimate]` |
| **SAM (Reachable Self-Serve Mid-Market)** | Exclude `54,762` large enterprises (locked into Workday/SAP/Ravio/consultants) and `~44,000` `100–149` firms deferred to 2031 `[Verified Fact]`; target `~56,000` `150–249` employee firms due **June 7, 2027** (`~50%` English/self-serve reachable = `28,000–56,000` firms) × `$299/yr`. | **$8.4M – $16.8M / yr** (`28,000–56,000` firms) | `[Bottom-Up Estimate]` |
| **Year-1 SOM (0.5%–1.0% of Conservative SAM)** | `28,000` reachable firms × `0.5%–1.0%` capture (weighted to `0.5%–1.0%` due to HR procurement friction) = `140–280` (rounded `150–300`) paid orgs × `$299/yr`. | **$44.8K – $89.6K ARR** (`150–300` paid orgs) | `[Bottom-Up Estimate]` |

### 4. Retention Loop vs. Churn Risk
* **Recurring Retention Trigger:** Weak. `250+` employee firms report **annually**; `150–249` employee firms report **once every 3 years** under Directive 2023/970 `[Verified Fact]`. CRA Declarations of Conformity are generated **once per major product release**.
* **6-Month Fix-Once Churn Cliff?** **SEVERE (1–3 Month Cliff).** If sold monthly (`$29–$49/mo`), 80%+ of buyers will upload their CSV/SBOM, export the audit pack, and cancel in Month 1. Only annual-only billing (`$299/yr`) or embedding into continuous GitHub Actions (CRA) / HRIS sync mitigates immediate churn.

### 5. Day-1 MoR Stack & Gross Margin
* **Day-1 MoR Rail:** **Paddle** (`5% + $0.50`, zero monthly fee, EU VAT invoicing + SEPA/PayPal built-in) `[Verified Fact]` or **Dodo Payments** (`4% + $0.40` + `1.5%` intl + `0.5%` sub; SEPA `1.5%` capped at `€15`) `[Verified Fact]`. *(Lemon Squeezy wound down and is excluded.)* Paddle is strongly preferred for European B2B buyers expecting compliant VAT reverse-charge invoices.
* **Variable COGS / Org / Year (at `$299/yr` Annual Pass):**
  * Paddle MoR Fee (`5%` of `$299` + `$0.50`): `$15.45/yr` `[Verified Fact]`
  * Deterministic CSV/SBOM parsing & PDF generation (client-side WASM or lightweight serverless): `~$1.50/yr` (no heavy LLM calls needed) `[Bottom-Up Estimate]`
  * **Total Variable COGS:** `~$16.95 / org / yr` (`~$1.41/mo`) `[Bottom-Up Estimate]`
  * **Gross Margin:** **`94.3%`** (exceeds `>=80%` threshold) `[Bottom-Up Estimate]`.

### 6. Candidate 3 Scores (`0–10`)

| Dimension | Score | Rationale |
| :--- | :---: | :--- |
| **Demand** | **6 / 10** | Mandatory 2026–2027 EU deadlines create real urgency, but splitting across HR (2023/970), Security (CRA), and Packaging (PPWR) dilutes focus. |
| **Severity** | **7 / 10** | Non-compliance carries steep legal/financial penalties, though mid-market buyers often default to existing HRIS/legal counsel. |
| **Frequency / Retention** | **3 / 10** | Classic fix-once churn cliff: 1-year or 3-year reporting cycles kill monthly SaaS LTV. |
| **Pricing / MoR** | **7 / 10** | `94%` gross margin via Paddle with clean EU VAT handling, but forced into one-off/annual `$299/yr` passes rather than compounding MRR. |
| **Tech Feasibility** | **6 / 10** | Deterministic parsers are easy, but tracking 27 divergent EU member-state national transpositions creates heavy legal maintenance. |
| **Timing** | **8 / 10** | CRA Sept 2026, PPWR Aug 2026, and Pay Transparency June 2027 reporting put peak buyer awareness right in 2026–2027. |
