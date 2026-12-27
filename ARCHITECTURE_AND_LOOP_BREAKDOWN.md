# Product Radar v3 — Complete Architecture, Agent Loop & Self-Improvement Breakdown

**Purpose of this Document:** Complete technical and operational blueprint of the **Product Radar v3** autonomous opportunity-discovery and self-improving validation system as actually built and running on disk (`c:\Users\vk7mm\Grind\startup-research\` and `C:\Users\vk7mm\.gemini\config\plugins\product-radar\`). Designed as a clean handoff specification so you and **Claude** can audit every layer, inspect observed metrics from **Cycles 2–14**, and design **v4 upgrades**.

---

## 1. High-Level Evolution (`v1` → `v2` → `v3`)

| Version | Core Architecture | Why It Replaced the Prior Version |
|---|---|---|
| **v1 (Pre-System & Cycle 1)** | Broad multi-sector problem dumps (`evidence_run1..6.csv`, `problems_100.csv`), 2-line agent stubs, generic 12-criterion B2B scorecard. | Blind to Reddit/G2/Capterra HTTP 403 walls; over-indexed on `ConsumerComplaints.in` refund rants; lacked zero-budget distribution/crowd-attention gates; killed 5/7 ideas late in Phase 5b. |
| **v2 (Cycle 2)** | Installed native Antigravity plugin `product-radar`, added 3 stdlib Python miners (`mine_marketplace_gaps.py`, `mine_switching_and_spend.py`, `verify_trends_and_killcheck.py`), **5 Hard Gates (A–E)**, **100-pt Distribution-First Scorecard**, and Day-1 Global MoR check. | Still mined cliché horizontal SaaS terms (`typeform`, `calendly`, `zapier`, `loom`, `mailchimp`, `docusign`); 39.2% of signals were WordPress/VS Code marketing descriptions instead of actual complaints; lacked cross-cycle memory & ratchet metrics. |
| **v3 (Cycles 3–14, Current)** | Added **8 specialized agents** (adding `Ecosystem Shift Hunter` + `Meta-Self-Critic`), `mine_b2b_ecosystems.py` (Atlassian Paid Cloud, Shopify 1–3★ Reviews, WP Reviews RSS, Mozilla AMO 1–2★), **Karpathy-style locked scalar evaluator** (`evaluate_cycle_metrics.py` → `autoresearch_results.tsv`), `tested_topics_memory.json`, cumulative `master_product_catalog.md/.csv`, and multi-cycle orchestration via `autonomous_radar_loop.py`. | **Current state after Cycle 14:** `16` verified catalog opportunities (`score >= 70/100`), `100%` script cleanliness on recent runs, autonomous Phase-0 Python tool evolution working—still exhibiting ecosystem concentration & validation bottlenecks detailed in **Section 8**. |

---

## 2. File & Directory Architecture

### A. Antigravity Plugin Layer (`C:\Users\vk7mm\.gemini\config\plugins\product-radar\`)
Mirrored into `c:\Users\vk7mm\Grind\.agents\` (`skills/startup-opportunity-research/SKILL.md` & `agents/*.md`):
- `plugin.json` — Manifest (`name: "product-radar"`, `version: "3.0.0"`, `1` skill + `8` agents).
- `skills/product-radar/SKILL.md` — Progressive-disclosure master runbook.
- `agents/` — 8 Markdown agent playbooks (`21–33` lines each, YAML frontmatter):
  1. `ecosystem-shift-hunter.md`
  2. `signal-miner.md`
  3. `early-kill-checker.md`
  4. `competitor-wedge-analyst.md`
  5. `distribution-attention-architect.md`
  6. `commercial-mor-analyst.md`
  7. `fatal-flaw-critic.md`
  8. `meta-self-critic.md`

### B. Workspace Engine, Rules & State (`c:\Users\vk7mm\Grind\startup-research\`)
- `instructions/`
  - [research-standards.md](file:///c:/Users/vk7mm/Grind/startup-research/instructions/research-standards.md) — Evidence hierarchy, claim tags (`[Verified Fact]`, `[Bottom-Up Estimate]`, `[Unvalidated Hypothesis]`), WTP ladder, anti-bypass rules.
  - [rejection-criteria.md](file:///c:/Users/vk7mm/Grind/startup-research/instructions/rejection-criteria.md) — The 5 Mandatory Hard Gates (A–E) + automatic kill triggers.
  - [scoring-framework.md](file:///c:/Users/vk7mm/Grind/startup-research/instructions/scoring-framework.md) — 100-pt Distribution-First weighted formula & Evidence Confidence rubric.
  - [pmm-and-validation-playbook.md](file:///c:/Users/vk7mm/Grind/startup-research/instructions/pmm-and-validation-playbook.md) — Distilled heuristics from cloned open-source repos.
- `tools/`
  - [autonomous_radar_loop.py](file:///c:/Users/vk7mm/Grind/startup-research/tools/autonomous_radar_loop.py) (`300 lines`) — `run_workflow` orchestrator running Phases 0–5 across multi-cycle batches.
  - [mine_b2b_ecosystems.py](file:///c:/Users/vk7mm/Grind/startup-research/tools/mine_b2b_ecosystems.py) (`690 lines`) — Primary ecosystem complaint miner (evolved across cycles).
  - [mine_switching_and_spend.py](file:///c:/Users/vk7mm/Grind/startup-research/tools/mine_switching_and_spend.py) (`325 lines`) — HN Algolia, StackExchange, GitHub Issues switching/pricing miner.
  - [verify_trends_and_killcheck.py](file:///c:/Users/vk7mm/Grind/startup-research/tools/verify_trends_and_killcheck.py) (`274 lines`) — Google Autocomplete, HN YoY velocity, live URL pricing/deprecation scanner & `AUTO_REJECT` engine.
  - [evaluate_cycle_metrics.py](file:///c:/Users/vk7mm/Grind/startup-research/tools/evaluate_cycle_metrics.py) (`128 lines`) — Locked scalar evaluator appending metrics to TSV.
  - [mine_marketplace_gaps.py](file:///c:/Users/vk7mm/Grind/startup-research/tools/mine_marketplace_gaps.py) (`302 lines`) — Legacy v2 miner (WordPress, VS Code, Apple App Store RSS, GitHub).
- `discovered-problems/`
  - [tested_topics_memory.json](file:///c:/Users/vk7mm/Grind/startup-research/discovered-problems/tested_topics_memory.json) — Cross-cycle dedup list (`killed_topics`, `surviving_topics`, `mined_urls`).
  - `evidence/cycle_NN_signals.csv` & `killchecks_c2/` — Raw/curated evidence per cycle.
- `opportunities/`
  - `rejected/cycle_NN_rejected.md` — Early Gate kills + Critic P0 kills.
  - `shortlisted/cycle_NN_{competitor_wedge,distribution_attention,commercial_mor,critic_report}.md` — Specialist & Critic dossiers.
- `audits/`
  - [autoresearch_results.tsv](file:///c:/Users/vk7mm/Grind/startup-research/audits/autoresearch_results.tsv) — Objective cycle-over-cycle ratchet log (Cycles 2–14).
  - `cycle_NN_meta_critique.md` — Fresh-eyes defect audit & next-cycle upgrades.
- `final-reports/`
  - [master_product_catalog.md](file:///c:/Users/vk7mm/Grind/startup-research/final-reports/master_product_catalog.md) & [master_product_catalog.csv](file:///c:/Users/vk7mm/Grind/startup-research/final-reports/master_product_catalog.csv) — Cumulative catalog (`16` verified products).
  - `cycle_NN_product_radar_report.md` & `cycle_NN_scorecard.csv` — Per-cycle reports.
- `vendor-refs/` — Cloned open-source reference repositories.

---

## 3. How the Web Exploration & Signal Mining Layer Works

Subagents do **not** just ask an LLM to brainstorm or trust bare Google snippets. Discovery runs through deterministic Python scrapers supplemented by `search_web` and the headless Rust+V8 browser (`obscura` MCP):

### A. Primary Ecosystem Miner (`mine_b2b_ecosystems.py` — 690 lines)
Originally 4 endpoints, **autonomously upgraded during Cycles 4–14** by Phase-0 agents to enforce strict commercial/quality filters:
1. **Atlassian Marketplace REST API v2:** Queries `/rest/2/addons?hosting=cloud&cost=paid&text=...` → fetches `/rest/2/addons/{key}/reviews` filtering `stars <= 3`. Pure paying B2B Cloud teams.
2. **Shopify App Store Live Extractor:** Queries `apps.shopify.com/search?q=...&pricing=paid` (passing `Turbo-Frame: search_page` header to unwrap deferred cards) + `SHOPIFY_CATEGORY_MAP` (`orders-and-shipping`, `finances`, `selling-products`, `store-management`), scopes pricing checks to `#adp-pricing` (enforcing `min_paid >= $29/mo` or `$290/yr` and rejecting `Free forever`/`$0/mo` core anchors), and scrapes `/reviews?ratings[]=1&ratings[]=2&ratings[]=3` (`data-merchant-review` blocks).
3. **WordPress.org Reviews RSS (Filtered):** Queries `api.wordpress.org/plugins/info/1.2/` (`active_installs >= 10,000`) → parses `/support/plugin/{slug}/reviews/feed/` RSS XML. **Critically rejects 4–5★ praise** and marketing blurbs, keeping only real 1–3★ complaints; later upgraded with `BANNED_FREEMIUM_WP_SLUGS` (`elementor`, `jetpack`, `woocommerce`, etc.) and paid-tier gating.
4. **Mozilla AMO API v5:** Queries `/api/v5/addons/search/?sort=users` (`average_daily_users >= 5,000`) → pulls actual `score=1` and `score=2` rating bodies.
5. **Google Play (`google-play-scraper`):** Implemented, then **explicitly disabled in `main()`** after Cycle 7's Meta-Critic flagged low-WTP consumer mobile noise.
6. **Automated Hygiene Filters Added Over Cycles:**
   - `--max-age-days 540` (drops stale pre-2025 reviews).
   - `BANNED_CONSUMER_GIANTS` (Gmail, Booking.com, Airbnb, TikTok, Roblox, NetSuite, ShipBob, Pirate Ship, Veeqo, etc.).
   - `PLATFORM_API_BOUNDARY_RE` & `NOISE_COMPLAINT_RE` (drops marketing-email spam complaints and impossible Apple Pay post-purchase / Hubdoc/100-variant blocks).
   - `cap_source_share(max_pct=0.35)` and `cap_platform_share` (`atlassian <= 20%`, `wp_reviews <= 15%`) to stop single-store monoculture.
   - Cross-check against `tested_topics_memory.json` and `master_product_catalog.csv` (`is_catalog_duplicate`) + word-boundary `truncate_quote(..., 300)`.

### B. Switching & Spend Miner (`mine_switching_and_spend.py` — 325 lines)
1. **Hacker News Algolia API (`search_by_date`):** Combines topic + intent phrases (`"switched from"`, `"price increase"`, `"too expensive"`, `"alternative to"`, `"still doing this in Excel"`, `"we pay someone"`, `"would pay for"`). Hard-bans `SELF_PROMO_MARKERS` (`"show hn"`, `"hey hn, i built"`, `"i launched"`) and enforces `INTENT_MARKERS` (`$`, `pricing`, `switched from`, `paying`, `cancel`, `manual`, `excel`, etc.) + `len >= 60` + `points >= 3` on stories.
2. **StackExchange API v2.3 & GitHub Search Issues API:** Fetches high-vote/high-reaction issues (`eng >= 2`) matching buyer-intent filters.
3. **Entity Diversity Caps (Added in Self-Upgrades):** `--max-rows-per-query 4` and `--max-rows-per-entity 3` (`extract_entity_key`) so one viral thread cannot hijack 30 rows.

### C. Demand Pull & Kill-Check Verifier (`verify_trends_and_killcheck.py` — 274 lines)
1. **Google Autocomplete Buyer-Intent Probe:** Extracts concise 2–3 word phrases (`extract_buyer_search_terms`, stripping fluff like `"platform"`, `"automation"`) and queries `suggestqueries.google.com` across `"<term> alternative"`, `"<term> pricing"`, `"best <term> tool"`, `"how to automate <term>"`.
2. **HN YoY Velocity Ratio:** Compares `last_12m_hits` vs. `prior_12m_hits` (`>= 1.15` = `rising`, `<= 0.85` = `declining`).
3. **Live URL Pricing & Deprecation Scanner:** Fetches incumbent pricing/changelog URLs, scans for `DELISTED_RE` (`shut down`, `sunset`, `deprecated`), `FREE_ANCHOR_RE` (`$0/mo`, `free forever`, `free plan`), and extracts minimum monthly/yearly `$` prices (`MONTHLY_PRICE_RE`, `YEARLY_PRICE_RE`).
4. **Deterministic `evaluate_kill_check()`:** Emits `AUTO_REJECT` automatically if `0` autocomplete suggestions without paid marketplace backing (`>=5` reviews & `min_paid_price >= $29`), declining HN velocity without paid backing, `<$29/mo` or `$0` core anchor, or delisted incumbent.

### D. Handling Blocked Platforms (Access Discipline)
- Raw `urllib` & headless `obscura` hit HTTP 403 / Cloudflare / login gates on direct `reddit.com`, `g2.com`, `capterra.com`, `trustpilot.com`, and `etsy.com`.
- **Policy:** Never bypass Cloudflare, logins, or CAPTCHAs. Use `search_web` SERP snippets + unblocked direct APIs (`Atlassian`, `Shopify HTML`, `WP RSS`, `AMO`, `HN`, `GitHub`, `StackExchange`, `App Store RSS`, `Google Autocomplete`), and verify every final report URL with live HTTP checks (zero `vertexaisearch.cloud.google.com` redirects allowed).

---

## 4. How Opportunities Are Filtered, Critiqued & Ranked

### Stage 1: The 5 Mandatory Hard Pass/Fail Gates (`rejection-criteria.md`)
**Every candidate must pass ALL 5 Gates BEFORE scoring** (run by `Early Kill-Checker` + `verify_trends_and_killcheck.py`):

| Gate | Requirement | Automatic Rejection Trigger |
|---|---|---|
| **A — Founder-Distribution Fit** | Acquirable self-serve via Marketplace ASO, SEO, 15s visual demo, or `K > 0` output loops. | Cold enterprise outbound RFPs, on-prem IT/NAT agents, or cold-calling offline clinics/warehouses. |
| **B — No Free Good-Enough Default** | Free native OS/platform features or 10s AI chat prompts cannot solve >=80% of the job. | Native feature/OSS/ChatGPT/Copilot/recent platform update already solves >=80% for `$0`. |
| **C — `<3 Min` Self-Serve Time-to-Value** | User gets real output on *their own data* in `<3 minutes` without concierge ops. | Requires human ops, physical/CCTV proof, 10DLC vetting, or HIPAA/GLBA blockers. |
| **D — Proven Money Flow** | Evidence shows existing spend on decaying `$29+/mo` software, paid add-ons, or repeated gigs. | Raw consumer complaints (`ConsumerComplaints.in`), refund wrappers, or single-anecdote wishes. |
| **E — Day-1 Global MoR & Indie Scope** | 1–2 devs can ship v1 in `<=4 weeks`; globally billable Day 1 via MoR (**Paddle**, **Polar.sh**, **Dodo**, or **Shopify/Atlassian Store** — excluding Lemon Squeezy due to Nov 2026 freeze / Mar 2027 wind-down). | >3-month regulated R&D, horizontal general ledger/CRM suite rewrites, or non-MoR payment lock-in. |

### Stage 2: Parallel Specialist Evaluation (3 Fresh-Context Agents)
Gate-passing candidates (capped at `<=6`) are analyzed concurrently by 3 independent specialists:
1. **`Competitor & Wedge Analyst`:** Maps Layer 1 (direct paid SaaS), Layer 2 (storefront plugins/extensions), and Layer 3 (free defaults/spreadsheets/Fiverr), then isolates a concrete **10x Wedge** (Speed/Zero-Glue, `1/5th` Price/Unbundling, Privacy/Local-First, or Newly Unlocked Capability).
2. **`Distribution & Attention Architect`:** Designs the **15-second silent Before → After demo storyboard**, maps the **`K > 0` viral output loop** (`Users → Value → External Artifact → New Users`), specifies Marketplace ASO + Free Micro-Tool lead magnet + Programmatic SEO, and verifies `<3-minute` onboarding.
3. **`Commercial & MoR Analyst`:** Separates buyer vs. user, checks WTP proof, builds **bottom-up TAM → SAM → SOM** arithmetic from cited counts, tests for **6-month fix-once churn cliffs**, verifies `>=80%` gross margins, and picks the Day-1 MoR stack.

### Stage 3: Adversarial Critique (`Fatal Flaw Critic`)
A separate **zero-sycophancy** `Fatal Flaw Critic` agent reads all 3 specialist dossiers and runs fresh `search_web` checks to try to **kill** every candidate across 7 attack vectors: *(1) vitamin vs. painkiller, (2) incumbent bundling/changelogs, (3) WTP ceiling, (4) zero-budget distribution stall, (5) 6-mo churn cliff, (6) ToS/API fragility (e.g., Forge 25s timeout, Shopify Checkout Extension limits), (7) ops/support drag.*
- Issues **`P0` (Blocker → `REJECT (P0)`)**, **`P1` (Major → requires pre-code test)**, or **`P2` (Consider)**, plus the exact **7-Day Pre-Code Falsification Test** with numeric Pass/Kill thresholds.

### Stage 4: Weighted 100-Point Public Product Scorecard (`scoring-framework.md`)
Only candidates with **zero P0 blockers** are scored using the locked formula:
$$\text{Total}_{100} = 1.5(\text{Dem}) + 1.5(\text{Att}) + 1.5(\text{Dist}) + 1.2(\text{Wedge}) + 1.0(\text{Sev}) + 1.0(\text{Freq}) + 0.8(\text{Conv}) + 0.5(\text{Tech}) + 0.5(\text{Price}) + 0.5(\text{Time})$$

| # | Criterion | Weight | What 8–10/10 Looks Like |
|---:|---|---:|---|
| 1 | Proven Demand & Existing Spend (`Dem`) | **15%** | Heavy active spend on `$29–$500/mo` decaying tools or forced price hikes |
| 2 | Crowd Attention & Visual Demo / Viral Loop (`Att`) | **15%** | 15s silent "Before → After" hook + built-in external shared artifact (`K > 0`) |
| 3 | Marketplace / High-Intent Search Pull (`Dist`) | **15%** | Clear Shopify/Atlassian/Chrome/WP Store ASO + active Google Autocomplete pull |
| 4 | 10x Wedge Over Competitors (`Wedge`) | **12%** | 10x faster, 1/5th price, unbundles seat-tax, or solves blocked API/deadline |
| 5 | Problem Severity & Urgency (`Sev`) | **10%** | Direct revenue loss, checkout failure, compliance fine, or forced deadline |
| 6 | Frequency & Ongoing Retention Trigger (`Freq`) | **10%** | Daily/weekly recurring operational trigger (no fix-once churn cliff) |
| 7 | Self-Serve `<3 Min` Conversion (`Conv`) | **8%** | 1-click OAuth/paste/extension → instant value on user's own data |
| 8 | Technical Feasibility & Low COGS (`Tech`) | **5%** | 1–2 devs ship v1 in 2–4 weeks; `>=80%` gross margin |
| 9 | Pricing Power & Global MoR Margin (`Price`) | **5%** | `$19–$99+/mo` self-serve recurring via Paddle/Polar/Dodo or Store (`0% <$1M`) |
| 10 | Timing / Recent Unlock (`Time`) | **5%** | Last 12–18 mo pricing rug-pull, API release, sunset (`Stocky`), or law (`EU CRA`) |

- **Catalog Promotion Threshold:** Only candidates scoring **`>= 70.0 / 100`** with zero P0 blockers and live HTTP-verified URLs are appended to [master_product_catalog.md](file:///c:/Users/vk7mm/Grind/startup-research/final-reports/master_product_catalog.md) and `.csv`.

---

## 5. Inside Every Cycle: The 6-Phase Autonomous Loop (`autonomous_radar_loop.py`)

Each cycle runs via Antigravity's `run_workflow` tool inside an isolated `with_budget(..., max_agents=14, max_seconds=1200)` sandbox, spawning fresh `agent(..., type_name="self")` subagents so specialist reviews are context-isolated:

```text
[prev_critique JSON from Cycle N-1]
        |
        v
Phase 0 (Cycle >= 4): Self-Upgrade Applier
  - Reads cycle_{N-1}_meta_critique.md
  - Patches up to 2 concrete fixes in tools/*.py or .agents/agents/*.md
  - LOCKED RULE: Cannot edit evaluate_cycle_metrics.py
  - Verifies with `python -m py_compile`
        |
        v
Phase 1: Ecosystem Shift Hunter -> Signal Miner
  - Reads tested_topics_memory.json + master_product_catalog.csv
  - Picks 6-8 non-cliché queries in target domain theme
  - Runs mine_b2b_ecosystems.py + mine_switching_and_spend.py + search_web
  - Writes 50-75 clean verbatim signals -> clusters 11-12 candidates
        |
        v
Phase 2: Early Kill-Checker (5 Hard Gates)
  - Runs verify_trends_and_killcheck.py + live changelog search
  - Writes cycle_NN_rejected.md; passes <=6 strongest candidates
        |
        v
Phase 3: Parallel 3-Specialist Fan-Out (`parallel()`)
  +-- Competitor & Wedge Analyst  --> cycle_NN_competitor_wedge.md
  +-- Distribution Architect      --> cycle_NN_distribution_attention.md
  +-- Commercial & MoR Analyst    --> cycle_NN_commercial_mor.md
        |
        v
Phase 4: Fatal Flaw Critic & Master Catalog Publisher
  - Reads all 3 Phase-3 dossiers; attempts P0 kill on all 7 attack vectors
  - Audits cited URLs via live Python HTTP check (200 OK)
  - Updates tested_topics_memory.json, cycle_NN_product_radar_report.md, scorecard CSV
  - Appends >=70/100 non-rejected survivors to master_product_catalog.md/.csv
        |
        v
Phase 5: Locked Scalar Evaluator + Independent Meta-Self-Critic
  - Runs locked `evaluate_cycle_metrics.py` -> appends row to autoresearch_results.tsv
  - Fresh-eyes Meta-Self-Critic reads cycle files + TSV (with amnesia/zero ego)
  - Searches GitHub/web for 1-2 open-source tools/skills solving #1 bottleneck
  - Writes cycle_NN_meta_critique.md + returns UPGRADE_SCHEMA JSON -> feeds Phase 0 of Cycle N+1
```

---

## 6. How Critique, Mistake-Detection & Self-Improvement Work

The system separates **two completely different critics** so product rejection and pipeline evolution never blur together:

1. **Product Critic (`fatal-flaw-critic` — Phase 4):** Judges *individual product ideas* ruthlessly (P0/P1/P2). Prevents weak/saturated concepts from entering `master_product_catalog.md` (even returning `0` survivors honestly in Cycles 12 & 14).
2. **Meta-Self-Critic (`meta-self-critic` + `evaluate_cycle_metrics.py` — Phase 5):** Judges *the research machine itself*.
   - **Step A (Locked Scalar Ratchet — Karpathy `autoresearch` pattern):** `evaluate_cycle_metrics.py` deterministically computes `clean_buyer_complaint_pct`, `distinct_sources`, `gate_pass_count`, `critic_survivors`, and `top_score_100`. Because research agents are forbidden from modifying `evaluate_cycle_metrics.py`, they cannot game their own grade.
   - **Step B (Independent Defect Audit — `autocontext` pattern):** The `Meta-Self-Critic` manually inspects the CSVs, rejection reasons, and missed high-WTP angles, finds 1–2 concrete GitHub repos/skills targeting the biggest bottleneck, and emits exact code/prompt upgrades.
   - **Step C (Phase-0 Auto-Patching):** Before Cycle `N+1` mines a single signal, a dedicated `Self-Upgrade Applier` implements up to 2 concrete fixes and syntax-checks them (`py_compile`).
   - **Real Self-Improvements Already Executed Autonomously (Cycles 3–14):**
     - `mine_b2b_ecosystems.py` expanded from ~230 lines → **690 lines** (`--max-age-days 540`, Shopify `Turbo-Frame` search + `#adp-pricing` `$29+/mo` floor + `data-merchant-review` parser, `BANNED_FREEMIUM_WP_SLUGS`, `PLATFORM_API_BOUNDARY_RE`, `cap_source_share`, `load_catalog_exclusions`, disabling Google Play consumer apps).
     - `mine_switching_and_spend.py` expanded to **325 lines** (`--max-rows-per-query`, `--max-rows-per-entity` entity-key dedup).
     - `verify_trends_and_killcheck.py` expanded to **274 lines** (`extract_buyer_search_terms` 2–3 word query normalization, `DELISTED_RE` / `FREE_ANCHOR_RE` / `$29` price regexes, deterministic `AUTO_REJECT` engine).

---

## 7. Open-Source Repositories & Libraries Used (Cloned vs. Discovered)

### A. Actually Cloned Locally (`startup-research/vendor-refs/`) & Integrated
| Repo / Package | Role in Product Radar v3 | Actual Integration Status |
|---|---|---|
| [`karpathy/autoresearch`](https://github.com/karpathy/autoresearch) | Locked scalar evaluation harness + `results.tsv` ratchet loop (`IMPROVED`/`REGRESSED`). | **Wired** into `evaluate_cycle_metrics.py` + `autoresearch_results.tsv` + Phase 0/5 loop. |
| [`hwchase17/autoresearch-agents`](https://github.com/hwchase17/autoresearch-agents) | Modifying agent prompts/routing tools across evaluation cycles. | **Conceptual blueprint** for Phase-0 upgrades. |
| [`greyhaven-ai/autocontext`](https://github.com/greyhaven-ai/autocontext) | Fresh-eyes cycle-critique playbooks fed into next iteration (`cycle_NN_meta_critique.md`). | **Partially cloned** (Windows path-length error on deep benchmark folder); pattern **wired** into Phase 5 → Phase 0. |
| [`mvanhorn/last30days-skill`](https://github.com/mvanhorn/last30days-skill) | Ranking signals by recency + real engagement rather than SEO blogs. | Distilled into [pmm-and-validation-playbook.md](file:///c:/Users/vk7mm/Grind/startup-research/instructions/pmm-and-validation-playbook.md); Python engine not called directly. |
| [`Panniantong/Agent-Reach`](https://github.com/Panniantong/Agent-Reach) | Unblocked public endpoint patterns for Reddit/YouTube/GitHub. | Read/distilled patterns only; Python channels not imported by miners. |
| [`coreyhaines31/marketingskills`](https://github.com/coreyhaines31/marketingskills) | `customer-research`, `competitor-profiling`, `offers`, `pricing`, `aso`, `free-tools`, `marketing-loops`. | **Distilled** into `distribution-attention-architect.md` & `competitor-wedge-analyst.md`. |
| [`product-on-purpose/pm-skills`](https://github.com/product-on-purpose/pm-skills) | `pm-critic` P0/P1/P2 severity grammar + refusal protocols. | **Distilled** into `fatal-flaw-critic.md` & `pmm-and-validation-playbook.md`. |
| [`VoltAgent/awesome-claude-code-subagents`](https://github.com/VoltAgent/awesome-claude-code-subagents) | `project-idea-validator` YC Fatal Flaw Hypothesis + `growth-loops`. | **Distilled** into `fatal-flaw-critic.md` & `distribution-attention-architect.md`. |
| `google-play-scraper` & `youtube-transcript-api` | Pip-installed Python scrapers. | `google-play-scraper` wired then disabled (low-WTP mobile noise); `youtube-transcript-api` **unused** in current miners. |

### B. Discovered by Meta-Critics (Cycles 3–14) — *Ideas Borrowed, Not Cloned/Mounted*
Notice an important truth: Cycles 3–14 Meta-Self-Critics repeatedly cited repos via `search_web` (`omkarcloud/shopify-reviews-scraper`, `usernam3/shopify-app-store-scraper`, `omkarcloud/g2-scraper`, `zen-studio-labs/g2-capterra-reviews-mcp`, `Perufitlife/multi-scraper-mcp`, `comparedge/price-watch-mcp`, `phuryn/pm-skills`, `utkarshsinghlaw/saas-and-ecommerce-skills`). In Phase 0, the applier usually **wrote custom Python logic into `mine_b2b_ecosystems.py`** inspired by them rather than cloning or mounting those MCP servers.

---

## 8. Observed Results (Cycles 2–14) & Honest Gaps for Claude to Fix in v4

### A. Measured Ratchet History ([autoresearch_results.tsv](file:///c:/Users/vk7mm/Grind/startup-research/audits/autoresearch_results.tsv))
| Cycle | Signals | Clean % | Sources | Screened | Gate Pass | Critic Survivors | Top Score | Catalog Total | Ratchet |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| 2 | 158 | 45.6% | 5 | 12 | 4 | 1 | 80.1 | 1 | `BASELINE` |
| 3 | 64 | 98.4% | 5 | 12 | 4 | 3 | 84.3 | 4 | `IMPROVED` |
| 4 | 75 | 100.0% | 6 | 12 | 5 | 2 | 77.3 | 6 | `REGRESSED` |
| 5 | 60 | 100.0% | 3 | 11 | 4 | 2 | 82.2 | 8 | `IMPROVED` |
| 6 | 75 | 100.0% | 4 | 12 | 4 | 1 | 73.6 | 9 | `REGRESSED` |
| 7 | 60 | 100.0% | 7 | 12 | 4 | 1 | 71.3 | 10 | `IMPROVED` |
| 8 | 61 | 100.0% | 2 | 12 | 4 | 1 | 81.9 | 11 | `IMPROVED` |
| 9 | 59 | 100.0% | 7 | 11 | 4 | 1 | **85.1** | 12 | `IMPROVED` |
| 10 | 68 | 98.5% | 4 | 11 | 3 | 1 | 74.6 | 13 | `REGRESSED` |
| 11 | 64 | 100.0% | 4 | 12 | 4 | 2 | 71.7 | 15 | `IMPROVED` |
| 12 | 52 | 100.0% | 3 | 11 | 2 | 0 | 0.0 | 15 | `REGRESSED` |
| 13 | 57 | 100.0% | 4 | 11 | 5 | 1 | 80.3 | 16 | `IMPROVED` |
| 14 | 57 | 100.0% | 5 | 11 | 3 | 0 | 0.0 | **16** | `REGRESSED` |

### B. 7 Real Architectural Weaknesses to Give Claude for v4 Redesign
1. **Ecosystem Monoculture (`12 of 16` catalog products = Shopify or Atlassian/Jira):** Because `mine_b2b_ecosystems.py` works cleanly on Shopify HTML + Atlassian REST v2 while G2, Capterra, Trustpilot, Reddit, HubSpot, and Salesforce AppExchange remain blocked or unscraped, the pipeline gravitates heavily toward Shopify apps (`8`) and Jira/Atlassian add-ons (`4`), missing broader standalone SaaS, desktop, YouTube/creator-ops, or AI-workflow markets.
2. **Research-to-Reality Open Loop (Zero Market Execution Feedback):** All 16 products sit at `INVESTIGATE FURTHER`. Neither the system nor a human has run any of the **16 7-day pre-code falsification tests**, so the ratchet optimizes *proxy research metrics* (`clean %`, `top_score_100`) rather than calibrating which signals actually predict real paid conversions.
3. **False `100.0%` Cleanliness Blind Spot:** As proven in [cycle_14_meta_critique.md](file:///c:/Users/vk7mm/Grind/startup-research/audits/cycle_14_meta_critique.md), `evaluate_cycle_metrics.py` missed 5 GitHub `/pull/` listing PRs and 1 `"I started this"` HN promo (real cleanliness was `89.5%`).
4. **Shallow Static Agent Prompts (`21–33` lines):** In `C:\Users\vk7mm\.gemini\config\plugins\product-radar\agents\`, the 8 `.md` files remained compact 21–33 line summaries rather than detailed 80–110 line SOPs with worked examples and failure-mode libraries; almost all cycle evolution happened inside `mine_b2b_ecosystems.py`, not inside the agent instructions.
5. **Ratchet Logic Ambiguity:** In `evaluate_cycle_metrics.py`, `IMPROVED` triggers whenever `sources >= 4 and clean_pct >= prev_clean and (survivors >= prev_surv or clean_pct >= prev_clean + 15.0)`. Once `clean_pct` saturates at `100%`, getting `1` survivor vs `2` flips `IMPROVED`/`REGRESSED` arbitrarily regardless of candidate quality (`top_score_100`) or domain novelty, and `Phase 0` was blocked from touching `evaluate_cycle_metrics.py` (though external fixes updated it once after Cycle 8).
6. **Crash/Restart State Loss Between Batches:** `autonomous_radar_loop.py` keeps `prev_critique` in Python memory inside `main()`, so starting a new batch (or resuming after a server restart) does not automatically parse the latest `cycle_NN_meta_critique.md` or recover skipped files (notice `cycle_13_meta_critique.md` was skipped/not written to disk even though Cycle 13 scored `80.3`).
7. **Unused Multi-Modal Channels:** `youtube-transcript-api` and `Agent-Reach`'s YouTube/podcast workflow were never wired to mine high-view `"how to do X manually in 20 steps"` YouTube tutorials + comment frustration—leaving a major non-Shopify, non-Jira product discovery vein completely untapped.
