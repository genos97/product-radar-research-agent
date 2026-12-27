# Cycle 04 — Fatal Flaw Critic Report (`product-radar-fatal-flaw-critic`)

**Date:** 2026-12-26  
**Scope:** Independent zero-sycophancy adversarial teardown of the 5 Cycle 04 shortlisted candidates (`C4-CAND-02`, `C4-CAND-05`, `C4-CAND-08`, `C4-CAND-09`, `C4-CAND-10`).  
**Verification:** All pricing, changelogs, and free defaults independently cross-checked via live `search_web` and `HTTP 200` verification.

---

## Summary Verdicts

| Candidate | Verdict | Primary Blocker / Risk |
|---|---|---|
| **C4-CAND-02** (`GitHub Actions macOS Runner & Xcode Cache`) | **INVESTIGATE FURTHER** (Pre-Code Validation Required) | **P1:** GitHub cut hosted macOS prices up to 39% (`$0.062/min`); WarpBuild & Blacksmith already own `$0.08/min`; raw Mac minute resale fails `>=80%` margin. |
| **C4-CAND-05** (`Vibe-Coded Apps & Supabase RLS Scanner`) | **REJECT (P0)** | **P0:** Supabase Security Advisor (`$0`) + Lovable built-in scan + SupaGuard + Vibe App Scanner (`$29/mo`) already solve this; Month-1 fix-once churn cliff. |
| **C4-CAND-08** (`Vercel Bandwidth & Renewal Bill Shield`) | **REJECT (P0)** | **P0:** Cloudflare Free DNS/Proxy + OpenNext + Coolify/Dokploy (`$0`) solve >=80%; 100% churn-on-success cliff + price-cutting buyer. |
| **C4-CAND-09** (`Shopify Deterministic Storefront Chat Widget`) | **INVESTIGATE FURTHER** (Pre-Code Validation Required) | **P1:** Sub-Idea B (Theme QA) is **P0-killed** by `$0` native `Duplicate`; Sub-Idea A faces `$0` native Shopify Inbox. |
| **C4-CAND-10** (`B2B Jira & Cross-Tool Sync Failures`) | **INVESTIGATE FURTHER** (Pre-Code Validation Required) | **P1:** Atlassian Marketplace forbids flat per-connection pricing (requires user-tier or EAP User-Based Billing); 5+ entrenched rivals; `0` autocomplete; `0.44x` declining HN velocity. |

---

## 1. C4-CAND-02 — GitHub Actions macOS Runner Cost & Billing Backlash

- **Verdict:** `INVESTIGATE FURTHER (Pre-Code Validation Required)`
- **Graded Findings:**
  - **P1 (Incumbent Price Cut & Crowded Layer 1):** GitHub cut hosted runner prices by up to **39%** (`$0.062/min` for 3-core M1, `https://docs.github.com/en/billing/concepts/product-billing/github-actions`) and bundles `actions/cache@v4` free (`https://github.com/actions/cache`, 10 GB/repo). Meanwhile **WarpBuild** (`https://www.warpbuild.com/`) and **Blacksmith** (`https://www.blacksmith.sh/`) already offer `$0.08/min` M4 runners (Blacksmith adds a `40%` flex discount).
  - **P1 (Unit Economics Trap):** Reselling raw Apple Silicon minutes risks `40–65%` COGS due to AWS EC2 Mac 24-hour host minimums unless utilization stays `>75%`. Only a **BYOC control-plane + persistent NVMe/S3 Xcode `DerivedData` / `mtime` cache** (`$29–$99/mo`) preserves `>=82%` gross margin, unless filling **Cirrus Runners' April 2026 exit** (`https://cirruslabs.org/`, `https://cirunners.org/`) at high slot density.
  - **P2 (Private Repo Virality Cap):** Closed-source mobile repos hide PR check badges from external developers; `K > 0` relies on agencies and OSS SDKs.
- **Strongest Single Argument Against Building This:** GitHub's 39% price cut + WarpBuild/Blacksmith at `$0.08/min` + free `actions/cache@v4` leave minimal margin unless you decisively beat Xcode `DerivedData` `mtime` cache restore speed or win stranded Cirrus Runners flat-rate teams.
- **Exact Falsification Test:** Ship a 7-day landing page + **GitHub Actions macOS Bill & Cache Waste Calculator** + `$49/mo` Founding Team pre-order checkout via Paddle/Polar. **Pass:** `>= 5` paid team pre-orders in 7 days.

---

## 2. C4-CAND-05 — Vibe-Coded Apps & Supabase RLS / Service-Role Secret Leaks

- **Verdict:** `REJECT (P0)`
- **Graded Findings:**
  - **P0 (Incumbent Already Shipped Free):** **Supabase Security Advisor** (`supabase db advisors` CLI, Studio UI, Management API — `https://supabase.com/docs/guides/database/postgres/row-level-security`) is **$0 across all plans** and already flags `0013 rls disabled in public`, `0024 permissive rls policy`, and `0015 rls references user metadata` with SQL fix snippets. **Lovable** (`https://docs.lovable.dev/features/security`) also runs an automatic pre-publish security scan.
  - **P0 (Direct Layer 1 Saturation):** **SupaGuard** (`https://www.supaguard.pro/`) and **Vibe App Scanner** (`https://vibeappscanner.com/`, `$29–$49/mo`) already execute the exact `<60s` live URL + GitHub repo + JS bundle `service_role` key & RLS scan wedge.
  - **P1 (Month-1 Fix-Once Churn & Hobbyist WTP):** Most vibe-coded apps are pre-revenue hobby projects (`$0` WTP); users who fix an RLS policy cancel immediately.
- **Strongest Single Argument Against Building This:** You are building a `$19/mo` wrapper for checks that Supabase ships for `$0` natively and two dedicated competitors (`SupaGuard`, `Vibe App Scanner`) already sell.
- **Exact Falsification Test (Only if Pivoting):** Launch an **adversarial multi-tenant JWT simulator** (creates 2 synthetic users, proves cross-tenant read/write isolation, opens GitHub PR) with `$19/mo` Polar.sh checkout. **Pass:** `>= 5` paid signups (not free scans) in 7 days.

---

## 3. C4-CAND-08 — Vercel / Managed PaaS Bandwidth & Renewal Bill Shock

- **Verdict:** `REJECT (P0)`
- **Graded Findings:**
  - **P0 (Free Layer 2/3 Defaults Cover >=80%):** **Cloudflare Free DNS/Proxy + Bot Fight Mode + Cache Rules**, **OpenNext** (`@opennextjs/cloudflare`, `https://opennext.js.org/`), **Coolify** (`https://coolify.io/`, `$0` OSS), and **Dokploy** (`https://dokploy.com/`, `$0` OSS) already eliminate Vercel `$0.15/GB` Fast Data Transfer overages (`https://vercel.com/pricing`) for `$0`.
  - **P0 (Severe 100% Churn-on-Success + Negative WTP):** Buyers angry about a `$200` Vercel bill are trying to *cut* SaaS spend, not add a `$19–$39/mo` subscription. Once migrated off Vercel, retention drops to `0%`.
  - **P1 (`<3 min` Onboarding Failure):** A read-only egress audit finishes in `<3 min`, but refactoring `@vercel/kv`, `@vercel/blob`, Edge Middleware, and DNS takes >30 min to hours.
- **Strongest Single Argument Against Building This:** Every successful migration permanently churns the customer, and technical teams already use OpenNext or Coolify for `$0`.
- **Exact Falsification Test:** Offer a `$49` one-time Vercel-to-Cloudflare/OpenNext migration PR generator. **Pass:** `>= 10` paid checkouts in 7 days.

---

## 4. C4-CAND-09 — Shopify Theme/POS/AI-Inbox & Storefront Breakage

- **Verdict:** `INVESTIGATE FURTHER (Pre-Code Validation Required)` *(Strictly scoped to Sub-Idea A: Deterministic Human-First Storefront Chat & FAQ Widget; Sub-Idea B Theme QA/Rollback is **P0-killed** by Shopify's `$0` native `Duplicate` + Liquid history.)*
- **Graded Findings:**
  - **P1 (Free Native Default):** **Shopify Inbox** (`https://apps.shopify.com/inbox`) is **$0** across all Shopify plans. Small merchants tolerate its quirks unless Shop login gating or AI misfires visibly cost orders.
  - **P1 (Platform Risk):** Shopify could add a `"Disable AI"` toggle or remove forced Shop login gating in Shopify Inbox in a single update.
  - **P1 (Support Drag):** Storefront chat widgets attract theme-CSS compatibility tickets unless implemented cleanly via Shopify Theme App Embeds.
- **Strongest Single Argument Against Building This:** Competing against a `$0` native Shopify app limits paid demand to mid-market stores fleeing Gorgias (`$90–$550/mo`, `https://www.gorgias.com/pricing`) or Tidio (`$39–$350+/mo`, `https://www.tidio.com/pricing/`).
- **Exact Falsification Test:** Publish an interactive storefront widget demo + `$19/mo` Founding Merchant checkout (no AI auto-replies, zero Shop login wall). **Pass:** `>= 5` paid merchant commitments in 7 days.

---

## 5. C4-CAND-10 — B2B Jira & Cross-Tool Sync Failures

- **Verdict:** `INVESTIGATE FURTHER (Pre-Code Validation Required)`
- **Graded Findings:**
  - **P1 (Atlassian Marketplace Billing Contradiction):** Atlassian Marketplace (`https://developer.atlassian.com/platform/forge/`) **does not support flat `$29–$49/mo` per-connection pricing** for mainstream Cloud apps—it enforces instance-wide user-tier billing (or EAP User-Based Billing per granted user). Billing flat per-connection requires external MoR (Paddle), which forfeits the `0%` Forge Marketplace fee (`<$1M`) and native Marketplace checkout.
  - **P1 (Crowded Layer 1 + Weak Pull):** 5+ entrenched rivals (**Backbone Work Sync**, **Elements Copy & Sync**, **Exalate**, **Unito**, **Getint**; `https://marketplace.atlassian.com/apps/1215199/backbone-work-sync-for-jira-two-way-issue-sync`, `https://exalate.com/`, `https://unito.io/`) already dominate search, while Google Autocomplete returned `0` suggestions and HN velocity is declining (`0.44x` YoY).
  - **P1 (Zero Visual Virality):** Backend sync middleware scores `4/10` on crowd attention (`K ≈ 0` for single-org/Toggl syncs).
- **Strongest Single Argument Against Building This:** You cannot offer flat per-connection pricing inside Atlassian Marketplace Forge `0%` billing, and outside Marketplace you face Unito/Exalate with `0` organic search pull.
- **Exact Falsification Test:** Landing page offering external Paddle `$29/mo` flat-rate JPD/Jira + Toggl sync (or Forge EAP User-Based waitlist). **Pass:** `>= 5` paid team commitments from `>50`-seat Jira orgs in 7 days.
