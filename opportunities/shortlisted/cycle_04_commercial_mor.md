# Cycle 04 — Commercial & MoR Evaluation Dossier

**Analyst Role:** `product-radar-commercial-mor`  
**Evaluation Date:** 2026-12-26  
**MoR Baseline:** Day-1 global Merchant-of-Record via **Paddle** (`5% + $0.50`), **Polar.sh** (`5% + $0.50` Starter; `$20–$400/mo` + `3.4%–3.8% + $0.30–$0.40` scaled), **Dodo Payments** (`4% + $0.40` US + `+1.5%` intl + `+0.5%` subs), **Shopify App Store** (`0%` on first `$1M` lifetime from Jan 1, 2025; `15%` above), or **Atlassian Marketplace Forge** (`0%` on first `$1M` lifetime; `16%–17%` above in 2026). *Lemon Squeezy is excluded (wound down).*

---

## Executive Commercial Ranking

| Rank | ID | Candidate | WTP | Year-1 SOM (Est.) | Churn Cliff Risk | Day-1 MoR Rail | Gross Margin | Avg Score |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **1** | **C4-CAND-10** | B2B Jira & Cross-Tool Sync (Forge) | **Strong** | `$288K–$576K` ARR | **Low** (infra lock-in) | Atlassian Marketplace (Forge `0%` <$1M) | `~92–95%` | **8.7 / 10** |
| **2** | **C4-CAND-09** | Shopify Theme/POS QA & Deterministic Chat | **Strong** | `$209K–$418K` ARR | **Low** (every edit/order) | Shopify App Store (`0%` <$1M) | `~90–94%` | **8.3 / 10** |
| **3** | **C4-CAND-02** | GitHub Actions macOS Runner & Cache Optimizer | **Moderate–Strong** | `$174K–$348K` ARR | **Low** (every CI PR) | Paddle / Polar.sh | `82–90%`* | **7.7 / 10** |
| **4** | **C4-CAND-05** | Vibe-Coded Apps & Supabase RLS Scanner | **Moderate** | `$116K–$232K` ARR | **High** (fix-once risk) | Polar.sh / Paddle | `~95%` | **7.2 / 10** |
| **5** | **C4-CAND-08** | Vercel Bandwidth & Renewal Bill Shield | **Weak–Moderate** | `$52K–$104K` ARR | **Severe** (migrate & cancel) | Polar.sh / Paddle | `~92%`** | **5.8 / 10** |

*\*C4-CAND-02 achieves `>=80%` gross margin ONLY if sold as a BYOC/cache control-plane SaaS (user pays AWS/MacStadium directly), NOT if reselling bare-metal macOS minutes.*  
*\*\*C4-CAND-08 achieves `~92%` margin only as an analyzer/config-generator; proxying egress destroys margins.*

---

## 1. C4-CAND-02 — GitHub Actions macOS Runner Cost & Billing Backlash

### Buyer vs. User & WTP Signal Ladder
- **User:** Mobile/iOS/macOS CI engineers, platform engineers maintaining `.github/workflows/*.yml`.
- **Buyer:** VP of Engineering, Engineering Manager, or DevOps Lead approving cloud/CI spend.
- **Budget Line Replaced:** GitHub Actions metered macOS runner overages (`$0.062/min` standard 3-core M1, `$0.077/min` 12-core Intel, `$0.102/min` 5-core M2 Pro `macos-latest-xlarge`, which burn plan allowances at a 10x multiplier vs. Linux `[Verified Fact]`) or competing managed runners like WarpBuild (`$0.08–$0.16/min` for M4/M5 Pro `[Verified Fact]`).
- **WTP Classification:** **Moderate–Strong**. Teams already paying `$300–$3,000+/mo` in GitHub Actions macOS minutes have proven budget and direct ROI math. However, solo indie iOS devs on free tiers will not pay.

### Pricing Hypothesis
- **Free:** `100` cached build optimizations / month or 1 repo BYOC runner agent (solo OSS).
- **Pro (`$29/mo`):** Up to 5 concurrent macOS cache/BYOC runners, Xcode DerivedData/CocoaPods/SPM/Docker layer S3-compatible remote cache, Slack spend alerts.
- **Team (`$99/mo`):** Unlimited org repos, ephemeral Mac runner autoscaling (AWS EC2 Mac / MacStadium / Orka BYOC), per-workflow cost attribution, priority support.

### Bottom-Up TAM / SAM / SOM Table

| Metric | Formula & Assumptions | Value | Tag |
| :--- | :--- | :--- | :--- |
| **Platform Universe** | GitHub total developers: `225M+` (`81%` activity in private repos); `4.7M+` paid Copilot subscribers | `225M+` devs / `~500K+` paying orgs | `[Verified Fact]` / `[Bottom-Up Estimate]` |
| **TAM** | Estimated `~120,000` active paying GitHub orgs running iOS/macOS/React Native CI pipelines × `$588/yr` blended ARPU (`$49/mo`) | `$70.56M / yr` | `[Bottom-Up Estimate]` |
| **SAM** | `120,000` orgs × `25%` reachable segment (orgs hitting >`$100/mo` macOS Action bills, not locked into self-hosted enterprise Jenkins) × `$588/yr` | `$17.64M / yr` (`30,000` orgs) | `[Bottom-Up Estimate]` |
| **Year-1 SOM** | `1.0%–2.0%` of reachable SAM (`300–600` paying orgs) × `$580/yr` blended ARPU | `$174,000 – $348,000 ARR` | `[Bottom-Up Estimate]` |

### Retention Loop vs. Churn Risk
- **Recurring Trigger:** Every `git push` and PR on iOS/macOS repos triggers Xcode builds and cache reads/writes. Removing the `runs-on:` / cache action immediately slows builds by 3–5x and spikes the GitHub bill back up.
- **6-Month Fix-Once Churn Cliff:** **Low.** Unlike a one-time audit, CI caching and runner orchestration are continuous operational dependencies.
- **Primary Churn Risk:** GitHub cutting macOS prices again or native GitHub `actions/cache` improving Xcode speed, or AWS EC2 Mac 24-hour minimum host allocation frustrating small-team BYOC economics.

### Day-1 MoR Stack & Gross Margin
- **MoR Rail:** **Paddle** (`5% + $0.50`, best for B2B engineering invoices/procurement) or **Polar.sh** (`$20/mo + 3.8% + $0.40` Pro tier for dev-tool self-serve).
- **Variable COGS/user/mo:**
  - *If Control-Plane + Cache SaaS (user brings AWS/MacStadium/R2 bucket or uses compressed cache):* `~$2–$5/org/mo` (webhook orchestration, telemetry DB, light cache metadata) → **83%–90% gross margin** at `$29–$99/mo`.
  - *Warning — If Reselling Raw macOS Minutes:* Apple's 24-hour minimum EC2 Mac host lease or colocation capex creates `40%–65%` COGS unless utilization exceeds `75%+` across timezones. **Do not resell raw Mac minutes on Day 1; sell the cache + BYOC orchestrator.**

### Scores (`0–10`)
- **Demand:** 8 | **Severity:** 8 | **Frequency/Retention:** 9 | **Pricing/MoR:** 7 | **Tech Feasibility:** 7 | **Timing:** 7  
- **Composite:** **7.7 / 10**

---

## 2. C4-CAND-05 — Vibe-Coded Apps & Supabase RLS / Service-Role Secret Leaks

### Buyer vs. User & WTP Signal Ladder
- **User:** Indie builders, solo founders, and product engineers shipping apps via Lovable, Cursor, Bolt, or Claude Code.
- **Buyer:** Same builder (prosumer) or agency/startup CTO auditing client/production apps before launch.
- **Budget Line Replaced:** Ad-hoc security audits (`$500–$2,500`), manual pentesting, or Supabase incident cleanup.
- **WTP Classification:** **Moderate.** Pain is visceral *after* a leak hits HN/X, and Lovable (`8M+` users, `60M+` projects `[Verified Fact]`) + Supabase (`~10M` developers, `60%–70%` of new DBs initiated via AI tools `[Verified Fact]`) provide massive top-of-funnel. However, most vibe-coded projects are hobbyist/pre-revenue (`$0` willingness to pay for recurring SaaS).

### Pricing Hypothesis
- **Free:** 1-time live URL + public repo scan showing exposed table names & leaked `service_role` key alert (lead-gen hook).
- **Pro (`$19/mo`):** Continuous GitHub PR + live-URL monitoring for up to 3 Supabase projects, 1-click RLS SQL migration PRs, bundle secret scanner, Slack/email alerts.
- **Team / Agency (`$49/mo`):** Up to 15 projects, CI/CD GitHub Action gate (blocks deploy on missing RLS or exposed keys), white-label client security certificate/report.

### Bottom-Up TAM / SAM / SOM Table

| Metric | Formula & Assumptions | Value | Tag |
| :--- | :--- | :--- | :--- |
| **Platform Universe** | Supabase: `~10M` registered developers `[Verified Fact]`; Lovable: `8M` users `[Verified Fact]`; Cursor: `1M+` DAUs `[Verified Fact]` | `~10M` Supabase devs | `[Verified Fact]` |
| **TAM** | Estimated `~500,000` commercial/production Supabase projects built with AI tools × `$228/yr` (`$19/mo`) | `$114.0M / yr` | `[Bottom-Up Estimate]` |
| **SAM** | `500,000` production projects × `10%` reachable segment (teams/agencies with live user PII/Stripe billing that care about compliance) × `$278/yr` blended ARPU | `$13.9M / yr` (`50,000` buyers) | `[Bottom-Up Estimate]` |
| **Year-1 SOM** | `0.8%–1.6%` of reachable SAM (`400–800` paying accounts) × `$290/yr` blended ARPU | `$116,000 – $232,000 ARR` | `[Bottom-Up Estimate]` |

### Retention Loop vs. Churn Risk
- **Recurring Trigger:** Every time Lovable/Cursor/Claude Code generates a new Supabase migration or frontend component, it frequently forgets `ALTER TABLE ... ENABLE ROW LEVEL SECURITY` or leaks an env var. Continuous PR/deploy checks create an ongoing trigger.
- **6-Month Fix-Once Churn Cliff:** **HIGH RISK (Flagged).** If positioned purely as a `<60s` scanner + 1-click SQL fix, users will scan, apply the SQL migration, rotate their key, and **cancel in Month 1**. Retention depends entirely on enforcing CI/CD PR gating and post-deploy drift monitoring.
- **Platform Risk:** Supabase itself is adding built-in AI Security Advisor warnings in the dashboard, which could commoditize basic RLS alerts.

### Day-1 MoR Stack & Gross Margin
- **MoR Rail:** **Polar.sh** (`5% + $0.50` Starter; `$20/mo + 3.8% + $0.40` Pro) or **Dodo Payments** (`4% + $0.40` US + `+0.5%` subs) for fast indie/AI-builder checkout.
- **Variable COGS/user/mo:** `~$0.30–$0.80/user/mo` (lightweight HTTP/PostgREST probing, AST/regex JS bundle scanning, minimal LLM tokens for SQL migration generation) → **~95% gross margin** at `$19–$49/mo`.

### Scores (`0–10`)
- **Demand:** 8 | **Severity:** 8 | **Frequency/Retention:** 5 | **Pricing/MoR:** 7 | **Tech Feasibility:** 9 | **Timing:** 8  
- **Composite:** **7.2 / 10** *(penalized on Frequency/Retention due to fix-once churn cliff and free-tier hobbyist skew)*

---

## 3. C4-CAND-08 — Vercel / Managed PaaS Bandwidth & Renewal Bill Shock

### Buyer vs. User & WTP Signal Ladder
- **User:** Indie devs, frontend leads, startup engineers deploying Next.js/web apps on Vercel.
- **Buyer:** Startup founder or CTO getting hit with Vercel Pro (`$20/seat/mo`, `1 TB` included Fast Data Transfer, `$0.15/GB` overage = `$15/100GB` `[Verified Fact]`; or legacy `$40/100GB` tiers) or unexpected bot-crawl egress spikes.
- **Budget Line Replaced:** Vercel bandwidth overages or Cloudflare/WAF add-ons.
- **WTP Classification:** **Weak–Moderate.** Users angry about a `$200` Vercel bill are hyper-price-sensitive; they want to *eliminate* spend, not add another `$29–$49/mo` subscription on top.

### Pricing Hypothesis
- **Free:** Read-only Vercel bandwidth & bot-crawl egress audit (shows which routes/bots burn GBs).
- **Pro (`$19/mo`):** Automated Cloudflare edge caching + AI/scraper bot-shield rules + real-time spend-cap webhook alerts (auto-pauses or degrades non-essential assets before overage).
- **Migration Pass (`$49` one-time or `$39/mo`):** Automated Coolify/Hetzner/Cloudflare Pages migration blueprint & DNS cutover checklist.

### Bottom-Up TAM / SAM / SOM Table

| Metric | Formula & Assumptions | Value | Tag |
| :--- | :--- | :--- | :--- |
| **Platform Universe** | Vercel approaching `600,000` paying customers (Pro + Enterprise) `[Verified Fact]` | `600,000` paying accounts | `[Verified Fact]` |
| **TAM** | `600,000` paying Vercel accounts × `$228/yr` (`$19/mo`) | `$136.8M / yr` | `[Bottom-Up Estimate]` |
| **SAM** | `600,000` accounts × `5%` experiencing recurring/unpredictable bandwidth overages (not fixed-contract Enterprise) × `$228/yr` | `$6.84M / yr` (`30,000` accounts) | `[Bottom-Up Estimate]` |
| **Year-1 SOM** | `0.75%–1.5%` of reachable SAM (`225–450` paying accounts) × `$228/yr` | `$51,300 – $102,600 ARR` | `[Bottom-Up Estimate]` |

### Retention Loop vs. Churn Risk
- **Recurring Trigger:** Monthly billing cycle egress monitoring and bot-crawl blocking.
- **6-Month Fix-Once Churn Cliff:** **SEVERE (Flagged).** The "automated Coolify/Cloudflare migration tool" wedge is a **100% churn-on-success** product: the moment the user migrates off Vercel, they have zero reason to keep paying. Even the Cloudflare shield angle risks churn once the user sees their Cloudflare rules are static and working.

### Day-1 MoR Stack & Gross Margin
- **MoR Rail:** **Polar.sh** or **Paddle** (`5% + $0.50`).
- **Variable COGS/user/mo:** `~$0.50–$1.50/user/mo` (Vercel/Cloudflare API polling, log ingestion) → **~92% gross margin** at `$19/mo` *only* if using the customer's own Cloudflare account. If you proxy bandwidth yourself, egress COGS destroys margins.

### Scores (`0–10`)
- **Demand:** 7 | **Severity:** 6 | **Frequency/Retention:** 3 | **Pricing/MoR:** 5 | **Tech Feasibility:** 7 | **Timing:** 7  
- **Composite:** **5.8 / 10** *(severe fix-once churn cliff + price-sensitive buyer)*

---

## 4. C4-CAND-09 — Shopify Theme/POS/AI-Inbox & Storefront Breakage

### Buyer vs. User & WTP Signal Ladder
- **User:** Shopify store owners, e-commerce managers, and retail POS staff.
- **Buyer:** Shopify Merchant (directly approves charge inside Shopify Admin).
- **Budget Line Replaced:** Lost GMV from broken theme/checkout/POS updates, or expensive incumbent helpdesk/chat widgets (Gorgias `$10–$60+/mo`, Tidio `$29+/mo`).
- **WTP Classification:** **Strong.** Shopify merchants are proven software buyers with direct revenue attribution and `1-click` Shopify App Store billing.

### Pricing Hypothesis
*(Focusing on the stronger recurring wedge: Pre-Publish Theme/POS QA & Snapshot Rollback Guard, or Deterministic Human-First Store Chat/FAQ)*
- **Free / Trial:** 7-day or 14-day free trial (or free up to 100 chat sessions / 2 theme snapshots per month).
- **Growth (`$29/mo`):** Automated pre-publish storefront & cart/checkout smoke tests on every theme/app change, instant 1-click theme/config snapshot rollback, OR deterministic human-first FAQ/order-lookup chat widget (zero forced AI hallucinations).
- **Plus / Multi-Store (`$79/mo`):** Unlimited theme/POS regression checks, multi-location POS alert routing, Slack/email diffs.

### Bottom-Up TAM / SAM / SOM Table

| Metric | Formula & Assumptions | Value | Tag |
| :--- | :--- | :--- | :--- |
| **Platform Universe** | `2.1M – 2.8M` vetted active live Shopify stores globally (`$378.4B` GMV in 2025) `[Verified Fact]` | `~2.45M` active stores | `[Verified Fact]` |
| **TAM** | `2,450,000` active stores × `$348/yr` (`$29/mo`) | `$852.6M / yr` | `[Bottom-Up Estimate]` |
| **SAM** | `2,450,000` stores × `15%` active commercial stores spending `$100+/mo` on Shopify apps & custom themes (`~367,500` stores) × `$348/yr` | `$127.9M / yr` | `[Bottom-Up Estimate]` |
| **Year-1 SOM** | Shopify App Store organic ASO funnel: `~3,000–6,000` installs × `20%` trial-to-paid = `600–1,200` paying stores × `$348/yr` | `$208,800 – $417,600 ARR` | `[Bottom-Up Estimate]` |

### Retention Loop vs. Churn Risk
- **Recurring Trigger:** Every theme edit, Shopify OS update, third-party app install, or customer order/FAQ inquiry triggers the product. Storefronts are live 24/7; merchants rarely uninstall working protection or live chat widgets.
- **6-Month Fix-Once Churn Cliff:** **Low.** Both wedges (continuous theme QA/rollback and live storefront chat) are ongoing operational utilities.
- **Churn Risk:** Store closure churn (high among very small dropshippers — mitigate by targeting established `$10K+/mo` GMV stores).

### Day-1 MoR Stack & Gross Margin
- **MoR Rail:** **Shopify App Store Billing** (native).
  - **0% revenue share** on the first **$1,000,000 USD in lifetime gross app revenue** earned from Jan 1, 2025 onward `[Verified Fact]`.
  - **15%** revenue share only after crossing `$1M` lifetime `[Verified Fact]`.
  - Handles global VAT/GST, invoicing, and payouts automatically.
- **Variable COGS/user/mo:** `~$1.50–$3.00/store/mo` (headless Playwright smoke tests on theme publish or lightweight deterministic widget CDN/DB) → **90%–94% gross margin** at `$29–$79/mo`.

### Scores (`0–10`)
- **Demand:** 8 | **Severity:** 8 | **Frequency/Retention:** 9 | **Pricing/MoR:** 10 | **Tech Feasibility:** 8 | **Timing:** 7  
- **Composite:** **8.3 / 10**

---

## 5. C4-CAND-10 — B2B Jira & Cross-Tool Sync Failures

### Buyer vs. User & WTP Signal Ladder
- **User:** Engineering Managers, Product Ops, Jira Admins, and cross-company partner teams.
- **Buyer:** Head of Engineering / IT Admin / Procurement (via existing Atlassian Marketplace billing relationship).
- **Budget Line Replaced:** Incumbent Jira sync apps (e.g., Backbone Work Sync, Exocet, Exalate) or hours of manual copy-paste / broken Toggl time-log reconciliation.
- **WTP Classification:** **Strong.** Atlassian Marketplace buyers are B2B organizations accustomed to per-user/per-tier SaaS pricing (`$100–$1,000+/mo` per instance). Reliability failures in Backbone/Exocet/Toggl directly break sprint reporting and client billing.

### Pricing Hypothesis (Atlassian Per-User Tiered Cloud Billing)
- **Free:** Up to 10 Jira users (standard Atlassian Marketplace free tier for small teams, drives reviews & installs).
- **Standard (`$1.50/user/mo` or `~$45/mo` for 30 users; `$150/mo` for 100 users):** Forge-native Jira Cloud / JPD bi-directional sync, reliable Toggl worklog connector, automated retry queues, zero manual version-sync halts.
- **Enterprise (`$2.50/user/mo` or `~$250–$500/mo`):** Multi-instance field mapping, audit logs, SLA alerts, SOC2/Atlassian Runs-on-Atlassian compliance badge.

### Bottom-Up TAM / SAM / SOM Table

| Metric | Formula & Assumptions | Value | Tag |
| :--- | :--- | :--- | :--- |
| **Platform Universe** | Atlassian serves `300,000+` organizations globally (`250,000+` running Jira) `[Verified Fact]` | `250,000+` Jira orgs | `[Verified Fact]` |
| **TAM** | `250,000` Jira orgs × `$1,200/yr` blended B2B app ARPU (`$100/mo` avg) | `$300.0M / yr` | `[Bottom-Up Estimate]` |
| **SAM** | `250,000` orgs × `12%` multi-instance Jira/JPD or Toggl-integrated teams (`30,000` orgs) × `$1,440/yr` (`$120/mo` avg) | `$43.2M / yr` | `[Bottom-Up Estimate]` |
| **Year-1 SOM** | `0.67%–1.33%` of reachable SAM (`200–400` paying orgs via Marketplace ASO) × `$1,440/yr` | `$288,000 – $576,000 ARR` | `[Bottom-Up Estimate]` |

### Retention Loop vs. Churn Risk
- **Recurring Trigger:** Every Jira issue creation, status transition, JPD idea link, and Toggl worklog entry depends on the sync engine. Once mapped across 2+ projects or partner orgs, switching costs are high.
- **6-Month Fix-Once Churn Cliff:** **Zero.** Sync is continuous, stateful operational infrastructure.

### Day-1 MoR Stack & Gross Margin
- **MoR Rail:** **Atlassian Marketplace Billing (Forge-native)**.
  - **0% revenue share** up to **$1,000,000 in lifetime revenue** for eligible Forge-built Cloud apps `[Verified Fact]`.
  - Above `$1M`, Forge rate is **16%–17%** in 2026 (vs. **20%–25%** penalty rate on legacy Connect apps `[Verified Fact]`).
  - Atlassian acts as full global MoR (handles enterprise POs, VAT/GST, procurement).
- **Variable COGS/org/mo:** `~$2–$6/org/mo` (Forge compute/storage quotas + lightweight sync queue) → **92%–95% gross margin** at `$45–$500/mo`.

### Scores (`0–10`)
- **Demand:** 8 | **Severity:** 8 | **Frequency/Retention:** 10 | **Pricing/MoR:** 10 | **Tech Feasibility:** 8 | **Timing:** 8 *(2026 Forge 0% incentive + Connect 25% fee hike)*  
- **Composite:** **8.7 / 10**

---

## Final Commercial Verdict

1. **Greenlight (Highest Commercial + MoR Fit):** **C4-CAND-10 (Jira Forge Sync)** and **C4-CAND-09 (Shopify Theme/POS QA & Deterministic Chat)**. Both leverage native **0% revenue-share MoR ecosystems up to $1M lifetime**, have **no fix-once churn cliff**, and command `90%+` gross margins.
2. **Conditional Greenlight:** **C4-CAND-02 (GitHub Actions macOS Cache/BYOC)** — viable *only* if built as a control-plane/cache SaaS (`$29–$99/mo`) on Paddle/Polar.sh, avoiding raw Mac hardware resale.
3. **Caution / Pivot Required:** **C4-CAND-05 (Supabase RLS Scanner)** must pivot from a 1-click scanner to a continuous GitHub PR/CI gate to avoid Month-1 churn.
4. **Kill / Avoid:** **C4-CAND-08 (Vercel Bandwidth/Migration)** fails the anti-churn check (severe fix-once cliff) and targets buyers trying to *cut* spend.
