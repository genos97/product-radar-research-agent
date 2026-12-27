# Cycle 11 Meta-Critique (`cycle_11_meta_critique.md`)

**Audit Mode:** Fresh-eyes independent evaluation (zero prior-cycle bias).  
**Primary Inputs Audited:**
- `startup-research/tools/evaluate_cycle_metrics.py` output & `startup-research/audits/autoresearch_results.tsv`
- `startup-research/discovered-problems/evidence/cycle_11_signals.csv` (64 signals)
- `startup-research/opportunities/rejected/cycle_11_rejected.md` (10 rejected candidates)
- `startup-research/final-reports/cycle_11_scorecard.csv` (4 Phase-2 survivors; 2 post-critic survivors)

---

## 1. Scalar Metrics & Ratchet Reality Check

`evaluate_cycle_metrics.py` logged Cycle 11 as `ratchet_status: IMPROVED`:
- `total_signals`: `64`
- `clean_buyer_complaint_pct`: `100.0%` *(false positive — see Defect 1)*
- `distinct_sources`: `4` (`hacker_news`: 45, `github_issues`: 8, `atlassian_marketplace_paid`: 8, `wordpress_reviews_rss`: 3)
- `candidates_screened`: `12` → `gate_pass_count`: `4` (66.7% early kill) → `critic_survivors`: `2` (83.3% total kill)
- `top_score_100`: `71.7` (**2nd lowest across all 10 logged cycles**, down from `85.1` in Cycle 9 and `74.6` in Cycle 10)
- `catalog_total`: `15`

**Core Diagnosis:** The ratchet marked Cycle 11 `IMPROVED` only because `critic_survivors` rose from `1` to `2` and `clean_buyer_complaint_pct` read `100.0%`. In reality, **idea quality regressed**: both survivors (`C11-CAND-11` at `71.7` and `C11-CAND-10` at `71.1`) received `"INVESTIGATE FURTHER (Pre-Code Validation Required)"` verdicts with severe structural weaknesses (`dist_15 = 4.0` on C11-CAND-11; `wedge_12 = 4.5` on C11-CAND-10), and **0 high-conviction `GO` opportunities** were produced.

---

## 2. Measured Defects Across Pipeline Stages

### Defect 1 (P0): Evaluator Blindness — `clean_buyer_complaint_pct = 100.0%` Masks ~20%+ Noise in `cycle_11_signals.csv`
Manual line-by-line inspection of the 64 rows in `cycle_11_signals.csv` shows `is_clean_row()` in `evaluate_cycle_metrics.py` failed to catch **17 non-complaint / low-signal rows (26.6%)**:
- **Content Marketing / SEO Listicles / Self-Promo (4 rows):**
  - `C11-SIG-001` (`Opsgenie / JSM EOL`): `"This blog breaks down what comes next..."` — blog promo.
  - `C11-SIG-010` (`PagerDuty`): `"Find the best Pagerduty alternatives in 2024..."` — SEO listicle spam.
  - `C11-SIG-022` (`LaunchDarkly / Split`): Competitor plug recommending Statsig.
  - `C11-SIG-035` (`Doppler / Vault / Infisical`): Founder pitch (`"KeyEnv's value prop is zero infra..."`).
- **Praise / Zero-Pain Free Switches (2 rows):**
  - `C11-SIG-002`: `"we tried it and it’s great"` (defending JSM migration).
  - `C11-SIG-003`: `"We moved a small team from opsgenie paid plan to a free one on PagerDuty. No complaints."`
- **Internal Repo Engineering TODOs / Feature Specs (`engagement:0–1`, 6 rows):**
  - `C11-SIG-006`, `C11-SIG-043`, `C11-SIG-053`, `C11-SIG-054`, `C11-SIG-055`, `C11-SIG-056` are internal dev tasks or generic feature requests, not paying-buyer complaints.
- **General Regulatory Commentary Without Product/WTP Signal (5 rows):**
  - `C11-SIG-057` through `C11-SIG-061` discuss CRA/DORA/NIS2 rules in the abstract without complaining about a paid tool or expressing willingness to pay.
- **Zero Engagement Filtering on HN:** All `45` `hacker_news` rows record `points:0`, meaning unvetted, zero-upvote comments are treated identically to high-signal threads.

### Defect 2 (P0): Commodity DevOps Saturation — 82.8% HN/GitHub Skew Caused 83.3% Kill Rate
- `53 / 64` signals (`82.8%`) came from `hacker_news` (45) and `github_issues` (8).
- Those channels over-indexed on **red-ocean DevOps & compliance categories** (Opsgenie, PagerDuty, Terraform Cloud, LaunchDarkly, Sentry, Snyk, Doppler/Infisical, Vanta/Drata) where `$0` open-source or generous free-tier defaults (**GlitchTip**, **OpenTofu**, **GrowthBook**, **Unleash**, **Flagsmith**, **Trivy**, **Infisical OSS**, **Grafana OnCall**) already solve ≥80% of the complaint.
- Consequently, **8 of 12 candidates** died in Phase 2 Early Kill and **2 more** (`C11-CAND-03`, `C11-CAND-09`) died at Critic P0.

### Defect 3 (P1): Severe Under-Mining of Paid B2B App Ecosystems (17.2% Share)
- Only `8` rows came from `atlassian_marketplace_paid` and `3` from `wordpress_reviews_rss` (all 3 WordPress rows were cookie/accessibility paywall gripes that died in `C11-CAND-12`).
- **0 signals** came from **Shopify App Store** paid reviews, **Chrome/Browser B2B extensions**, **HubSpot/Salesforce/QuickBooks/Xero** app ecosystems, or **1–3★ B2B SaaS review feeds**, where buyers already pay monthly and distribution is built into the marketplace.

### Defect 4 (P1): Weak Survivor Quality (`top_score_100 = 71.7`)
- `C11-CAND-11` (*EU CRA SBOM/VEX & ENISA Article 14 Pipeline*, `71.7`) scored `dist_15 = 4.0` because it lacks a self-serve marketplace pull channel and depends on regulatory deadlines (`Dec 2027`).
- `C11-CAND-10` (*Jira Deterministic Epic/Issue Templates Forge App*, `71.1`) scored `wedge_12 = 4.5` because Issue Templates for Jira incumbents already exist and the differentiation is narrow.

---

## 3. New Open-Source Resources Discovered (For Cycle 12)

1. **Shopify & Paid Marketplace Review Scrapers:**
   - `omkarcloud/shopify-reviews-scraper` (Python, GitHub) & `eyaltoledano/shopify-app-reviews` (Ruby CLI, GitHub) — extract 1–3★ Shopify App Store reviews directly to JSON/CSV without complex API keys.
   - **Atlassian Marketplace REST API (Reviews):** `https://developer.atlassian.com/platform/marketplace/rest/conf/rest-api-reviews/` — official endpoint for pulling structured paid add-on reviews and ratings programmatically.
2. **LLM-Ready Extraction & Intent-Classified Pain Mining:**
   - `unclecode/crawl4ai` (GitHub) — open-source JS-rendering crawler outputting clean Markdown for extracting incumbent pricing/changelog pages and marketplace listings without brittle regexes.
   - `0xMassi/redditlens` / `Mohamedsaleh14/Reddit_Scrapper` (GitHub) — open-source Reddit pain-point miners that classify `ALTERNATIVE_SEEKER`, `BUDGET_READY`, and `PAIN_POINT_HELP` intent before rows enter the signals CSV.

---

## 4. Concrete Upgrades to Apply Before Cycle 12

1. **Upgrade `evaluate_cycle_metrics.py` (`is_clean_row` + Ratchet Gate):**
   - Expand `SELF_PROMO` / noise filters to reject SEO/listicle blurbs (`"this blog breaks down"`, `"find the best"`, `"value prop is"`, `"no complaints"`), internal dev specs (`github_issues` with `engagement:0` and no pricing/switching terms), and non-complaint praise.
   - Update ratchet logic so `ratchet_status` cannot report `IMPROVED` when `top_score_100 < 75.0` (add a minimum score-floor check or flag `SHALLOW_PASS` when no candidate clears `75.0`).
2. **Rebalance Miner Source Quota (Hard Cap on HN/GitHub):**
   - Cap `hacker_news` + `github_issues` at **≤40% of signals** (`≤25` rows) and require **≥60% of signals** (`≥38` rows) from **paid B2B ecosystems** (`shopify_app_store`, `atlassian_marketplace_paid`, `wordpress_reviews_rss`, `chrome_web_store_paid`, `hubspot_marketplace` / `xero_app_store`).
   - Require every `hacker_news` or `reddit` row to carry explicit **willingness-to-pay or switching-cost evidence** (`$`, `price hike`, `renewal`, `per-seat`, `alternative to`) — ban abstract regulatory commentary without tool pain.
3. **Pre-Screen OSS/Free-Default Saturation Before Candidate Shortlisting:**
   - Reject any HN/GitHub DevOps cluster during mining if a `$0` MIT/Apache-2.0 drop-in already exists in the verbatim thread (e.g., GlitchTip, OpenTofu, Trivy, GrowthBook, Infisical).

---

## 5. Highest-Yield `next_cycle_focus` for Cycle 12

**Paid B2B Accounting, E-Commerce & Vertical SaaS App Ecosystems (`Shopify App Store` 1–3★ paid app reviews + `Atlassian Forge` + `Xero / QuickBooks / HubSpot` ecosystem gaps)** — targeting **$29–$199/mo workflow/compliance/reconciliation plugins** where buyers already pay, `$0` OSS drop-ins do not exist, and marketplace ASO provides Day-1 distribution (`dist_15 >= 7.5`).
