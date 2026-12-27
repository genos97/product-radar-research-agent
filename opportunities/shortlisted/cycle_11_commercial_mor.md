# Cycle 11: Commercial & Merchant-of-Record (MoR) Dossier

**Analyst Role:** `product-radar-commercial-mor`  
**Evaluation Date:** December 26, 2026  
**Scope:** Commercial viability, WTP proof, bottom-up TAM/SAM/SOM, churn-cliff audit, and Day-1 global MoR monetization (Paddle / Polar.sh / Dodo Payments / Atlassian Marketplace; *Lemon Squeezy excluded as wound down*) for a 1–2 person team.

---

## Executive Commercial Ranking

| Rank | Candidate ID | Name | WTP Rating | Year-1 SOM (ARR) | Churn Cliff Risk | Day-1 MoR Rail | Composite Commercial Score |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **1** | **C11-CAND-10** | Jira Issue Templates & BI Reporting Add-on Reliability Decay | **Strong** | **$162,000 – $324,000** | **Low** (Daily sprint/exec reporting loop) | **Atlassian Marketplace (Forge: 0% rev share up to $1M)** | **8.8 / 10** |
| **2** | **C11-CAND-09** | Atlassian Guard SCIM Federation & Jira Paid Add-on Breakage | **Strong** | **$144,000 – $288,000** | **Low** (Every commit/PR/sprint sync) | **Atlassian Marketplace (Forge: 0% rev share up to $1M)** | **8.3 / 10** |
| **3** | **C11-CAND-11** | EU Cyber Resilience Act (CRA) & CI/CD SBOM/VEX Enforcement Gap | **Moderate-to-Strong** | **$117,600 – $235,200** | **Low-Moderate** (Every release/CI tag + 24h/72h ENISA SLA) | **Paddle or Polar.sh** | **7.8 / 10** |
| **4** | **C11-CAND-03** | HCP Terraform RUM Pricing Shock & Outage Credential Remediation | **Moderate** | **$88,200 – $176,400** | **Moderate** (Migration/setup cliff if state-only; mitigated by PR gates + secret hygiene) | **Polar.sh or Dodo Payments** | **7.2 / 10** |

---

## 1. C11-CAND-03: HCP Terraform RUM Pricing Shock & Outage Credential Remediation

**Wedge:** Flat-rate Terraform/OpenTofu remote state, Slack/PR apply-approval gates, and continuous workspace/statefile secret-hygiene & rotation (avoiding HCP's $0.10–$0.99/resource/mo RUM shock and Dec 2026 HCSEC-2026-64 outage single-vendor lock-in).

### 1.1 Buyer vs. User & WTP Signal Ladder
* **User:** Platform Engineer, DevOps Engineer, or SRE running `terraform plan/apply` or `tofu apply` in CI/CD.
* **Buyer (Card Swiper):** VP of Engineering, Head of Infrastructure, or CTO/Founder at a 15–250 person SaaS/cloud-native company.
* **Replaced Budget Line:** Directly replaces **HCP Terraform Essentials/Standard/Premium** bills (`~$0.10–$0.99/resource/mo` `[Verified Fact]`) or mid-market TACOS (Spacelift/env0 seat + concurrency tiers). At 2,000–5,000 managed resources, HCP Standard costs `~$934–$2,336/mo` (`[Verified Fact]` via `$0.47/resource/mo` list pricing), and legacy Free plans were sunsetted in March 2026 in favor of a 500-RUM cap `[Verified Fact]`.
* **WTP Classification:** **Moderate**
  * *Why not Strong:* Sophisticated DevOps teams can self-host state in S3 + DynamoDB/OpenTofu native state encryption + GitHub Actions for near-$0 marginal software cost (`[Verified Fact]`). Paid WTP exists specifically for **zero-ops PR approval gates, drift/secret-hygiene automation, and predictable flat-rate pricing** without per-resource metering penalties.
* **Pricing Hypothesis:**
  * **Free:** Up to 3 workspaces, 1 concurrent run, S3/BYO-bucket state proxy, basic PR plan comments (acquisition wedge).
  * **Pro ($49/mo flat):** Unlimited resources, up to 25 workspaces, 5 concurrent runs, Slack/PR apply-approval gates, encrypted state versioning, statefile secret scanning.
  * **Team ($149/mo flat):** Unlimited workspaces & resources, 15 concurrent runs, automated OIDC/short-lived credential rotation checks, drift alerts, RBAC + audit log export.

### 1.2 Bottom-Up TAM / SAM / SOM Table

| Metric | Formula / Derivation | Value | Tag |
| :--- | :--- | :--- | :--- |
| **TAM** | ~450,000 global orgs actively using Terraform/OpenTofu in production CI/CD (based on IaC ecosystem share 33%–62% across cloud-native orgs) × $1,188/yr blended ARPU | **$534.6M / yr** | `[Bottom-Up Estimate]` |
| **SAM** | ~45,000 SMB/mid-market teams (10–250 devs) exceeding HCP's 500-RUM free cap (post-March 2026 cutoff `[Verified Fact]`) without dedicated platform teams to maintain custom Atlantis/DIY runners (~10% of TAM) × $900/yr blended ARPU ($75/mo avg across Pro/Team) | **$40.5M / yr** | `[Bottom-Up Estimate]` |
| **Year-1 SOM** | 0.22%–0.44% of SAM = **100–200 paying teams** by Month 12 (20% conversion from 500–1,000 free/open-source installs) × $882/yr net ARPU | **$88,200 – $176,400 ARR** | `[Bottom-Up Estimate]` |

### 1.3 Retention Loop vs. Churn Risk
* **Recurring Retention Trigger:** Every infrastructure PR (`plan` comment + Slack/PR `apply` approval gate) and weekly scheduled drift + statefile secret-hygiene scan. Infrastructure teams run plans/applies daily to weekly.
* **6-Month Fix-Once Churn Cliff Audit:** **Moderate Risk.** If positioned *only* as "migrate off HCP Terraform" or "one-time credential remediation after HCSEC-2026-64," teams will migrate to S3/GitHub Actions and cancel within 60–90 days. The **continuous PR approval gate + ephemeral preview cleanup + statefile secret/OIDC drift monitor** is mandatory to keep monthly retention sticky.

### 1.4 Day-1 MoR Stack & Gross Margin
* **Recommended MoR:** **Polar.sh** (Starter: `5% + $0.50` `[Verified Fact]`, upgrading to Pro `$20/mo + 3.8% + $0.40` `[Verified Fact]` once >$2,000 MRR; `+1.5%` non-US card surcharge `[Verified Fact]`) or **Dodo Payments** (`4% + $0.40` US cards + `0.5%` subscription `[Verified Fact]`). Both require zero monthly minimums to start and handle global VAT/GST.
* **COGS Breakdown (per paid team/mo at $75 blended ARPU):**
  * MoR fee (~5.5% blended): ~$4.13
  * Ephemeral runner compute (if BYO GitHub Actions / lightweight proxy, only state metadata + webhook orchestration hosted): ~$1.50–$3.00/team/mo
  * State storage (S3/R2 compressed encrypted state snapshots, ~500MB/team): ~$0.05/team/mo
  * **Total Variable COGS:** ~$5.70–$7.20/team/mo
* **Gross Margin:** **90.4% – 92.4%** (Passes `>=80%` threshold easily, *provided* heavy `terraform apply` compute runs on the customer's own GitHub Actions/GitLab runners rather than vendor-hosted VMs).

### 1.5 Scores (`0–10`)
* **Demand:** 8.0
* **Severity:** 7.5
* **Frequency / Retention:** 7.0
* **Pricing / MoR:** 7.5
* **Tech Feasibility (1–2 devs):** 6.5 *(state locking, OIDC, and runner security carry high trust/liability bar)*
* **Timing:** 8.5 *(post-March 2026 500-RUM cutoff + Dec 2026 HCSEC outage)*

---

## 2. C11-CAND-09: Atlassian Guard SCIM Federation & Jira Paid Add-on Breakage

**Wedge:** Lightweight, webhook-driven Atlassian Forge/Connect Jira Cloud add-ons replacing bloated paid Marketplace apps (e.g., Git Integration for Jira failing at 3,000+ repos or BigPicture upgrade blockers) with native Atlassian Marketplace ASO and billing.

### 2.1 Buyer vs. User & WTP Signal Ladder
* **User:** Engineering Managers, Jira Admins, and Developers relying on Jira-to-Git commit/PR linking or lightweight portfolio/Gantt visibility.
* **Buyer (Card Swiper):** IT Director / Engineering Ops / Jira Administrator with an existing corporate credit card or Atlassian Marketplace annual/monthly billing invoice.
* **Replaced Budget Line:** Directly replaces **Git Integration for Jira** (`$10–$12/user/mo` base tiers, scaling progressively by Jira seat count `[Verified Fact]`) or **BigPicture** (Appfire enterprise PPM tiers `[Verified Fact]`). Note: Atlassian Marketplace bills **per total licensed Jira seat**, not per active plugin user `[Verified Fact]`, creating massive budget pain when bloated apps fail or spike in price.
* **WTP Classification:** **Strong**
  * *Proof:* Incumbent apps already command `8,000+` active installs (Git Integration for Jira `[Verified Fact]`) and `10,000+` active installs (BigPicture `[Verified Fact]`) at paid per-seat tiers. Buyers are *already paying* Marketplace invoices and actively leaving 1-star reviews over 3,000+ repo sync failures and upgrade blockers.
* **Pricing Hypothesis (Atlassian Marketplace Seat-Tiered):**
  * **1–10 Jira Users:** Free (standard Marketplace acquisition tier `[Verified Fact]`).
  * **11–100 Users (Pro):** ~$1.50/user/mo (e.g., $75/mo at 50 users, $150/mo at 100 users — 60–80% cheaper than bloated incumbents while remaining high-margin).
  * **101–1,000+ Users (Scale):** Progressive tiering ~$0.80–$1.00/user/mo (e.g., $250–$500/mo at 250–500 seats).

### 2.2 Bottom-Up TAM / SAM / SOM Table

| Metric | Formula / Derivation | Value | Tag |
| :--- | :--- | :--- | :--- |
| **TAM** | ~18,000+ active installs across Git Integration for Jira (~8,000 `[Verified Fact]`) + BigPicture (~10,000 `[Verified Fact]`) + direct Jira Cloud dev-sync/PPM peers (~12,000 `[Bottom-Up Estimate]`) = ~30,000 orgs × $2,400/yr avg enterprise Marketplace spend | **$72.0M / yr** | `[Bottom-Up Estimate]` |
| **SAM** | ~12,000 Jira Cloud orgs (50–1,000 seats) experiencing repo-scale sync failures, Forge migration breakage, or incumbent price hikes (~40% of TAM) × $1,800/yr blended ARPU ($150/mo) | **$21.6M / yr** | `[Bottom-Up Estimate]` |
| **Year-1 SOM** | 0.67%–1.33% of SAM = **80–160 paying Jira Cloud instances** (via Atlassian Marketplace ASO + review-mining outreach) × $1,800/yr ARPU | **$144,000 – $288,000 ARR** | `[Bottom-Up Estimate]` |

### 2.3 Retention Loop vs. Churn Risk
* **Recurring Retention Trigger:** Every Git commit, branch creation, PR open/merge webhook, and weekly sprint/portfolio status review in Jira.
* **6-Month Fix-Once Churn Cliff Audit:** **Low Risk.** Once installed into a company's Jira Cloud instance and tied to engineering workflows + Atlassian Marketplace consolidated billing, switching costs are high and usage is continuous.

### 2.4 Day-1 MoR Stack & Gross Margin
* **Recommended MoR:** **Native Atlassian Marketplace Billing (Forge Architecture)**.
  * *Why:* Atlassian acts as the full global MoR (handles all VAT/GST, procurement, POs, and annual/monthly seat-tier billing). Crucially, under Atlassian's 2026–2027 Forge incentive, **Forge apps pay 0% revenue share up to $1,000,000 in lifetime revenue** `[Verified Fact]` (whereas legacy Connect apps face 20%–25% commission in 2026 `[Verified Fact]`).
* **COGS Breakdown (per paid Jira instance/mo at $150 blended ARPU):**
  * Atlassian Marketplace fee (Forge <$1M lifetime): **$0** `[Verified Fact]` *(17% after $1M lifetime `[Verified Fact]`)*
  * Webhook ingestion & lightweight worker compute (serverless/Forge hosted or small external queue for 3,000+ repo webhook fan-out): ~$2.00–$5.00/org/mo
  * **Total Variable COGS:** ~$2.00–$5.00/org/mo
* **Gross Margin:** **96.7% – 98.7%** (under $1M lifetime Forge tier; **80%–82%** post-$1M at 17% Forge fee).

### 2.5 Scores (`0–10`)
* **Demand:** 8.5
* **Severity:** 8.0
* **Frequency / Retention:** 9.0
* **Pricing / MoR:** 9.5 *(0% Forge fee up to $1M + native enterprise procurement)*
* **Tech Feasibility (1–2 devs):** 7.0 *(note: 3,000+ repo webhook throughput requires careful queue/rate-limit engineering within Forge limits)*
* **Timing:** 8.5 *(2026 Connect-to-Forge migration turbulence breaking legacy apps)*

---

## 3. C11-CAND-10: Jira Issue Templates & BI Reporting Add-on Reliability Decay

**Wedge:** Reliable, deterministic Jira Cloud Forge/Connect add-on for ordered multi-level Epic/Issue templates (solving 60+ out-of-order task regressions) and filter-safe BI/Power BI export via Atlassian Marketplace ASO and billing.

### 3.1 Buyer vs. User & WTP Signal Ladder
* **User:** Scrum Masters, PMO Leads, Product Ops, and Data/BI Analysts building Power BI/Tableau dashboards from Jira.
* **Buyer (Card Swiper):** Head of PMO / Engineering Operations / IT Admin via Atlassian Marketplace billing.
* **Replaced Budget Line:** Directly replaces **Issue Templates for Jira** (Deviniti/Intenso, `4,300+` installs, `~$270/yr` at 25 users, `~$1,080/yr` at 100 users, `~$2,690/yr` at 500 users `[Verified Fact]`) and **Power BI Connector for Jira** (Alpha Serve / Tempo, `8,200+` installs `[Verified Fact]`) or **Custom Dashboards** apps.
* **WTP Classification:** **Strong**
  * *Proof:* Both categories have `4,300–8,200+` active paid installs `[Verified Fact]` with clear, documented functional regressions (60+ task ordering breaks, JQL filter export timeouts) that directly block weekly sprint kickoffs and executive BI refreshes.
* **Pricing Hypothesis (Atlassian Marketplace Seat-Tiered — Recommended: Pick ONE sharp Forge app first, e.g., Deterministic Epic/Issue Templates, then cross-sell BI Export):**
  * **1–10 Jira Users:** Free `[Verified Fact]`.
  * **25–100 Users:** $25–$85/mo ($300–$1,020/yr — matching/undercutting Deviniti's $270–$1,080/yr `[Verified Fact]`).
  * **250–1,000+ Users:** $180–$450/mo ($2,160–$5,400/yr).

### 3.2 Bottom-Up TAM / SAM / SOM Table

| Metric | Formula / Derivation | Value | Tag |
| :--- | :--- | :--- | :--- |
| **TAM** | ~12,500+ active installs across Issue Templates for Jira (`4,300+` `[Verified Fact]`) + Power BI Connector for Jira (`8,200+` `[Verified Fact]`) + adjacent Ronin/custom dashboard peers (~10,000 `[Bottom-Up Estimate]`) = ~22,500 orgs × $1,600/yr avg Marketplace ACV | **$36.0M / yr** | `[Bottom-Up Estimate]` |
| **SAM** | ~9,000 Jira Cloud orgs (25–1,000 seats) hitting template ordering bugs or BI connector breakage/price hikes (~40% of TAM) × $1,350/yr blended ARPU ($112.50/mo) | **$12.15M / yr** | `[Bottom-Up Estimate]` |
| **Year-1 SOM** | 1.0%–2.0% of SAM = **120–240 paying Jira Cloud instances** (Marketplace ASO for "Jira Issue Templates" + "Power BI Jira" keywords) × $1,350/yr ARPU | **$162,000 – $324,000 ARR** | `[Bottom-Up Estimate]` |

### 3.3 Retention Loop vs. Churn Risk
* **Recurring Retention Trigger:** Every sprint kickoff, onboarding checklist, release epic creation (templates), and daily/weekly scheduled Power BI/Tableau dataset refresh (BI export).
* **6-Month Fix-Once Churn Cliff Audit:** **Very Low Risk.** Templates are embedded in Jira project schemas and daily workflows; BI connectors feed live executive dashboards. Removal breaks downstream reporting and sprint rituals immediately.

### 3.4 Day-1 MoR Stack & Gross Margin
* **Recommended MoR:** **Native Atlassian Marketplace Billing (Forge Architecture — "Runs on Atlassian")**.
  * *Why:* **0% revenue share up to $1M lifetime revenue** `[Verified Fact]`, zero external payment integration needed, instant enterprise trust (data never leaves Atlassian Forge or minimal stateless export).
* **COGS Breakdown (per paid Jira instance/mo at $112.50 blended ARPU):**
  * Atlassian Marketplace fee (Forge <$1M lifetime): **$0** `[Verified Fact]`
  * Forge compute / lightweight stateless JSON/OData streaming worker: ~$1.00–$3.50/org/mo
  * **Total Variable COGS:** ~$1.00–$3.50/org/mo
* **Gross Margin:** **96.9% – 99.1%** (under $1M lifetime Forge tier; **~80%–82%** post-$1M at 17% Forge fee `[Verified Fact]`).

### 3.5 Scores (`0–10`)
* **Demand:** 8.5
* **Severity:** 8.0 *(broken 60-task Epic ordering and failed BI refreshes waste hours weekly)*
* **Frequency / Retention:** 9.5
* **Pricing / MoR:** 9.5 *(0% Forge fee up to $1M + Marketplace ASO)*
* **Tech Feasibility (1–2 devs):** 8.5 *(deterministic topological sort for Epic/subtask creation is clean, bounded scope)*
* **Timing:** 8.5

---

## 4. C11-CAND-11: EU Cyber Resilience Act (CRA) & CI/CD SBOM/VEX Enforcement Gap

**Wedge:** GitHub Action + SaaS compliance pipeline that auto-generates signed CycloneDX SBOMs, filters non-exploitable CVEs via VEX, tracks release drift, and exports ENISA Article 14 24h/72h reporting dossiers (live Sept 2026 mandate).

### 4.1 Buyer vs. User & WTP Signal Ladder
* **User:** Release Engineer, AppSec Engineer, or DevOps Lead maintaining GitHub Actions / GitLab CI pipelines.
* **Buyer (Card Swiper):** CTO, CISO, Head of Compliance, or Engineering VP at software/IoT/SaaS-connected-product vendors selling into the EU single market.
* **Replaced Budget Line:** Replaces manual compliance consulting hours (€5,000–€25,000/product), fragmented OSS gluing (Syft/Trivy + spreadsheets), or heavy enterprise ASPM/CRA suites (e.g., Chainguard/Snyk Enterprise at $15k–$50k+/yr).
* **WTP Classification:** **Moderate-to-Strong**
  * *Why:* **EU CRA Article 14 reporting obligations went live on September 11, 2026** `[Verified Fact]`, mandating **24-hour early warning** and **72-hour full notification** via ENISA's Single Reporting Platform (SRP) for actively exploited vulnerabilities and severe incidents `[Verified Fact]`. Full CE-marking/SBOM enforcement follows on December 11, 2027 `[Verified Fact]`. Urgent legal deadlines create real budget, though early-stage OSS/micro teams (<50 employees) seek free/cheap tooling first `[Verified Fact]`.
* **Pricing Hypothesis:**
  * **Free (OSS / Indie):** Public repos, basic CycloneDX SBOM generation on release tags.
  * **Pro ($49/mo):** Up to 5 private repos/products, automated VEX exploitability triage, signed SBOM archival (10-year CRA retention), release-drift alerts.
  * **Team / Compliance ($199/mo):** Up to 25 products, **ENISA Article 14 24h/72h dossier generator**, multi-CSIRT export templates, audit trail & Slack/PagerDuty SLA countdowns.

### 4.2 Bottom-Up TAM / SAM / SOM Table

| Metric | Formula / Derivation | Value | Tag |
| :--- | :--- | :--- | :--- |
| **TAM** | **615,272** manufacturers/products in EU CRA scope (European Commission Impact Assessment `[Verified Fact]`, 99.58% SMEs `[Verified Fact]`) × $1,200/yr blended compliance tooling ARPU | **$738.3M / yr** | `[Bottom-Up Estimate]` |
| **SAM** | ~60,000 medium-sized & agile software/connected-device SMEs (especially 50–249 employee firms carrying full CRA burden without dedicated AppSec teams `[Verified Fact]`, ~10% of EC scope) using GitHub/GitLab CI × $1,188/yr blended ARPU ($99/mo avg) | **$71.3M / yr** | `[Bottom-Up Estimate]` |
| **Year-1 SOM** | 0.17%–0.33% of SAM = **100–200 paying orgs** by Month 12 (GitHub Marketplace + CRA compliance SEO) × $1,176/yr ARPU | **$117,600 – $235,200 ARR** | `[Bottom-Up Estimate]` |

### 4.3 Retention Loop vs. Churn Risk
* **Recurring Retention Trigger:** Every tagged software release (continuous SBOM + VEX generation & drift diffing), daily CVE-to-SBOM rescanning (required to catch newly exploited CVEs within the 24-hour ENISA reporting clock `[Verified Fact]`), and multi-year SBOM archival.
* **6-Month Fix-Once Churn Cliff Audit:** **Low-Moderate Risk.** If it only generated a static SBOM once, users would churn. Because CRA requires **continuous vulnerability monitoring and 24h/72h reporting on newly discovered exploits** across shipped versions, daily CVE-to-archived-SBOM matching creates a genuine ongoing retention loop.

### 4.4 Day-1 MoR Stack & Gross Margin
* **Recommended MoR:** **Paddle** (`5% + $0.50`, 0% international card surcharge `[Verified Fact]`) or **Polar.sh** (`5% + $0.50` Starter / `3.8% + $0.40` Pro `[Verified Fact]`). Paddle is preferable for EU B2B buyers needing clean VAT invoices, reverse-charge handling, and wire/invoice options `[Verified Fact]`.
* **COGS Breakdown (per paid org/mo at $98 blended ARPU):**
  * Paddle MoR fee (`5% + $0.50`): ~$5.40
  * Optional LLM triage tokens (for VEX rationale drafting & ENISA 24h/72h summary generation, ~50k–150k tokens/org/mo): ~$0.50–$1.50
  * Database/object storage (archived CycloneDX/VEX JSONs + NVD/KEV/EPSS feed sync): ~$1.00–$2.00
  * **Total Variable COGS:** ~$6.90–$8.90/org/mo
* **Gross Margin:** **90.9% – 93.0%** (Passes `>=80%` threshold cleanly).

### 4.5 Scores (`0–10`)
* **Demand:** 7.5 *(rising fast as Sept 2026 Article 14 enforcement bites and Dec 2027 approaches)*
* **Severity:** 8.5 *(24h/72h statutory ENISA SLA + market-access risk)*
* **Frequency / Retention:** 8.0 *(every release + daily CVE/KEV monitoring)*
* **Pricing / MoR:** 8.0 *(Paddle EU B2B VAT invoicing)*
* **Tech Feasibility (1–2 devs):** 7.5 *(Syft/Trivy/CycloneDX wrappers + VEX + ENISA templates are very buildable; legal/compliance liability disclaimers required)*
* **Timing:** 9.0 *(Article 14 live Sept 11, 2026; full CRA Dec 11, 2027)*

---

## Final Recommendation for a 1–2 Person Team

1. **Best Immediate Cashflow & MoR Efficiency:** **C11-CAND-10 (Jira Issue Templates / BI Export Forge App)** followed by **C11-CAND-09**. Atlassian Marketplace's **0% revenue share up to $1M on Forge**, built-in enterprise procurement, and existing 4,300–10,000+ install incumbents with documented reliability regressions give a solo/duo team the cleanest path to **$150k–$300k+ Year-1 ARR** with >96% gross margins and zero external marketing/MoR overhead.
2. **Best Non-Marketplace SaaS Play:** **C11-CAND-11 (EU CRA SBOM/VEX + ENISA Article 14 Pipeline)** via **Paddle**. The Sept 11, 2026 live reporting deadline and Dec 11, 2027 full enforcement create an unavoidable compliance wedge with a natural daily CVE-rescanning retention loop.
3. **Caution on C11-CAND-03:** While HCP Terraform's March 2026 500-RUM cutoff creates real anger, DIY S3+OpenTofu alternatives cap WTP for pure state hosting; it only works if anchored on **continuous Slack/PR approval gates and secret-hygiene automation** using customer-owned runners to protect >90% gross margins.
