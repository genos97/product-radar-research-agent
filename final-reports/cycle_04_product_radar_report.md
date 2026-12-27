# Cycle 4 Product Radar Report (Public Product & Distribution-First Pipeline)

> **Strict Integrity & Evidence Notice:**
> - **Zero application code** has been written.
> - **12 candidate clusters** evaluated across GitHub Actions/CI, Supabase/AI Builders, Vercel/PaaS, Shopify, Atlassian/Jira, WordPress, JetBrains, Datadog, MCP, and Browser Extensions.
> - **9 of 12 candidate clusters were KILLED** (7 in Phase 2 against the 5 Hard Gates; 2 in Phase 3 by the independent Fatal Flaw Critic, plus Sub-Idea B of `C4-CAND-09` — logged in [cycle_04_rejected.md](file:///c:/Users/vk7mm/Grind/startup-research/opportunities/rejected/cycle_04_rejected.md)).
> - **3 surviving opportunities** (`C4-CAND-02`, `C4-CAND-09`, `C4-CAND-10`) are scored below, with **`C4-CAND-02` (`77.3`)** and **`C4-CAND-09` (`75.6`)** clearing the `>= 70` Master Product Catalog threshold as **`INVESTIGATE FURTHER (Pre-Code Validation Required)`**.
> - All **25 cited canonical URLs** passed live `HTTP 200` verification on `2026-12-26` (zero `vertexaisearch` redirects).

---

## Executive Summary Table

| Rank | ID | Concept | Weighted Score (/100) | Evidence Confidence | Est. Year-1 SOM ARR | Day-1 MoR Stack | Verdict |
|---:|---|---|---:|---|---|---|---|
| 1 | **C4-CAND-02** | **GitHub Actions macOS Runner & Xcode Cache Optimizer** | **77.3** | `High` | `$174k–$348k` `[Bottom-Up Estimate]` | **Paddle** or **Polar.sh** (`$29–$99/mo`) | **INVESTIGATE FURTHER** (Pre-Code Validation) |
| 2 | **C4-CAND-09** | **Shopify Deterministic Human-First Storefront Chat & FAQ Widget** | **75.6** | `High` | `$209k–$418k` `[Bottom-Up Estimate]` | **Shopify App Store** (`0% <$1M`, `$19–$79/mo`) | **INVESTIGATE FURTHER** (Pre-Code Validation) |
| 3 | **C4-CAND-10** | **B2B Jira & Cross-Tool Sync** (Below Catalog 70-pt Bar) | **61.8** | `High` | `$288k–$576k` `[Bottom-Up Estimate]` | **Paddle** (`$29–$49/mo`) / Forge EAP | **INVESTIGATE FURTHER** (Below 70-pt Bar) |
| — | **C4-CAND-05** | Vibe-Coded Apps & Supabase RLS / Secret Scanner | **64.5** | `High` | — | — | **REJECT (P0)** |
| — | **C4-CAND-08** | Vercel Bandwidth & Migration Bill Shield | **56.8** | `High` | — | — | **REJECT (P0)** |

---

## Opportunity 1: GitHub Actions macOS Runner & Xcode Cache Optimizer (`C4-CAND-02`)

1. **Problem Being Solved:** GitHub Actions macOS runners charge `$0.062–$0.102+/min` (`https://docs.github.com/en/billing/concepts/product-billing/github-actions`) and burn included plan minutes at a **10x multiplier**, while `actions/cache@v4` (`https://github.com/actions/cache`) suffers 10 GB repo caps and Xcode `mtime` invalidation on fresh VMs. Meanwhile **Cirrus Runners** (`https://cirruslabs.org/`, `https://cirunners.org/`) closed to new customers in April 2026 after joining OpenAI, stranding teams seeking flat-rate Apple Silicon concurrency `[Verified Fact]`.
2. **Evidence & Source URLs (All HTTP 200 Verified):**
   - Cirrus Runners Exit (Apr 2026): `https://cirruslabs.org/`, `https://cirunners.org/` `[Verified Fact]`
   - Layer 1 Metered Competitors: **WarpBuild** (`https://www.warpbuild.com/`, `$0.08–$0.16/min` M4/M5 Pro) and **Blacksmith** (`https://www.blacksmith.sh/`, `$0.08/min` M4, `40%` flex discount) `[Verified Fact]`
   - Bare-Metal Baseline: **MacStadium** (`https://macstadium.com/`, `$109–$349+/mo`) `[Verified Fact]`
   - Rising HN velocity (`1.88x` YoY) and active Google Autocomplete (`"github actions macos runner pricing"`) `[Verified Fact]`.
3. **The 10x Wedge:** A **BYOC control-plane + persistent NVMe/S3 Xcode `DerivedData` (`mtime`-preserving) cache & flat-rate M4 concurrency orchestrator** (`$29–$99/mo`) with a 1-line `runs-on:` YAML swap, cutting heavy iOS CI bills without raw Mac minute resale COGS `[Unvalidated Hypothesis]`.
4. **15-Second Silent Demo & Distribution (`Att = 7/10`, `Dist = 8/10`, `Conv = 8/10`):**
   - **Demo:** `macos-latest: 28m 14s ($2.88/run)` -> 1-line `runs-on:` swap -> warm Xcode cache finishes in `6m 02s ($0.09/run)` with PR cost-savings check.
   - **Pull Channels:** GitHub Marketplace ASO, free **GitHub Actions macOS Bill & Cache Waste Calculator**, and `/alternatives/github-actions-macos-runner-pricing`.
5. **Commercial Sizing & Day-1 MoR:**
   - **TAM:** `$70.56M/yr` (`~120,000` active iOS/macOS GitHub orgs × `$588/yr`) `[Bottom-Up Estimate]`.
   - **SAM:** `$17.64M/yr` (`30,000` orgs hitting `>$100/mo` macOS Action bills) `[Bottom-Up Estimate]`.
   - **Year-1 SOM:** `$174,000–$348,000 ARR` (`300–600` orgs) `[Bottom-Up Estimate]`.
   - **MoR:** **Paddle** (`https://www.paddle.com/pricing`, `5% + $0.50`) or **Polar.sh** (`https://polar.sh/`). Gross margin `82–90%` as control-plane + cache SaaS.
6. **100-Point Scorecard:** `Dem 8 | Att 7 | Dist 8 | Wedge 7 | Sev 8 | Freq 9 | Conv 8 | Tech 7 | Price 7 | Time 8` = **`77.3 / 100`** (`High`).
7. **Fatal Flaw Critic P1 Warnings & 7-Day Test:**
   - *P1:* GitHub cut macOS rates up to `39%`; WarpBuild/Blacksmith own `$0.08/min`; do NOT resell raw Mac minutes on Day 1.
   - *7-Day Test:* Landing page + macOS Bill Calculator + `$49/mo` Founding Team pre-order (`Pass: >= 5 paid team pre-orders in 7 days`).

---

## Opportunity 2: Shopify Deterministic Human-First Storefront Chat & FAQ Widget (`C4-CAND-09`)

1. **Problem Being Solved:** Helpdesk leaders **Gorgias** (`$40–$1,430/mo`, `https://www.gorgias.com/pricing`) and **Tidio** (`$39–$350+/mo`, `https://www.tidio.com/pricing/`) draw 1★ complaints for **AI resolution double-billing** (counting AI resolutions against *both* ticket caps and AI allotments) and surprise auto-upgrades, while `$0` **Shopify Inbox** (`https://apps.shopify.com/inbox`) forces Shop login gates and AI drafting lockouts `[Verified Fact]`. *(Sub-Idea B: Theme QA/Rollback was P0-killed by Shopify's `$0` native `Duplicate` + Liquid history.)*
2. **Evidence & Source URLs (All HTTP 200 Verified):**
   - Incumbent Pricing & Apps: `https://www.gorgias.com/pricing`, `https://www.tidio.com/pricing/`, `https://apps.shopify.com/inbox` `[Verified Fact]`
   - Shopify App Store `0%` Revenue Share (`<$1M` lifetime from Jan 1, 2025): `https://shopify.dev/docs/apps/launch/billing` `[Verified Fact]`
   - Active Google Autocomplete (`"shopify inbox alternative"`, `"shopify inbox pricing"`) `[Verified Fact]`.
3. **The 10x Wedge:** A **$19–$79/mo flat-rate** Shopify App Store deterministic human-first chat & order-lookup FAQ widget with **zero AI auto-replies, zero Shop login gates, and automated business-hours routing**, installed via Theme App Embed in `<3 min` `[Unvalidated Hypothesis]`.
4. **15-Second Silent Demo & Distribution (`Att = 7/10`, `Dist = 7/10`, `Conv = 8/10`):**
   - **Demo:** Split screen of broken AI auto-reply loop vs. instant order-lookup buttons + clean human handoff, with subtle storefront `"Powered by"` badge driving `K > 0`.
   - **Pull Channels:** Shopify App Store ASO + free Storefront Mobile Checkout & Widget Impact Checker.
5. **Commercial Sizing & Day-1 MoR:**
   - **TAM:** `$852.6M/yr` (`~2.45M` active Shopify stores × `$348/yr`) `[Bottom-Up Estimate]`.
   - **SAM:** `$127.9M/yr` (`367,500` commercial stores spending `$100+/mo` on apps) `[Bottom-Up Estimate]`.
   - **Year-1 SOM:** `$208,800–$417,600 ARR` (`600–1,200` paying stores) `[Bottom-Up Estimate]`.
   - **MoR:** **Shopify App Store Billing** (`0%` on first `$1M` lifetime, `15%` above). Gross margin `90–94%`.
6. **100-Point Scorecard:** `Dem 8 | Att 7 | Dist 7 | Wedge 6 | Sev 8 | Freq 9 | Conv 8 | Tech 8 | Price 9 | Time 7` = **`75.6 / 100`** (`High`).
7. **Fatal Flaw Critic P1 Warnings & 7-Day Test:**
   - *P1:* Competing against `$0` native Shopify Inbox; Shopify could add a `"Disable AI"` toggle; Theme App Embed CSS edge cases.
   - *7-Day Test:* Interactive storefront widget demo + `$19/mo` Founding Merchant checkout (`Pass: >= 5 paid commitments in 7 days`).

---

## Opportunity 3 (Below 70-pt Catalog Bar): B2B Jira & Cross-Tool Sync (`C4-CAND-10`)

- **Score:** `Dem 6 | Att 4 | Dist 6 | Wedge 5 | Sev 7 | Freq 9 | Conv 6 | Tech 7 | Price 8 | Time 7` = **`61.8 / 100`** (`High`) — **Excluded from Master Product Catalog (`< 70`)**.
- **Why It Fell Short:** Atlassian Marketplace (`https://developer.atlassian.com/platform/forge/`) forbids flat per-connection pricing (requiring instance user-tiers or EAP User-Based Billing), forcing a choice between `0%` Forge MoR and the flat-rate wedge; 5+ entrenched rivals (**Backbone Work Sync** `https://marketplace.atlassian.com/apps/1215199/backbone-work-sync-for-jira-two-way-issue-sync`, **Exalate** `https://exalate.com/`, **Unito** `https://unito.io/`) already own search; `0` Google Autocomplete suggestions; declining HN velocity (`0.44x` YoY); `4/10` invisible backend demo.
