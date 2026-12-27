# Cycle 14 — Competitor & Wedge Dossier (`product-radar-competitor-wedge`)

**Evaluation Date:** 2026-12-26  
**Scope:** 3-layer competitive existence check (Layer 1 Direct Paid, Layer 2 Ecosystem Plugins/Extensions, Layer 3 Free Defaults/Human Workarounds) + 10x Wedge Verification across 3 Cycle 14 candidates.

---

## Summary Scorecard

| Candidate ID | Candidate Name | Primary Wedge Axis | Wedge Score | Confidence | Verdict |
| :--- | :--- | :--- | :---: | :---: | :--- |
| **C14-CAND-11** | EU 2026 Regulatory Compliance Tooling Gaps (Pay Transparency 2023/970, CRA/PPWR) | 1/10th Price + Privacy/Local-First (`<3 min` CSV/SBOM pack vs. €2k–£5.4k/yr SaaS) | **7.0 / 10** *(narrowed)* / **5.5 / 10** *(bundled)* | High | **Advance (Narrow to 1 Regulation)** — Unbundle EU Pay Transparency 2023/970 *or* CRA SBOM-to-DoC; do not mix HR and DevSecOps buyers |
| **C14-CAND-05** | Jira Test Management API 500s & Missing CI/CD Hooks (Zephyr Essential) | 1/5th Price (Zero Host-Jira Seat Tax) + Playwright CI/CD Ingestion | **4.5 / 10** | High | **Hold / Narrow** — Testmo ($99/mo) & Qase ($35/user/mo) already solve seat-tax + Playwright; *Playwright Results for Jira* (Forge) is already Free |
| **C14-CAND-01** | Confluence Cloud Table & Macro Freeze/Failure (Table Filter / Advanced Tables) | 1/5th Price + Forge Speed | **3.5 / 10** | High | **Kill / Reject** — Free alternatives already exist (*Aura Table Filter* & Forge-native *Simple Table* are $0), *Smart Tables* is already on Forge, and native *Confluence Databases* covers structured filtering |

---

## 1. C14-CAND-01 — Confluence Cloud Table & Macro Freeze/Failure (Table Filter / Advanced Tables)

### 3-Layer Competitor Matrix

| Competitor | Layer | Live Pricing | Verified Weakness (1–3★ / Docs) | Source URL |
| :--- | :--- | :--- | :--- | :--- |
| **Table Filter, Charts & Spreadsheets for Confluence (Stiltsoft)** | Layer 1 (Direct Paid Incumbent) | Free (up to 10 users); **$79/mo** (11–100 users, Cloud Standard) / ~$790/yr; scales by Confluence user tier | 4.9★ overall, but users report lag/browser freezing when wrapping large Jira macro JQL results or nested Page Properties Reports; affected by Confluence Cloud rendering bug `CONFCLOUD-82501` | [Atlassian Marketplace](https://marketplace.atlassian.com/apps/27447/com.stiltsoft.confluence.plugin.tablefilter.tablefilter?tab=reviews) / [Stiltsoft](https://stiltsoft.com) |
| **Advanced Tables for Confluence (Bob Swift / Appfire)** | Layer 1 (Direct Paid Incumbent) | **~$1,210/yr** (100 users); **~$3,520/yr** (500 users) | 3.7–3.8★ (~55+ reviews); ~19% low ratings citing complex configuration, remote API credential handling friction, and rendering overhead on large datasets | [Atlassian Marketplace](https://marketplace.atlassian.com/apps/197/org.swift.confluence.table?tab=reviews) |
| **Smart Tables for Confluence (Creativas)** | Layer 2 (Forge Ecosystem Plugin) | Paid tiered Marketplace pricing (30-day free trial) | Already built natively on **Atlassian Forge** with Excel-like formulas, filtering, grouping, and charts—directly occupying the "Forge-native Stiltsoft alternative" slot | [Atlassian Marketplace](https://marketplace.atlassian.com/apps/1218080/smart-tables-for-confluence-table-filter-charts/pricing) |
| **Aura Table Filter for Confluence (Appanvil / Seibert)** | Layer 2 (Free Ecosystem Plugin) | **$0 (100% Free for any team size)** | Focused on view-mode filtering, sorting, grouping, and charts; lacks Stiltsoft's heavy SQL/pivot/spreadsheet transformations | [Atlassian Marketplace](https://marketplace.atlassian.com) |
| **Simple Table (Simpleasyty)** | Layer 2 (Free Forge Plugin) | **$0 (Free, Forge ROA)** | Basic calculated columns, grouping, footer aggregations, and filtering; not a full BI/pivot suite | [Atlassian Marketplace](https://marketplace.atlassian.com) |
| **Table by Mosaic (Kolekti / Adaptavist)** | Layer 2 (Ecosystem Plugin) | Marketplace tiered pricing | In-table search, column filtering, show/hide toggles, basic charts | [Adaptavist](https://www.adaptavist.com) |
| **Confluence Databases & Native Column Sorting** | Layer 3 (Free Native Defaults) | **$0 (Included in Confluence Cloud)** | Native Databases only cover new structured blocks (cannot wrap legacy Confluence tables); native table sorting lacks multi-column filtering | [Atlassian](https://www.atlassian.com) |

### Exact 10x Wedge Statement
**Fails 10x Wedge Check.** A "lightweight Forge table-filter priced below Stiltsoft ($79/mo)" is undercut to **$0** by **Aura Table Filter** and Forge-native **Simple Table**, while **Smart Tables for Confluence** already occupies the paid Forge-native alternative slot and **Confluence Databases** provides native filtering.

### Switching Trigger & Switching Cost
- **Switching Trigger:** Teams hit browser freezes when nesting Stiltsoft Table Filter around large Jira macro tables, or balk at Stiltsoft's $79/mo+ / Appfire's $1,210/yr+ renewal.
- **Switching Cost:** Low-to-medium (re-wrapping existing page macros), **but** teams leaving Stiltsoft on price or lightweight filtering already migrate to **$0 Aura Table Filter**, **$0 Simple Table**, or native **Confluence Databases**—leaving no paid 10x wedge. Furthermore, large Jira-macro DOM freezes (`CONFCLOUD-82501`) stem largely from Atlassian Cloud platform limits rather than a problem a third-party Forge macro can magically bypass.

### Wedge Score: `3.5 / 10` — Evidence Confidence: **High**
*Rationale:* Verified Layer 2 free plugins (*Aura Table Filter*, *Simple Table*) and an existing Forge competitor (*Smart Tables*) completely invalidate the proposed pricing and architecture wedge. **Recommend Kill / Reject.**

---

## 2. C14-CAND-05 — Jira Test Management API 500s & Missing CI/CD Hooks (Zephyr Essential)

### 3-Layer Competitor Matrix

| Competitor | Layer | Live Pricing | Verified Weakness (1–3★ / Docs) | Source URL |
| :--- | :--- | :--- | :--- | :--- |
| **Zephyr Essential / Standard (SmartBear)** | Layer 1 (Jira-Native Incumbent) | Flat $10/mo (up to 10 users); **$6.35/Jira user/mo** (Essential) or **$7.42/Jira user/mo** (Standard) for 11–100 users | 4.1★ (~500 reviews); **Host-Jira-user seat tax** forces a 500-person org to pay for 500 seats even if only 20 QA engineers use it; steep hierarchy/cycle setup curve | [Atlassian Marketplace](https://marketplace.atlassian.com/apps/1014681/com.thed.zephyr.je?tab=reviews) / [QA Sphere](https://qasphere.com) |
| **Xray / AIO Tests** | Layer 1 (Jira-Native Competitors) | Billed per **total active Jira user tier** via Atlassian Marketplace (AIO Tests priced lower than Xray) | Same Atlassian Marketplace whole-instance seat-tax trap; requires JUnit XML/REST API CI scripts | [AIO Tests](https://www.aiotests.com) |
| **Testmo** | Layer 1 (Standalone + Jira Sync) | Starts at **$99/mo** (flat user-pack tiers, decoupled from Jira seat count) | Standalone UI (not embedded natively as Jira issue types), though has deep Jira integration and Playwright CLI/API ingestion | [Testmo / G2](https://www.g2.com) |
| **Qase** | Layer 1 (Standalone + Jira Sync) | Free (up to 4 users); **$35/user/mo** (annual) or **$42/user/mo** (monthly) on Teams plan; AI credit overages ($0.40/credit) | External SaaS; AI features metered by credits (2,000/mo included) | [Qase Pricing](https://qase.io) |
| **Playwright Results for Jira (Orbit A)** | Layer 2 (Forge Ecosystem Plugin) | **$0 (Free, Atlassian Forge)** | Free Forge app using Forge webtriggers to ingest Playwright results, browser matrices, and flaky test detection directly into Jira issues | [Atlassian Marketplace](https://marketplace.atlassian.com) |
| **Playwright Built-in Reporters + CI Scripts** | Layer 3 (Free Defaults & Workarounds) | **$0** (`npx playwright test --reporter=junit` + GitHub Actions / Jira REST API) | Requires engineering glue to auto-file Jira bugs or map test annotations (`JIRA_ISSUE_ID`) to epics | [Playwright / Atlassian](https://atlassian.com) |

### Exact 10x Wedge Statement
**Partially Crowded / Constrained by Marketplace Rules.** Eliminating Zephyr's $6.35–$7.42/host-Jira-user tax *is* a strong financial wedge for 200–1,000+ user Jira orgs, **but** Atlassian Marketplace billing rules mandate host-tier pricing for paid Forge apps—meaning tester-only pricing requires an external SaaS/MoR app (where **Testmo at $99/mo** and **Qase at $35/user/mo** already own Playwright CI/CD ingestion), while **Playwright Results for Jira** already offers a **free** Forge connector.

### Switching Trigger & Switching Cost
- **Switching Trigger:** Engineering/QA leads on 250–500+ seat Jira instances get hit with $2,000–$4,000+/mo Zephyr/Xray renewal quotes when only 10–30 QA engineers touch test cases, or suffer CI pipeline failures from Zephyr API instability.
- **Switching Cost:** Medium—teams migrating off Zephyr must export historical test cases/executions (CSV/JSON) or start fresh with automated Playwright-driven traceability. However, teams choosing standalone tester-only pricing already have mature, fast alternatives in Testmo and Qase.

### Wedge Score: `4.5 / 10` — Evidence Confidence: **High**
*Rationale:* The host-Jira-user tax pain is real, but the proposed solution hits a structural fork: (a) a pure Atlassian Marketplace Forge app cannot offer tester-only pricing under Atlassian's billing rules, and (b) an external SaaS with a free Forge bridge competes directly against **Testmo ($99/mo)**, **Qase ($35/user/mo)**, and **free Playwright Results for Jira**. **Recommend Hold / Narrow** unless a sharper unserved angle (e.g., 1-click Zephyr-to-Playwright migration + zero-config GitHub App) is validated.

---

## 3. C14-CAND-11 — EU 2026 Regulatory Compliance Tooling Gaps (Pay Transparency 2023/970, CRA/PPWR, EU AI Act)

### 3-Layer Competitor Matrix

| Competitor | Layer | Live Pricing | Verified Weakness (1–3★ / Docs) | Source URL |
| :--- | :--- | :--- | :--- | :--- |
| **Ravio** | Layer 1 (Pay Transparency SaaS) | Starts at **£5,400/yr** (250-person company); scales with headcount & modules | Annual B2B contract & HRIS onboarding required; overkill for SMEs (100–249 employees) needing a fast Article 9 gap & 5%-trigger audit | [Ravio](https://ravio.com) |
| **Figures** | Layer 1 (Pay Transparency SaaS) | Quote-based; Vendr avg **~$4,300/yr** ($1,700–$7,300+/yr range) | No self-serve checkout; modular pricing + market data add-ons lock out budget-conscious SMEs | [Figures](https://figures.hr) / [Vendr](https://www.vendr.com) |
| **Syndio / Gapsquare (Brightmine)** | Layer 1 (Enterprise Pay Equity) | Custom enterprise quotes (high-touch sales + HRIS integration) | Priced and scoped for Fortune/FTSE multinationals; slow implementation | [Syndio](https://www.synd.io) / [Brightmine](https://figures.hr) |
| **CRA-Portal / CRA Evidence / FOSSA / Anchore** | Layer 1 (CRA & SBOM Compliance) | CRA-Portal: **€125** (reporting route) to **€1,950** (small manufacturer setup); FOSSA/Anchore: thousands–tens of thousands $/yr | Enterprise SCA suites are expensive and noisy; low-end portals are static templates/consultancies rather than automated CI-to-Annex-V generators | [CRA-Portal](https://cra-portal.eu) / [CRA Evidence](https://craevidence.com) |
| **PPWRify / PPWR Connect / Recyda** | Layer 1 (PPWR Packaging) | **€49/doc** (single DoC); **€279–€2,870/yr** (PPWRify/Connect); Recyda: enterprise quotes | Niche physical-packaging domain; already has €49/doc and €279/yr self-serve SaaS competitors | [PPWRify](https://ppwrify.de) / [Projet Celsius](https://projetcelsius.com) |
| **Odoo `deltatech_hr_pay_transparency_payroll` / Syft + Grype + Trivy** | Layer 2/3 (OSS & Ecosystem) | **$0 (Open Source)** | Odoo module requires Odoo ERP; Syft/Grype/Trivy generate raw CycloneDX/SPDX JSONs but do *not* produce legal EU CRA Annex V technical files or Declarations of Conformity | [Odoo / GitHub](https://github.com/dhongu/deltatech/issues/4928) / [Geekwala](https://geekwala.com) |
| **Free Excel Templates & GitHub Kits** | Layer 3 (Free Workarounds) | **$0** (Orbiq `.xlsx`, Bewebwise, `D0M3N1C0X/pay-transparency-readiness-kit`, `EU_Directive_2023-970_Automatic_audit`) | Fragile manual spreadsheets break on messy payroll CSVs, lack automated equal-value grouping / remediation cost modeling, and carry audit-trail risk; GitHub kits require Python/Pandas | [Orbiq](https://orbiqhq.com) / [GitHub PR #8](https://github.com/D0M3N1C0X/pay-transparency-readiness-kit/pull/8) |

### Exact 10x Wedge Statement
**Strong if Unbundled; Diluted if Bundled.** Narrowed to **EU Pay Transparency (2023/970)**: a **client-side, zero-PII-upload browser tool** that ingests a raw payroll CSV in `<3 minutes` to compute Article 9/10 gender pay gaps, flag `>=5%` equal-value category triggers, and export an audit-ready PDF/Excel compliance pack for **$79–$199 one-off (Paddle/Lemon Squeezy)**—undercutting **Ravio (£5,400/yr)** and **Figures (~$4,300/yr)** by >20x with zero sales calls and zero employee-PII cloud risk. *(Note: Do NOT bundle CRA/PPWR/AI Act into the same product—HR buyers and DevSecOps/manufacturing buyers are completely separate personas.)*

### Switching Trigger & Switching Cost
- **Switching Trigger:** EU employers (especially 100–249 headcount companies facing first reporting cycles in 2026–2027) face mandatory Directive 2023/970 deadlines, get quoted £4k–£5.4k/yr by Ravio/Figures, and refuse to upload sensitive employee salary CSVs to unknown SaaS servers or wrestle with fragile Python/Excel scripts.
- **Switching Cost:** Near-zero—works directly on standard HRIS/payroll CSV exports (Workday, Personio, BambooHR, Gusto, Excel) with instant browser-local processing and 1-click export.

### Wedge Score: `7.0 / 10` *(narrowed to EU Pay Transparency 2023/970)* / `5.5 / 10` *(as bundled multi-regulation suite)* — Evidence Confidence: **High**
*Rationale:* Live pricing confirms a massive price/UX chasm between **$0 brittle Excel/Python scripts** and **$4,300–£5,400/yr enterprise-gated HR SaaS** (Ravio, Figures, Syndio). By contrast, PPWR already has €49/doc and €279/yr self-serve tools, and CRA has €125–€1,950 portals. Narrowing C14-CAND-11 strictly to **Local-First EU Pay Transparency (2023/970) `<3-min` CSV Diagnostic & Pack Generator** yields a clean, high-urgency 10x wedge on both **Price (1/20th)** and **Privacy (Zero-PII-Upload)**.
