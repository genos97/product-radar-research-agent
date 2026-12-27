# Cycle 14 — Product Radar Final Report

**Date:** 2026-12-26  
**Pipeline Version:** Product Radar v3  
**Summary:** 11 candidates screened in Cycle 14 (`8` killed in Phase-2 Early Kill Check; `3` advanced to Specialist Dossiers and Fatal Flaw Critic teardown). **All 3 shortlisted candidates (`C14-CAND-01`, `C14-CAND-05`, `C14-CAND-11`) received `REJECT (P0)`** after independent web verification confirmed `$0` Forge incumbents, native HRIS bundling, and prior-cycle catalog overlap. **0 candidates** were promoted to `master_product_catalog`.

---

## Cycle 14 Final Scorecard

Formula: `Total_100 = 1.5*Dem + 1.5*Att + 1.5*Dist + 1.2*Wedge + 1.0*Sev + 1.0*Freq + 0.8*Conv + 0.5*Tech + 0.5*Price + 0.5*Time`

| ID | Concept | Verdict | Score / 100 | Confidence | Est. SOM ARR | MoR Stack |
|---|---|---|---:|---|---|---|
| **C14-CAND-05** | Jira Test Management API 500s & Missing CI/CD Hooks (Zephyr Essential) | **`REJECT (P0)`** | **80.8** | High | `$128.5K–$257.0K` | Atlassian Marketplace (Forge) / Paddle |
| **C14-CAND-01** | Confluence Cloud Table & Macro Freeze/Failure (Table Filter / Advanced Tables) | **`REJECT (P0)`** | **73.6** | High | `$70.6K–$141.1K` | Atlassian Marketplace (Forge `0% <$1M`) |
| **C14-CAND-11** | EU 2026 Regulatory Compliance Tooling Gaps (Pay Transparency 2023/970, CRA/PPWR) | **`REJECT (P0)`** | **60.5** | High | `$44.8K–$89.6K` | Paddle (`5% + $0.50`) |

---

## Detailed Verdict & Evidence Summary

### 1. C14-CAND-05 — Jira Test Management API 500s & Missing CI/CD Hooks (`REJECT (P0)`, `80.8/100`)
- **Why It Failed P0:** Despite strong demand (`23,800+` combined Zephyr Essential/Scale installs at `$6.35–$7.42`/host-user/mo), **Playwright Results for Jira** already delivers Playwright CI ingestion, browser matrices, and flaky-test detection inside Jira on Atlassian Forge for **`$0` Free**. Standalone tester-seat SaaS alternatives **Testmo** (`$59/mo` for 5 users) and **Qase** (Free up to 4 users, `$35/user/mo`) already own the external market, Atlassian Forge **User-Based Billing** removes the billing-arbitrage moat, and `C3-CAND-01` already occupies this slot in the master catalog.
- **Verified Evidence:** [Zephyr Essential](https://marketplace.atlassian.com/apps/1014681/zephyr-essential-test-management-for-jira), [Testmo Pricing](https://www.testmo.com/pricing/), [Qase Pricing](https://qase.io/pricing/), [Atlassian Forge](https://developer.atlassian.com/platform/forge/)

### 2. C14-CAND-01 — Confluence Cloud Table & Macro Freeze/Failure (`REJECT (P0)`, `73.6/100`)
- **Why It Failed P0:** Although Stiltsoft Table Filter charges `$79/mo` (`1–100` users) and Bob Swift Advanced Tables charges `$1,210/yr` (`100` users), **Aura Table Filter for Confluence** and **Simple Tables for Confluence** already provide **`$0` Free** Forge-native table filtering, grouping, and aggregations. **Smart Tables for Confluence** already occupies the paid Forge slot, **Confluence Databases** provides `$0` native filtering, and `0` autocomplete / `0` 12m HN hits confirm zero external search pull.
- **Verified Evidence:** [Stiltsoft Table Filter](https://marketplace.atlassian.com/apps/27447/table-filter-charts-spreadsheets-for-confluence), [Bob Swift Advanced Tables](https://marketplace.atlassian.com/apps/197/advanced-tables-for-confluence), [Smart Tables](https://marketplace.atlassian.com/apps/1218080/smart-tables-for-confluence-table-filter-charts), [Atlassian Forge](https://developer.atlassian.com/platform/forge/)

### 3. C14-CAND-11 — EU 2026 Regulatory Compliance Tooling Gaps (`REJECT (P0)`, `60.5/100`)
- **Why It Failed P0:** EU Pay Transparency Directive `2023/970` reporting (due June 7, 2027 for `150+` employee firms; `<100` exempt at EU level; `100–149` deferred to June 7, 2031) is **already bundled natively** into the HRIS platforms those mid-market firms run (**Personio**, **HiBob**, **Deel**, **Workday**). Furthermore, `150–249` employee firms report only once every 3 years (extreme fix-once churn cliff), search/HN pull is `0` (`flat_zero`), and bundling HR (Pay Transparency), DevSecOps (CRA—already covered by `C11-CAND-11`), and Packaging (PPWR) fragments the buyer persona.
- **Verified Evidence:** [EU Directive 2023/970](https://eur-lex.europa.eu/eli/dir/2023/970/oj), [HiBob](https://www.hibob.com/), [Deel](https://www.deel.com/), [Workday](https://www.workday.com/), [Figures](https://figures.hr/)

---

## Master Product Catalog Action
- **Additions:** **0** (all Cycle 14 candidates rejected at P0; zero quota padding).
