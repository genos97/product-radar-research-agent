# Cycle 14 Distribution & Crowd Attention Analysis

**Ranking (Zero-Ad-Budget Distribution Potential):**
1. **C14-CAND-05 (Jira Test Management API 500s & Missing CI/CD Hooks — Zephyr Essential): 25/30**
2. **C14-CAND-01 (Confluence Cloud Table & Macro Freeze/Failure — Table Filter / Advanced Tables): 23/30**
3. **C14-CAND-11 (EU 2026 Regulatory Compliance Tooling Gaps — Pay Transparency 2023/970, PPWR/CRA, EU AI Act): 20/30**

| Candidate | Crowd Attention | Pull Distribution | Self-Serve Conversion | Total | Primary Bottleneck |
| :--- | :---: | :---: | :---: | :---: | :--- |
| **C14-CAND-05** | 8/10 | 9/10 | 8/10 | **25/30** | Jira views stay inside one tenant unless PR comments and the open-source Playwright reporter carry external developer touchpoints |
| **C14-CAND-01** | 8/10 | 7/10 | 8/10 | **23/30** | Confluence pages are mostly internal; web search volume outside Atlassian Marketplace is low (`0` autocomplete hits) |
| **C14-CAND-11** | 6/10 | 6/10 | 8/10 | **20/30** | No single app marketplace, `0` `"alternative"` autocomplete hits, and legal/compliance PDFs often get stripped of vendor branding |

---

## C14-CAND-05: Jira Test Management API 500s & Missing CI/CD Hooks (Zephyr Essential)

- **Wedge:** Playwright-native Jira Forge test execution & flaky-test traceability app with reliable CI/CD webhook/CLI ingestion and tester-only pricing (eliminating Zephyr's `$6.35–$7.42`/host-Jira-user tax and `500` API errors).

### 15-Second Silent Demo Script
- **Shot 1 (0–5s — Before):** Split screen of QA/Dev pain: a GitHub Actions Playwright job fails to sync results with a red `HTTP 500 Internal Server Error` from Zephyr's API, next to a Jira billing modal charging `$6.35–$7.42 × All 250 Jira Users` even though only 12 people touch QA.
- **Shot 2 (5–10s — 1-Click Action):** Developer installs the Forge app from Atlassian Marketplace, pastes a 3-line `playwright-jira-reporter` snippet into `playwright.config.ts` (or GitHub Actions), and triggers a test run.
- **Shot 3 (10–15s — After):** Test results, failure traces, and a `"Flaky Score: 3x in 7d"` badge appear instantaneously inside the Jira Issue panel with a green status pill: `"0 API 500s • Tester-Only Seats • Built on Atlassian Forge"`.

### Growth Loop Diagram & Bottleneck
- **Loop:** `[CI runs Playwright suite] -> [Open-source GitHub Action / npm reporter posts test summary & Jira traceability link on GitHub/GitLab PR] -> [Reviewers, devs, and contractors see "Playwright -> Jira Traceability by [App]" & click through to flaky trace] -> [Engineering/QA leads install Forge app from Atlassian Marketplace]`
- **Bottleneck:** Jira issue panels are internal to a single company's tenant. Cross-org `K > 0` spread depends on the public/OSS `playwright-jira-reporter` npm package, GitHub Marketplace Action, and PR comment attribution seen by external contributors and multi-org developers.

### Primary Pull Channel + Free-Tool Wedge
- **Marketplace & Search ASO Keywords:** Verified via `verify_trends_and_killcheck.py` (**13 Google Autocomplete suggestions**; HN velocity `emerging` with 1 hit in last 12m vs. 0 prior): `zephyr jira alternative`, `zephyr jira pricing`, `zephyr scale jira pricing`, `zephyr jira plugin pricing`, `xray test management jira pricing`, `tricentis test management for jira pricing`, `best jira test management tool`, `best free test management tools for jira`, `best test case management tools for jira`. Atlassian Marketplace ASO: `test management`, `playwright jira`, `zephyr alternative`, `ci cd test results`.
- **Free-Tool Wedge:** **Zephyr / Xray "All-Jira-User Tax" Calculator & Playwright JUnit-to-Jira Converter** (`/tools/jira-qa-seat-tax-calculator`) — enter total Jira seats vs. active QA seats to show exact annual savings over Zephyr/Xray host-tier pricing, plus a free 1-click Playwright JSON/JUnit report viewer that previews Jira traceability cards.
- **Programmatic SEO & ORB Targets:** `/alternatives/zephyr-essential-jira`, `/alternatives/xray-test-management-pricing`, `/guides/playwright-github-actions-jira-integration`. Launch on Atlassian Marketplace, GitHub Marketplace (Actions), npm (`playwright-jira-reporter`), `r/QualityAssurance`, `r/jira`, and Playwright Discord/X.

### `<3 Min` Self-Serve Onboarding Path
1. **Click 1 (0:30):** Click `"Try it free"` on Atlassian Marketplace to install the Forge app directly into Jira Cloud (zero external hosting).
2. **Click 2 (1:30):** Copy the auto-generated Forge webhook URL + token and paste into the `playwright-jira-reporter` config or GitHub Action secret.
3. **Click 3 (2:30):** Run `npx playwright test` (or re-run latest CI workflow) and watch live pass/fail/flaky traces populate on the linked Jira Issue.

- **Crowd Attention Score:** `8/10`
- **Pull Distribution Score:** `9/10`
- **Self-Serve Conversion Score:** `8/10`

---

## C14-CAND-01: Confluence Cloud Table & Macro Freeze/Failure (Table Filter / Advanced Tables)

- **Wedge:** Lightweight Forge table-filter & editor-mode filtering macro that never freezes on large pages or breaks embedded Jira macros, priced below Stiltsoft Table Filter (`$79/mo` for 1–100 users).

### 15-Second Silent Demo Script
- **Shot 1 (0–5s — Before):** Split screen of Confluence Cloud pain: a 200-row Confluence page with an embedded Jira Issues macro stalls with Chrome's `"Page Unresponsive"` dialog, next to Stiltsoft's `$79/mo` (1–100 users) invoice.
- **Shot 2 (5–10s — 1-Click Action):** Page author installs the Forge macro, wraps the existing Confluence table or Jira macro with `/fast-filter`, and clicks `"Enable Editor & View Filtering"`.
- **Shot 3 (10–15s — After):** Instant `<100ms` column filtering, sorting, and live aggregation work smoothly in both Edit and View mode without breaking the embedded Jira macro, tagged `"Zero Tab Freezes • Built on Forge"`.

### Growth Loop Diagram & Bottleneck
- **Loop:** `[Author embeds fast filterable table on Confluence spec/roadmap page] -> [Shares Confluence page link in Slack, Jira tickets, and external guest/client portals] -> [Teammates & cross-functional leads copy page templates or ask how the table loads instantly] -> [Space/Org admins install via Atlassian Marketplace]`
- **Bottleneck:** Confluence pages stay inside a single workspace except for guest-shared customer/partner pages. Additionally, `verify_trends_and_killcheck.py` showed `0` Google Autocomplete hits on `"confluence table filter alternative"` / `"stiltsoft table filter pricing"` and `0` HN hits in the last 12m (down from 4 prior), meaning pull is heavily concentrated inside Atlassian Marketplace search and Atlassian Community rather than broad web search.

### Primary Pull Channel + Free-Tool Wedge
- **Marketplace ASO Keywords:** `table filter`, `advanced tables`, `pivot table`, `confluence table`, `stiltsoft alternative`, `jira macro filter`.
- **Free-Tool Wedge:** **Confluence Table Bloat & Macro Freeze Benchmark + CSV-to-Confluence Table Formatter** (`/tools/confluence-table-benchmark`) — paste a large HTML/Markdown/CSV table to test render speed, clean broken nested macros, and compare Stiltsoft Table Filter tier pricing vs. lightweight Forge pricing.
- **Programmatic SEO & ORB Targets:** `/alternatives/stiltsoft-table-filter-confluence`, `/alternatives/bob-swift-advanced-tables`, `/guides/fix-confluence-large-table-freeze`. Launch on Atlassian Marketplace, Atlassian Community Forums (`Confluence Cloud`), `r/confluence`, and Atlassian Solution Partner networks.

### `<3 Min` Self-Serve Onboarding Path
1. **Click 1 (0:30):** Click `"Try it free"` on Atlassian Marketplace for 1-click Forge installation into Confluence Cloud.
2. **Click 2 (1:30):** Open any slow Confluence page, type `/fast-filter`, and paste/wrap an existing native table or Jira Issues macro.
3. **Click 3 (2:30):** Filter columns directly inside Edit mode and publish to verify instant rendering with zero macro errors.

- **Crowd Attention Score:** `8/10`
- **Pull Distribution Score:** `7/10`
- **Self-Serve Conversion Score:** `8/10`

---

## C14-CAND-11: EU 2026 Regulatory Compliance Tooling Gaps (EU Pay Transparency 2023/970, PPWR/CRA Declarations, EU AI Act)

- **Wedge:** Self-serve `<3-min` CSV/SBOM compliance diagnostic & audit-ready EU Declaration/Pay-Gap pack generator ahead of 2026–2027 EU Pay Transparency (`2023/970`) and CRA/PPWR deadlines, monetized via Paddle/Lemon Squeezy.

### 15-Second Silent Demo Script
- **Shot 1 (0–5s — Before):** Split screen of EU compliance chaos: a messy HR payroll CSV / CycloneDX SBOM next to a dense 80-page EU Directive PDF and a red countdown banner (`"EU Pay Transparency / CRA Deadline: Mandatory Reporting"`).
- **Shot 2 (5–10s — 1-Click Action):** User drags and drops their payroll CSV (or `sbom.cdx.json`) into the browser tool and clicks `"Run EU 2023/970 & CRA Gap Check"`.
- **Shot 3 (10–15s — After):** Instant red/green diagnostic flags `"2 Roles >5% Pay Gap — Joint Assessment Triggered"` (or `"3 Missing CRA Annex II Fields"`), followed by 1-click `"Export Audit-Ready EU Declaration Pack (PDF/DOCX)"`.

### Growth Loop Diagram & Bottleneck
- **Loop:** `[Company runs diagnostic and exports EU Declaration / Pay-Gap Pack] -> [Sends declaration PDF or public compliance badge to EU enterprise buyers, auditors, or job candidates] -> [Buyers/suppliers inspect declaration footer ("Generated & Checked via [App]") or supplier-readiness link] -> [Upstream suppliers & peer EU SMBs run their own 3-min diagnostic]`
- **Bottleneck:** Formal legal/regulatory declarations are frequently white-labeled or stripped of third-party branding before submission to auditors or enterprise procurement. Moreover, bundling three separate compliance domains (HR Pay Transparency, DevSecOps CRA SBOMs, and Packaging PPWR) splits distribution channels and weakens positioning unless narrowed to a single wedge.

### Primary Pull Channel + Free-Tool Wedge
- **Search & Ecosystem Keywords:** `verify_trends_and_killcheck.py` returned `0` Google Autocomplete hits for `"eu pay transparency alternative"`, `"eu cra sbom alternative"`, and `"ppwr declaration alternative"`, and `0` HN hits in the last 12m (`flat_zero`). Pull cannot rely on `"tool alternative"` queries; instead it must target **deadline-driven regulatory intent**: `eu pay transparency directive 2023/970 calculator`, `5% gender pay gap reporting template`, `eu cra sbom checklist`, `ppwr declaration of conformity generator`.
- **Free-Tool Wedge:** **Free Client-Side EU Pay-Gap `5%` Threshold Checker / CRA SBOM Validator** (`/tools/eu-pay-gap-checker`) — 100% browser-side (zero PII upload) diagnostic that immediately flags whether a company crosses the EU `2023/970` `5%` joint pay assessment threshold, gating the full audit-ready PDF/DOCX remediation pack behind Paddle/Lemon Squeezy checkout.
- **Programmatic SEO & ORB Targets:** `/guides/eu-pay-transparency-2023-970-checklist`, `/templates/eu-cra-declaration-of-conformity`, `/tools/ppwr-packaging-declaration`. Launch on Show HN (for open-source CRA/SBOM CLI angle), LinkedIn (EU HR & Compliance leaders), Product Hunt, and GitHub (`awesome-eu-compliance` / CI actions).

### `<3 Min` Self-Serve Onboarding Path
1. **Click 1 (0:30):** Open the web diagnostic tool (no signup wall) and select regulation (`EU Pay Transparency 2023/970` or `CRA SBOM`).
2. **Click 2 (1:30):** Drop a sample or anonymized payroll CSV / `sbom.cdx.json` processed locally in-browser.
3. **Click 3 (2:30):** View the instant compliance gap score and click `"Unlock Audit-Ready Declaration Pack"` via Paddle/Lemon Squeezy.

- **Crowd Attention Score:** `6/10`
- **Pull Distribution Score:** `6/10`
- **Self-Serve Conversion Score:** `8/10`
