# Cycle 4 Distribution & Crowd Attention Analysis

**Ranking (Zero-Ad-Budget Distribution Potential):**
1. **C4-CAND-05 (Vibe-Coded Apps & Supabase RLS / Service-Role Secret Leaks): 28/30**
2. **C4-CAND-02 (GitHub Actions macOS Runner Cost & Billing Backlash): 23/30**
3. **C4-CAND-09 (Shopify Theme/POS/AI-Inbox & Storefront Breakage): 22/30**
4. **C4-CAND-08 (Vercel / Managed PaaS Bandwidth & Renewal Bill Shock): 21/30**
5. **C4-CAND-10 (B2B Jira & Cross-Tool Sync Failures): 17/30**

| Candidate | Crowd Attention | Pull Distribution | Self-Serve Conversion | Total | Primary Bottleneck |
| :--- | :---: | :---: | :---: | :---: | :--- |
| **C4-CAND-05** | 10/10 | 9/10 | 9/10 | **28/30** | Builders may fix the leak privately without publishing the badge unless incentivized |
| **C4-CAND-02** | 7/10 | 8/10 | 8/10 | **23/30** | Private mobile repos hide PR check virality; requires 1-line YAML commit |
| **C4-CAND-09** | 7/10 | 7/10 | 8/10 | **22/30** | Theme/POS QA alone has `K ≈ 0`; `K > 0` depends on storefront chat widget attribution |
| **C4-CAND-08** | 8/10 | 7/10 | 6/10 | **21/30** | Read-only audit is fast, but DNS/Cloudflare/Coolify migration breaks `<3 min` fix |
| **C4-CAND-10** | 4/10 | 6/10 | 7/10 | **17/30** | Invisible backend sync middleware (`<= 4/10` demo penalty); declining HN velocity |

---

## C4-CAND-05: Vibe-Coded Apps & Supabase RLS / Service-Role Secret Leaks

- **Wedge:** `<60s` live URL + GitHub repo scanner probing unauthenticated Supabase REST/GraphQL tables and JS bundle `service_role`/API key leaks, generating 1-click RLS SQL migration fixes for Lovable/Cursor/Claude Code builders.

### 15-Second Silent Demo Script
- **Shot 1 (0–5s — Before):** User pastes a live Lovable/Cursor app URL into the scanner. Red alert cards pop up immediately: `"users table: 1,420 rows publicly readable (RLS OFF)"`, `"orders table: PII exposed"`, and `"CRITICAL: service_role key found in /assets/index.js"`.
- **Shot 2 (5–10s — 1-Click Action):** User clicks `"Connect GitHub & Generate 1-Click RLS Fix"`.
- **Shot 3 (10–15s — After):** Clean Postgres `CREATE POLICY` SQL migration PR opens automatically; live re-scan flashes green `"0 Exposed Tables / 0 Bundle Secrets"` with a copyable `"RLS Verified"` shield badge.

### Growth Loop Diagram & Bottleneck
- **Loop:** `[Builder ships vibe-coded app] -> [Scans URL & merges 1-click RLS fix PR] -> [Embeds "Supabase RLS Verified" badge in GitHub README / footer or shares audit card on X] -> [Other Lovable/Cursor/Indie builders click badge or post] -> [Scan their own app URL]`
- **Bottleneck:** Security-conscious builders who discover exposed PII may quietly merge the fix without sharing the audit card on social media; keeping the `"RLS Verified"` PR comment/README badge enabled by default on free scans preserves `K > 0`.

### Primary Pull Channel + Free-Tool Wedge
- **Marketplace ASO & Trend Evidence (`verify_trends_and_killcheck.py`):**
  - HN velocity for `"supabase rls"` is **rising** (`724` hits last 12m vs `486` prior 12m, `1.49x` YoY — highest developer mindshare in Cycle 4).
  - Note: Google Autocomplete for `"supabase rls alternative"` collides with medical `"restless leg syndrome"`, so SEO/ASO must target exact-intent phrases (`"supabase rls checker"`, `"lovable supabase security"`, `"supabase service_role key leak"`).
  - Target channels: GitHub Marketplace (`supabase rls scanner`, `secret scanner`), Chrome Web Store (`supabase security inspector`), Product Hunt / Show HN.
- **Free-Tool Wedge:** **Zero-Auth Live App URL Supabase RLS & Bundle Secret Scanner** (`/scan`) — requires no signup; returns exact exposed table names, row counts, and leaked client-bundle keys in `<60s`, then gates automated SQL PR generation & continuous monitoring behind paid signup.
- **Programmatic SEO & ORB Targets:** `/check/lovable-supabase-rls`, `/check/bolt-new-security-audit`, `/guides/fix-supabase-service-role-leak`. Launch on Show HN, `r/Supabase`, `r/cursor`, Lovable Discord, and X build-in-public threads.

### `<3 Min` Self-Serve Onboarding Path
1. **Click 1 (0:15):** Paste live app URL and click `"Scan Now"` (instant unauthenticated probe on public endpoints/JS bundle).
2. **Click 2 (1:00):** Click `"Connect GitHub (OAuth)"` and select the repo.
3. **Click 3 (2:15):** Click `"Open 1-Click RLS Fix PR"` -> verified Postgres RLS migration PR created and re-scan turns green.

- **Crowd Attention Score:** `10/10`
- **Pull Distribution Score:** `9/10`
- **Self-Serve Conversion Score:** `9/10`

---

## C4-CAND-02: GitHub Actions macOS Runner Cost & Billing Backlash

- **Wedge:** 1-line `runs-on` drop-in macOS CI runner & Xcode/Docker cache optimizer cutting `$0.062–$0.102/min` (`10x` multiplier) GitHub Actions macOS bills with `<3-min` GitHub App install and MoR billing.

### 15-Second Silent Demo Script
- **Shot 1 (0–5s — Before):** GitHub Actions billing screen shows `"macos-latest: 28m 14s | $2.88/run (10x multiplier)"` alongside a red `"Cache miss: Xcode DerivedData"` log.
- **Shot 2 (5–10s — 1-Click Action):** User installs the GitHub App and changes one line in `.github/workflows/ios.yml`: `runs-on: macos-latest` -> `runs-on: [self-hosted, mac-fast]`.
- **Shot 3 (10–15s — After):** Workflow reruns with warm Xcode/Docker cache; timer finishes at `"6m 02s"` and cost counter flips to `"$0.09/run (Saved 96%)"`.

### Growth Loop Diagram & Bottleneck
- **Loop:** `[iOS/macOS team switches runs-on in repo] -> [GitHub App posts build-time & cost-savings check on every PR] -> [External contributors, reviewers, & agency clients see "Built in 6m (Saved $2.79) via [Runner]" in PR checks] -> [Signup]`
- **Bottleneck:** Closed-source mobile teams rarely expose GitHub PRs to external engineers, limiting external `K > 0` spread to open-source repos, SDK maintainers, and mobile agencies.

### Primary Pull Channel + Free-Tool Wedge
- **Marketplace ASO & Autocomplete Evidence (`verify_trends_and_killcheck.py`):**
  - Google Autocomplete confirms active cost-driven search: `"github actions macos runner pricing"` -> `["github actions macos runner pricing", "github runner pricing", "github actions macos pricing", "github actions self hosted runner pricing"]`.
  - HN velocity for `"github actions macos runner"` is **rising** (`30` hits last 12m vs `16` prior 12m, `1.88x` YoY).
  - Target channels: GitHub Marketplace (`macos runner`, `faster github actions`, `xcode ci cache`), Swift/React Native/Flutter package ecosystems.
- **Free-Tool Wedge:** **GitHub Actions macOS Bill & Cache Waste Calculator** (`/tools/macos-runner-calculator`) — paste a public workflow YAML or enter monthly macOS build minutes to see exact `10x` multiplier overcharge vs. warm-cache runner cost.
- **Programmatic SEO & ORB Targets:** `/alternatives/github-actions-macos-runner-pricing`, `/guides/speed-up-xcode-github-actions-cache`, `/benchmarks/m4-macos-ci-runners`. Launch on Show HN, `r/iOSProgramming`, `r/reactnative`, and Expo/Flutter communities.

### `<3 Min` Self-Serve Onboarding Path
1. **Click 1 (0:30):** `"Install GitHub App"` (OAuth) and grant access to target repo(s).
2. **Click 2 (1:30):** Copy-paste the generated 1-line `runs-on:` snippet into `.github/workflows/*.yml` and commit.
3. **Click 3 (2:30):** Click `"Re-run Workflow"` -> live Apple Silicon build + cost-savings readout appears in dashboard.

- **Crowd Attention Score:** `7/10`
- **Pull Distribution Score:** `8/10`
- **Self-Serve Conversion Score:** `8/10`

---

## C4-CAND-09: Shopify Theme/POS/AI-Inbox & Storefront Breakage

- **Wedge:** Shopify App Store deterministic human-first store chat/FAQ widget (no forced AI auto-replies) or pre-publish theme/POS QA & snapshot rollback guard, billed Day 1 via Shopify App Store.

### 15-Second Silent Demo Script
- **Shot 1 (0–5s — Before):** Split screen. Left: Shopify Inbox traps a buyer in a broken AI auto-reply loop (`"I didn't understand that"`). Right: A post-edit storefront mobile view shows a broken `"Add to Cart"` button overlap.
- **Shot 2 (5–10s — 1-Click Action):** Merchant installs from Shopify App Store and clicks `"Enable Deterministic FAQ + Theme Snapshot Guard"`.
- **Shot 3 (10–15s — After):** Storefront chat snaps to clean instant order-lookup/FAQ buttons + direct human handoff; Theme Guard flashes `"Diff Checked — 1-Click Rollback Ready"` with a working checkout button.

### Growth Loop Diagram & Bottleneck
- **Loop:** `[Merchant enables deterministic storefront chat/FAQ widget] -> [Every shopper sees the live storefront widget with a subtle "Powered by [App]" link] -> [Other Shopify merchants & agencies browsing competitor stores click the badge] -> [Shopify App Store Install]`
- **Bottleneck:** If positioned solely as an internal pre-publish Theme/POS QA tool, external `K ≈ 0` because shoppers never see it; bundling or leading with the customer-facing deterministic chat/FAQ widget is required to keep `K > 0`.

### Primary Pull Channel + Free-Tool Wedge
- **Marketplace ASO & Autocomplete Evidence (`verify_trends_and_killcheck.py`):**
  - Google Autocomplete confirms switching & pricing intent: `"shopify inbox alternative"` -> `["shopify inbox alternatives", "can you have multiple shopify stores under one email", "shopify best alternative", "shopify email list"]`; `"shopify inbox pricing"` -> `["shopify inbox pricing", "shopify email pricing"]`.
  - HN velocity for `"shopify inbox"` is **stable** (`13` hits last 12m vs `15` prior 12m, `0.87x` YoY — expected since Shopify merchants search Shopify App Store and Google rather than HN).
  - Target channels: Shopify App Store (`shopify inbox alternative`, `no ai live chat`, `theme backup rollback`), Shopify Community forums.
- **Free-Tool Wedge:** **Free Storefront Mobile Checkout & Theme Breakage Checker** (`/tools/shopify-storefront-check`) — enter any `.myshopify.com` or custom store URL to test mobile Add-to-Cart tap targets, console errors, and chat widget load impact.
- **Programmatic SEO & ORB Targets:** `/alternatives/shopify-inbox-without-ai`, `/tools/shopify-theme-rollback-guard`, `/guides/fix-shopify-pos-theme-breakage`. Launch on Shopify App Store, `r/shopify`, and Shopify Partner/agency Slack groups.

### `<3 Min` Self-Serve Onboarding Path
1. **Click 1 (0:30):** Click `"Add App"` in Shopify App Store (1-click Shopify OAuth + native Shopify Billing).
2. **Click 2 (1:30):** Toggle `"Deterministic FAQ / Human Handoff"` or `"Take Theme Snapshot"` in embedded admin.
3. **Click 3 (2:30):** Click `"Preview on Live Storefront"` -> widget or pre-publish QA diff live on store data.

- **Crowd Attention Score:** `7/10`
- **Pull Distribution Score:** `7/10`
- **Self-Serve Conversion Score:** `8/10`

---

## C4-CAND-08: Vercel / Managed PaaS Bandwidth & Renewal Bill Shock

- **Wedge:** `<3-min` Vercel bandwidth & bot-crawl egress analyzer + automated Cloudflare/Coolify zero-egress shield/migration tool eliminating `$40/100GB` overages and `3x` renewal spikes.

### 15-Second Silent Demo Script
- **Shot 1 (0–5s — Before):** Vercel Usage dashboard flashes red: `"Fast Data Transfer: 3.5 TB ($1,400 overage at $40/100GB)"`, with an invoice spike alert.
- **Shot 2 (5–10s — 1-Click Action):** Founder pastes a read-only Vercel token and clicks `"Audit Bot Egress & Enable Zero-Egress Shield"`.
- **Shot 3 (10–15s — After):** Breakdown chart highlights `"74% AI Scrapers & Image Hotlinks"`, flips DNS/cache rules to Cloudflare/Coolify, and drops projected monthly egress bill from `"$1,400"` to `"$0"`.

### Growth Loop Diagram & Bottleneck
- **Loop:** `[Founder hit by PaaS bill shock] -> [Runs Bandwidth & Bot-Egress Analyzer] -> [Shares public "Why My Vercel Bill Spiked" breakdown card on X / HN] -> [Other founders see breakdown & click "Audit Your Egress"] -> [Signup]`
- **Bottleneck:** Unlike badges or PR checks, DNS/proxy/Coolify mitigation is private backend infrastructure; `K > 0` relies heavily on founders sharing shock-value audit cards during billing-spike events rather than ongoing product-output virality.

### Primary Pull Channel + Free-Tool Wedge
- **Marketplace ASO & Autocomplete Evidence (`verify_trends_and_killcheck.py`):**
  - Google Autocomplete confirms pricing pain: `"vercel bandwidth pricing"` -> `["vercel bandwidth pricing", "azure bandwidth pricing", "bandwidth sms pricing"]`.
  - HN velocity for `"vercel bandwidth"` is **rising** (`19` hits last 12m vs `10` prior 12m, `1.90x` YoY).
  - Target channels: Cloudflare Marketplace / Workers templates, Coolify community, GitHub / npm CLI (`npx vercel-egress-audit`).
- **Free-Tool Wedge:** **Vercel Bot-Egress & `$40/100GB` Overage Simulator** (`/tools/vercel-egress-audit`) — analyzes top bandwidth-consuming routes/assets and estimates exact savings from Cloudflare R2/Cache Rules or Coolify migration.
- **Programmatic SEO & ORB Targets:** `/alternatives/vercel-bandwidth-pricing`, `/guides/block-ai-bots-vercel-egress`, `/migrate/vercel-to-coolify-cloudflare`. Launch on Show HN, `r/nextjs`, `r/selfhosted`, and X indie-hacker threads.

### `<3 Min` Self-Serve Onboarding Path
1. **Click 1 (0:30):** Paste read-only Vercel API token (or upload usage CSV).
2. **Click 2 (1:30):** View automated route-by-route bot/media egress breakdown (`<3 min` Aha! on audit).
3. **Click 3 (2:45+):** Click `"Generate Cloudflare Shield / Coolify Blueprint"` (note: applying actual DNS/server changes takes >3 min, lowering conversion score vs. pure SaaS).

- **Crowd Attention Score:** `8/10`
- **Pull Distribution Score:** `7/10`
- **Self-Serve Conversion Score:** `6/10`

---

## C4-CAND-10: B2B Jira & Cross-Tool Sync Failures

- **Wedge:** Atlassian Marketplace Forge-native Jira Cloud/JPD sync & reliable Toggl worklog connector fixing manual version-sync halts and broken time-log syncs with `<3-min` OAuth install and Marketplace billing.

### 15-Second Silent Demo Script
- **Shot 1 (0–5s — Before):** Backbone Issue Sync screen shows `"Sync Halted: Manual Version Update Required"` alongside a red Toggl button throwing `"Worklog failed to sync to PROJ-84"`.
- **Shot 2 (5–10s — 1-Click Action):** Admin clicks `"Install Forge-Native Sync (OAuth)"` and maps `Project A <-> Project B` + Toggl workspace.
- **Shot 3 (10–15s — After):** Ticket status, comments, and `2.5h` Toggl worklog appear cleanly across both Jira Cloud projects with green `"Zero-Maintenance Forge Sync"` status.

### Growth Loop Diagram & Bottleneck
- **Loop:** `[Agency/B2B team connects cross-org Jira sync] -> [Partner org receives synced Jira tickets with "Synced via [App]" attribution] -> [Partner Jira admin clicks attribution link when configuring their own sync] -> [Atlassian Marketplace Install]`
- **Bottleneck:** Single-org syncs (JPD-to-Jira Software) and personal Toggl-to-Jira timers have `K ≈ 0` because no external company sees the output; only cross-company B2B syncs expose a new org. Additionally, backend sync status is visually dry (`<= 4/10` demo penalty).

### Primary Pull Channel + Free-Tool Wedge
- **Marketplace ASO & Autocomplete Evidence (`verify_trends_and_killcheck.py`):**
  - Google Autocomplete returned `0` suggestions across all 4 patterns (`alternative`, `pricing`, `best ... tool`, `how to automate`) for `"backbone issue sync"`.
  - HN velocity for `"backbone issue sync"` is **declining** (`7` hits last 12m vs `16` prior 12m, `0.44x` YoY).
  - Target channels: Atlassian Marketplace (`jira issue sync`, `jira product discovery sync`, `backbone alternative`), Firefox Add-ons & Chrome Web Store (`toggl jira sync`, `jira time tracker`).
- **Free-Tool Wedge:** **Jira Sync & Connect-to-Forge Readiness Checker** (`/tools/jira-sync-audit`) — checks whether an instance's current sync/time-tracking plugins are still on legacy Connect vs. Forge and estimates Marketplace tier cost.
- **Programmatic SEO & ORB Targets:** `/alternatives/backbone-issue-sync-jira`, `/alternatives/exocet-elements-copy-sync`, `/extensions/toggl-jira-cloud-worklog-fix`. Launch on Atlassian Community forums, `r/jira`, and Mozilla AMO / Chrome Web Store listings.

### `<3 Min` Self-Serve Onboarding Path
1. **Click 1 (0:30):** Click `"Get it now"` on Atlassian Marketplace (1-click Forge OAuth install).
2. **Click 2 (1:30):** Select source/target Jira projects (or authorize Toggl API token).
3. **Click 3 (2:30):** Click `"Test Sync 1 Issue"` -> live ticket & worklog mirrored cleanly.

- **Crowd Attention Score:** `4/10`
- **Pull Distribution Score:** `6/10`
- **Self-Serve Conversion Score:** `7/10`
