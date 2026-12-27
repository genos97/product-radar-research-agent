# Cycle 11 — Product Radar Final Report

**Date:** 2026-12-26  
**Framework:** Product Radar v3 (`scoring-framework.md` v2 formula)  
**Funnel Summary:** 12 Cycle 11 candidates screened → 8 Early Gate Kills (`cycle_11_rejected.md`) → 4 Shortlisted (`C11-CAND-03`, `C11-CAND-09`, `C11-CAND-10`, `C11-CAND-11`) → 2 Critic P0 Kills (`C11-CAND-03`, `C11-CAND-09`) → **2 Survivors (`>= 70/100`)** requiring 7-day pre-code validation.

---

## Final Scorecard Summary

Formula: `Total_100 = 1.5*Dem + 1.5*Att + 1.5*Dist + 1.2*Wedge + 1.0*Sev + 1.0*Freq + 0.8*Conv + 0.5*Tech + 0.5*Price + 0.5*Time`

| Rank | ID | Concept | Verdict | Score (/100) | Confidence | Est. Year-1 SOM | Day-1 MoR Stack |
|---:|---|---|---|---:|---|---|---|
| **1** | **C11-CAND-11** | **EU CRA SBOM/VEX & ENISA Article 14 Pipeline** | `INVESTIGATE FURTHER (Pre-Code Validation Required)` | **71.7** | `Medium-High` | `$117,600 – $235,200 ARR` | Paddle (`$49–$199/mo`) |
| **2** | **C11-CAND-10** | **Jira Deterministic Epic/Issue Templates Forge App** *(BI half killed)* | `INVESTIGATE FURTHER (Pre-Code Validation Required)` | **71.1** | `Medium` | `$162,000 – $324,000 ARR` *(templates + adjacent)* | Atlassian Marketplace (`Forge 0% <$1M`) |
| — | **C11-CAND-03** | HCP Terraform RUM Pricing & Outage Remediation | `REJECT (P0)` | **0.0** | `High` | — | — |
| — | **C11-CAND-09** | Atlassian Guard SCIM & Jira Paid Add-on Breakage | `REJECT (P0)` | **0.0** | `High` | — | — |

---

## Survivor 1: `C11-CAND-11` — EU CRA SBOM/VEX & ENISA Article 14 Pipeline (`71.7 / 100`)

- **10x Wedge:** A `<3 min` GitHub Action + `$49–$199/mo` SaaS that wraps existing OSS scanners (`Syft`/`Trivy`/CycloneDX) with automated VEX noise filtering, 10-year Annex VII WORM archival, daily KEV-to-shipped-release drift matching, and one-click **ENISA Article 14 24h/72h SRP reporting dossiers**—at 1/5th the price of **Aikido Security** (`$350–$1,050/mo`, [aikido.dev/pricing](https://www.aikido.dev/pricing)) and **FOSSA** ([fossa.com](https://fossa.com/)).
- **Why It Survived:**
  - **Live Regulatory Cliff:** EU CRA **Article 14** 24-hour early warning and 72-hour notification obligations via ENISA's Single Reporting Platform (SRP) went live **September 11, 2026** (with full CE-marking/SBOM enforcement on December 11, 2027).
  - **Genuine OSS Gap:** Free tools like `anchore/sbom-action` ([github.com/anchore/sbom-action](https://github.com/anchore/sbom-action)) and OWASP Dependency-Track ([dependencytrack.org](https://dependencytrack.org/)) generate/ingest SBOMs for `$0` but do not track shipped-release drift for 24h ENISA SRP filings.
  - **Score Breakdown:** `Dem 7.5` (`11.25`) + `Att 7.0` (`10.50`) + `Dist 4.0` (`6.00`) + `Wedge 8.0` (`9.60`) + `Sev 8.5` (`8.50`) + `Freq 8.0` (`8.00`) + `Conv 7.0` (`5.60`) + `Tech 7.5` (`3.75`) + `Price 8.0` (`4.00`) + `Time 9.0` (`4.50`) = **`71.7 / 100`**.
- **Key Risk & 7-Day Pre-Code Test:** `0` Google Autocomplete buyer-intent hits mean inbound search pull is currently weak (`Dist 4.0/10`). Validate before coding by shipping a 1-page VEX/CRA checker + 15s GitHub Action demo and securing `>=3` EU SME CTO pilot commitments at `$49–$149/mo`.

---

## Survivor 2: `C11-CAND-10` — Jira Deterministic Epic/Issue Templates Forge App (`71.1 / 100`)

- **Scope Narrowing (Critic Adjustment):** The original candidate bundled **BI / Power BI Reporting Add-on Decay**, which is **killed (P0)** because **Power BI Connector for Jira** holds **4.7 / 5.0** across ~159 reviews ([marketplace.atlassian.com/apps/1221150/power-bi-connector-for-jira](https://marketplace.atlassian.com/apps/1221150/power-bi-connector-for-jira)). Only the **Deterministic Epic/Issue Templates** wedge survives.
- **10x Wedge:** Native Atlassian Forge app ([developer.atlassian.com/platform/forge/](https://developer.atlassian.com/platform/forge/)) creating deterministic 60+ Epic/Story/Subtask hierarchies in exact order without fragile workflow post-functions, replacing **Issue Templates for Jira** (`3.9/5` stars, [marketplace.atlassian.com/apps/1211044/issue-templates-for-jira](https://marketplace.atlassian.com/apps/1211044/issue-templates-for-jira)) with **0% Forge Marketplace revenue share up to $1M**.
- **Score Breakdown:** `Dem 7.5` (`11.25`) + `Att 5.5` (`8.25`) + `Dist 8.0` (`12.00`) + `Wedge 4.5` (`5.40`) + `Sev 6.5` (`6.50`) + `Freq 8.0` (`8.00`) + `Conv 9.0` (`7.20`) + `Tech 8.5` (`4.25`) + `Price 9.0` (`4.50`) + `Time 7.5` (`3.75`) = **`71.1 / 100`**.
- **Key Risk & 7-Day Pre-Code Test:** Incremental wedge (`4.5/10`) against native Jira Automation (`{{createdIssue.key}}`) and Epic cloning. Validate by posting a 15s ordered-60-subtask demo to 25 recent 1–3★ Deviniti reviewers / Atlassian Community threads and securing `>=5` paid pilot waitlist signups.

---

## Rejected in Critic Review (`P0`)

- **`C11-CAND-03` (HCP Terraform RUM Pricing & Outage Remediation):** Killed due to `$0` OSS stack ([opentofu.org](https://opentofu.org/) state encryption + S3 native locking + [trivy.dev](https://trivy.dev/) / [checkov.io](https://www.checkov.io/)), drop-in incumbent **Scalr** ([scalr.com/pricing](https://scalr.com/pricing)) with zero RUM fees, and post-`HCSEC-2026-64` trust paradox.
- **`C11-CAND-09` (Atlassian Guard SCIM & Jira Paid Add-on Breakage):** Killed because Atlassian's official **GitHub for Atlassian** ([marketplace.atlassian.com/apps/1219592/github-for-atlassian](https://marketplace.atlassian.com/apps/1219592/github-for-atlassian)) is **$0 (Free)**, Guard SCIM ([atlassian.com/software/guard/pricing](https://www.atlassian.com/software/guard/pricing)) cannot be unbundled via Forge, and BigPicture ([marketplace.atlassian.com/apps/1212259/bigpicture-ppm-strategic-portfolio-management-for-jira](https://marketplace.atlassian.com/apps/1212259/bigpicture-ppm-strategic-portfolio-management-for-jira)) exceeds `<=4 weeks` scope.
