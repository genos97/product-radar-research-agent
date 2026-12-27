# Cycle 04 — Competitor & Wedge Analysis Dossier

**Analyst:** `product-radar-competitor-wedge`
**Date:** 2026-12-26
**Scope:** 3-Layer Existence Check, Live Pricing & Review Verification, and 10x Wedge Audit across 5 shortlisted candidates.

---

## Executive Summary & Wedge Ranking

| Rank | Candidate ID | Name | Wedge Score | Evidence Confidence | Primary 10x Axis | Verdict |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| 1 | `C4-CAND-02` | GitHub Actions macOS Runner Cost & Billing Backlash | **7.5 / 10** | High | 1/5th Price (Flat Concurrency) + Newly Unlocked (Cirrus Exit) | **Viable** *if* positioned as flat-rate concurrency replacing Cirrus Runners (per-minute drop-in is crowded). |
| 2 | `C4-CAND-09` | Shopify Theme/POS/AI-Inbox & Storefront Breakage | **6.5 / 10** | High | 1/5th Price / Zero AI Seat-Tax + Speed | **Split Verdict:** Deterministic human-first chat widget is viable; Theme QA/rollback is killed by $0 native tools. |
| 3 | `C4-CAND-10` | B2B Jira & Cross-Tool Sync Failures | **6.0 / 10** | High | 1/5th Price (Zero Jira Seat-Tax) | **Crowded L1:** 5+ entrenched Marketplace rivals; viable only via flat-rate per-connection pricing + Forge-native JPD/Toggl niche. |
| 4 | `C4-CAND-08` | Vercel / Managed PaaS Bandwidth & Renewal Bill Shock | **5.5 / 10** | High | 10x Speed (1-Click Lock-in Refactor) | **Weak Wedge:** Free Cloudflare proxy + Coolify/Dokploy + OpenNext already cover 80% of the path. |
| 5 | `C4-CAND-05` | Vibe-Coded Apps & Supabase RLS / Service-Role Secret Leaks | **4.0 / 10** | High | None (Crowded) | **Kill / Pivot:** SupaGuard, Vibe App Scanner ($29/mo), Lovable built-in, and free Supabase Security Advisor already do this. |

---

## 1. C4-CAND-02: GitHub Actions macOS Runner Cost & Billing Backlash

### 3-Layer Competitor Matrix

| Competitor | Layer | Live Pricing | Verified Weakness / 1–3★ Complaints | Source URL |
| :--- | :--- | :--- | :--- | :--- |
| **Cirrus Runners** | Layer 1 (Direct) | $150/mo flat per concurrent runner (unlimited minutes) | **Closed new customer sign-ups in April 2026** after joining OpenAI; leaves teams stranded without flat-rate Apple Silicon. | [cirunners.org](https://cirunners.org) |
| **WarpBuild** | Layer 1 (Direct) | $0.08/min (6 vCPU M4/M5 Pro), $0.16/min (12 vCPU) | Metered per-minute billing still causes surprise overages for heavy iOS/Xcode monorepos; no flat-rate unlimited slot. | [warpbuild.com](https://warpbuild.com) |
| **Blacksmith** | Layer 1 (Direct) | $0.08/min (Apple Silicon M4); 3,000 free min/mo general tier | Per-minute metered billing (~same rate as GitHub's $0.062–$0.102/min); free minutes burn quickly on macOS builds. | [blacksmith.sh](https://blacksmith.sh) |
| **MacStadium / Orka** | Layer 1 (Direct) | $109/mo (M2.S), $149/mo (M4.S), $299–$349+/mo (M4 Pro); Orka from $79/node/mo | Requires managing bare-metal leases or Orka VM clusters; not a 1-line `<3 min` GitHub App install. | [macstadium.com](https://macstadium.com) |
| **Scaleway Apple Silicon** | Layer 1 (Direct) | €149/mo (M4-S), €199/mo (M4-M), €335/mo (M4-XL); 24h minimum rule | EU-only (France); manual SSH/VNC setup and `./run.sh` runner registration required. | [scaleway.com](https://scaleway.com) |
| **Runs-on / Ubicloud / BuildJet** | Layer 1 (Adjacent) | Runs-on (AWS EC2), Ubicloud ($0.00125/min Linux) | **No macOS support** (Runs-on/Ubicloud are Linux-only; **BuildJet shut down March 31, 2026**). | [runs-on.com](https://runs-on.com) / [ubicloud.com](https://ubicloud.com) |
| **`actions/cache` + `cirruslabs/tart` + `orka-actions-runner`** | Layer 2 (Plugins/Actions) | Free OSS GitHub Actions / CLI | Requires self-hosted Mac hardware and manual Tart/Orka VM lifecycle orchestration; cache misses still burn 10x GitHub minutes. | [github.com/actions/cache](https://github.com/actions/cache) |
| **GitHub-Hosted macOS / Desk Mac mini** | Layer 3 (Free/Default) | $0.062–$0.102+/min (10x minute multiplier); $50–$200 Upwork setup | 2,000 free GitHub minutes = only 200 macOS minutes; desk Mac minis suffer single-point-of-failure power/network outages and stale state. | [docs.github.com](https://docs.github.com/en/billing/managing-billing-for-your-products/managing-billing-for-github-actions/about-billing-for-github-actions) |

### Exact 10x Wedge Statement
> **Note on Proposed Wedge:** A generic per-minute `runs-on` drop-in at ~$0.08/min is **already commoditized** by WarpBuild and Blacksmith.
> **True 10x Wedge:** A **flat-rate, unlimited-minute Apple Silicon M4 concurrency runner ($99–$149/mo per slot) with 1-line `runs-on` drop-in and persistent NVMe Xcode/DerivedData caching**, directly filling the **April 2026 Cirrus Runners market exit** and cutting heavy CI bills by **5x–10x** vs. GitHub's metered 10x multiplier.

### Switching Trigger & Switching Cost
* **Switching Trigger:** (1) April 2026 closure of Cirrus Runners to new customers forces iOS/macOS teams to scramble for a flat-rate alternative; (2) shock invoices when a single PR loop burns through GitHub's 10x macOS minute multiplier at $0.062–$0.102/min.
* **Switching Cost:** Near-zero (`<3 min`). Install GitHub App, swap `runs-on: macos-14` to `runs-on: <provider>-m4`, and bill via MoR without leasing bare-metal Mac minis or configuring Tart/Orka.

### Score & Confidence
* **Wedge Score:** `7.5 / 10` *(Drops to `3.0 / 10` if priced per-minute instead of flat-rate concurrency)*
* **Evidence Confidence:** `High`

---

## 2. C4-CAND-05: Vibe-Coded Apps & Supabase RLS / Service-Role Secret Leaks

### 3-Layer Competitor Matrix

| Competitor | Layer | Live Pricing | Verified Weakness / 1–3★ Complaints | Source URL |
| :--- | :--- | :--- | :--- | :--- |
| **Vibe App Scanner (VAS)** | Layer 1 (Direct) | 7-day free trial; **$29/mo** (Go), **$49/mo** (Pro) | Already scans live URLs, GitHub repos, and ZIPs for Supabase RLS & Next.js actions; automated scans miss ~50% of multi-tenant business-logic flaws. | [vibeappscanner.com](https://vibeappscanner.com) |
| **SupaGuard** | Layer 1 (Direct) | Free launch tier + paid plans | Already crawls JS bundles for leaked `anon`/`service_role` keys, maps RLS policies, and detects exposed PII/PCI. | [supaguard.pro](https://supaguard.pro) |
| **Manual Supabase Security Audits** | Layer 1 (Direct) | **$750 – $5,000+** fixed-price | Too expensive and slow (days/weeks) for hobbyist Lovable/Cursor builders. | [pulore.com](https://pulore.com) |
| **Lovable Built-In Security Scan** | Layer 2 (Platform) | Bundled in Free / **$25/mo** Pro / **$50/mo** Business | Runs automatically before publish; checks table RLS existence but cannot logic-check tenant isolation or Edge Function auth trust. | [lovable.dev](https://lovable.dev) |
| **SupaGuard GitHub Action** | Layer 2 (Plugin/Action) | `.github/workflows/supaguard.yml` (via SupaGuard token) | Requires CI workflow setup; static/surface checks only. | [supaguard.pro](https://supaguard.pro) |
| **Supabase Security Advisor / DB Linter** | Layer 3 (Free Default) | **$0** (Built-in across all plans, Studio UI + `supabase db advisors` CLI + Management API) | Flags `0013 rls disabled in public`, `0024 permissive rls policy`, `0015 rls references user metadata` with direct SQL fix snippets—completely free. | [supabase.com](https://supabase.com/docs/guides/database/postgres/row-level-security) |

### Exact 10x Wedge Statement
> **Wedge Audit Failure:** The proposed `<60s live URL + GitHub repo scanner` for exposed Supabase tables and `service_role` keys is **not 10x**—it is already directly served by **SupaGuard**, **Vibe App Scanner ($29/mo)**, **Lovable's built-in pre-publish scanner**, and **Supabase's own $0 Security Advisor (`supabase db advisors`)**. To survive, it would need to pivot to an **adversarial multi-tenant JWT simulator** that creates two synthetic test accounts and proves cross-tenant read/write isolation via an auto-opened GitHub PR.

### Switching Trigger & Switching Cost
* **Switching Trigger:** Viral Reddit/HN post-mortems of vibe-coded apps leaking user tables or OpenAI/Stripe keys via `VITE_SUPABASE_SERVICE_ROLE_KEY`.
* **Switching Cost:** Very low to try a free URL scan, **but retention and willingness-to-pay are near zero** once users realize Supabase Security Advisor is free and Lovable already runs a pre-publish check.

### Score & Confidence
* **Wedge Score:** `4.0 / 10` *(Red-ocean feature already bundled free by Supabase & Lovable)*
* **Evidence Confidence:** `High`

---

## 3. C4-CAND-08: Vercel / Managed PaaS Bandwidth & Renewal Bill Shock

### 3-Layer Competitor Matrix

| Competitor | Layer | Live Pricing | Verified Weakness / 1–3★ Complaints | Source URL |
| :--- | :--- | :--- | :--- | :--- |
| **Vercel Pro** | Layer 1 (Incumbent) | **$20/seat/mo** + 1 TB Fast Data Transfer; **$0.15/GB** overage + **$0.06+/GB** Fast Origin Transfer | Sudden bot-crawl/viral egress spikes trigger brutal overage bills; seat-tax scales per developer. | [vercel.com/pricing](https://vercel.com/pricing) |
| **Coolify Cloud / Self-Hosted** | Layer 1 (Direct) | **$0** OSS self-hosted (on $10–$40/mo Hetzner VPS) or paid Cloud tier | Requires managing your own VPS, backups, and refactoring Vercel KV/Blob/Postgres/Edge Middleware. | [coolify.io](https://coolify.io) |
| **Cloudflare Workers + OpenNext** | Layer 1 (Direct) | **$0** egress on Cloudflare Free/Paid Workers | Requires integrating `@opennextjs/cloudflare` adapter and debugging Workers runtime incompatibilities. | [opennext.js.org](https://opennext.js.org) |
| **Dokploy** | Layer 2 (OSS PaaS) | **$0** OSS (lightweight VPS deployment) | Same manual refactor burden for Vercel-proprietary primitives (`/_next/image`, Vercel Blob/KV). | [dokploy.com](https://dokploy.com) |
| **Cloudflare DNS Proxy + `output: 'standalone'`** | Layer 3 (Free Workaround) | **$0** (Cloudflare Free DNS + Docker/Nginx); $50–$300 Upwork migration gigs | Proxying Vercel via Cloudflare hits SSL/routing-loop issues and **does not cache dynamic SSR / Server Actions**. | [cloudflare.com](https://cloudflare.com) |

### Exact 10x Wedge Statement
> A **1-click Vercel-to-Cloudflare/Coolify eject tool** that automatically rewrites Vercel-exclusive lock-in (`@vercel/kv`, `@vercel/blob`, `next/image` loader, Edge Middleware) into portable S3/Redis/OpenNext primitives and deploys to zero-egress infrastructure in `<3 min`, turning a 2-day DevOps refactor into an instant exit ramp.

### Switching Trigger & Switching Cost
* **Switching Trigger:** Receiving a $400–$3,000+ Vercel "Fast Data Transfer" overage invoice from AI scraper bots or a 3x Enterprise renewal quote.
* **Switching Cost:** **Moderate-to-High.** Teams with 1–2 apps on a $20–$100/mo Vercel bill refuse to migrate because engineering time > savings; only teams with $300+/mo egress bills or multi-seat teams feel enough pain to switch, and many already use `@opennextjs/cloudflare` or Coolify directly.

### Score & Confidence
* **Wedge Score:** `5.5 / 10` *(Pain is real, but free Layer 2/3 exits—Cloudflare proxy, OpenNext, Coolify, Dokploy—capture most technical buyers)*
* **Evidence Confidence:** `High`

---

## 4. C4-CAND-09: Shopify Theme/POS/AI-Inbox & Storefront Breakage

### 3-Layer Competitor Matrix

| Competitor | Layer | Live Pricing | Verified Weakness / 1–3★ Complaints | Source URL |
| :--- | :--- | :--- | :--- | :--- |
| **Gorgias** | Layer 1 (Direct) | **$40/mo** (50 tickets), **$90/mo** (300), **$550/mo** (2,000), **$1,430/mo** (5,000); +$0.36–$0.40/extra ticket & ~$1.00+/AI resolution | 1★ reviews (~10%) slam **"double-billing"** where AI Agent resolutions cost ~$1+ *and* count against monthly ticket caps, plus steep tier jumps. | [gorgias.com](https://gorgias.com) |
| **Tidio** | Layer 1 (Direct) | **$0** (50 chats), **$39/mo** Starter, **$75–$350+/mo** Growth | 1★ reviews (~4%) cite **surprise auto-upgrades** during holiday traffic spikes that don't auto-downgrade, plus confusing human vs. Lyro AI caps. | [tidio.com](https://tidio.com) |
| **Rewind Backups** | Layer 1 (Direct) | **$19/mo+** (scales by monthly order volume) | 1★ reviews (~5%) cite **legacy price hikes (>2x)** without clear warning and billing persisting after Shopify uninstall. | [rewind.com](https://rewind.com) |
| **Shopify Inbox** | Layer 2 (Native App) | **$0** (Free native Shopify app) | 1★ reviews cite **forced Shop app sign-in gates** blocking guest buyers, **AI drafting locking human agents out**, no automated "Away" hours, and rigid widget styling. | [apps.shopify.com](https://apps.shopify.com) |
| **OOTS Theme Updater & Backups** | Layer 2 (Shopify App) | **$0** Free / **$4/mo** Paid | Theme-specific; does not cover chat or general storefront QA. | [apps.shopify.com](https://apps.shopify.com) |
| **Shopify `Actions > Duplicate` & Liquid History** | Layer 3 (Free Default) | **$0** (Built-in Shopify Admin) | Manual 1-click theme duplication + "Older versions" Liquid file rollback handles 90% of theme breakage for free. | [shopify.com](https://shopify.com) |

### Exact 10x Wedge Statement
> * **Sub-Idea A (Deterministic Human-First Chat Widget):** A **$19/mo flat-rate** Shopify App Store chat & FAQ widget with **zero AI auto-replies, zero Shop login gates, and automated business-hours routing**, eliminating Gorgias/Tidio's $75–$550/mo AI double-billing and Shopify Inbox's human-lockout bugs.
> * **Sub-Idea B (Theme QA & Rollback):** **Rejected**—Shopify's native $0 `Duplicate` + Liquid version history and OOTS ($4/mo) leave no 10x gap.

### Switching Trigger & Switching Cost
* **Switching Trigger:** Merchant loses high-intent guest checkout leads due to Shopify Inbox's Shop login wall / AI lockout, or gets hit by a $350–$550/mo Tidio/Gorgias overage bill after BFCM traffic.
* **Switching Cost:** Low (`<3 min`). 1-click Shopify App Store install + Theme App Embed toggle (no Liquid file mutation, zero uninstall residue), billed directly via Shopify Billing API.

### Score & Confidence
* **Wedge Score:** `6.5 / 10` *(For Deterministic Chat Widget; `3.0 / 10` for Theme QA/Rollback)*
* **Evidence Confidence:** `High`

---

## 5. C4-CAND-10: B2B Jira & Cross-Tool Sync Failures

### 3-Layer Competitor Matrix

| Competitor | Layer | Live Pricing | Verified Weakness / 1–3★ Complaints | Source URL |
| :--- | :--- | :--- | :--- | :--- |
| **Backbone Work Sync (K15t)** | Layer 1 (Direct) | Atlassian Marketplace **total Jira user-tier pricing** | **Seat-tax penalty:** Must pay for *every* user on the Jira instance even if only 5 people use sync; manual version-sync halts. | [marketplace.atlassian.com](https://marketplace.atlassian.com/apps/1215199/com.k15t.backbone.backbone-issue-sync?tab=reviews) |
| **Elements Copy & Sync (Exocet)** | Layer 1 (Direct) | Atlassian Marketplace **total Jira user-tier pricing** | Aggressive enterprise seat-tier cost scaling; learning curve on nested subtask/epic hierarchies. | [marketplace.atlassian.com](https://marketplace.atlassian.com/apps/1211111/com.valiantys.jira.plugins.exocet.jira-plugin-exocet-pro?tab=reviews) |
| **Exalate** | Layer 1 (Direct) | Outcome / active-synced-item tiers | **Steep learning curve** requiring Groovy scripting for custom logic; support delays on edge-case script failures. | [exalate.com](https://exalate.com) |
| **Unito** | Layer 1 (Direct) | Subscription / active flow & volume tiers | Rigid on hyper-custom Jira workflows and deep subtask hierarchies; cost scales quickly with flow volume. | [unito.io](https://unito.io) |
| **Getint** | Layer 1 (Direct) | Atlassian Marketplace **total Jira user-tier pricing** | UI bugs during major updates; setup friction on non-standard custom fields; same full-instance seat-tax. | [getint.io](https://getint.io) |
| **Toggl Track (Firefox Add-on)** | Layer 2 (Extension) | **$0** extension (requires Toggl Free up to 5 users or paid team tiers) | **3.9★ rating** on Mozilla AMO; users report sync lags on connectivity drops and broken UI placement after tool updates. | [addons.mozilla.org](https://addons.mozilla.org/en-US/firefox/addon/toggl-button-time-tracker/reviews/) |
| **Native Jira Automation / CSV** | Layer 3 (Free Default) | **$0** (Native Jira Automation rules) | Single-instance only (fails cross-instance/JPD sync without brittle webhooks); CSV/Upwork admin fixes ($50–$250) break on ongoing updates. | [atlassian.com](https://atlassian.com) |

### Exact 10x Wedge Statement
> A **Forge-native, zero-seat-tax Jira Cloud/JPD & Toggl worklog connector ($29–$49/mo flat per connection)** that eliminates full-instance Atlassian seat-tax (saving 5x–10x for 100+ user Jira sites where only 5–10 PMs sync) and replaces brittle Groovy scripts and browser-extension timers with server-side OAuth webhooks in `<3 min`.

### Switching Trigger & Switching Cost
* **Switching Trigger:** Atlassian Marketplace renewal shock when a 200-seat Jira org is forced to pay 200-user tier pricing for Backbone/Getint/Elements just to sync one JPD board, or when Firefox/Chrome DOM updates break Toggl time-log buttons.
* **Switching Cost:** Low-to-Moderate (`<3 min` OAuth install via Atlassian Marketplace Forge, though migrating complex existing Exalate Groovy rules requires a preset importer).

### Score & Confidence
* **Wedge Score:** `6.0 / 10` *(Strong 1/5th price seat-tax wedge, tempered by 5+ entrenched Layer 1 Marketplace incumbents)*
* **Evidence Confidence:** `High`
