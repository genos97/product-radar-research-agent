# Cycle 11 Distribution & Crowd Attention Analysis

**Ranking (Zero-Ad-Budget Distribution Potential):**
1. **C11-CAND-03 (HCP Terraform RUM Pricing Shock & Outage Credential Remediation): 24/30**
2. **C11-CAND-10 (Jira Issue Templates & BI Reporting Add-on Reliability Decay): 23/30**
3. **C11-CAND-09 (Atlassian Guard SCIM Federation & Jira Paid Add-on Breakage): 21/30**
4. **C11-CAND-11 (EU Cyber Resilience Act (CRA) & CI/CD SBOM/VEX Enforcement Gap): 18/30**

| Candidate | Crowd Attention | Pull Distribution | Self-Serve Conversion | Total | Primary Bottleneck |
| :--- | :---: | :---: | :---: | :---: | :--- |
| **C11-CAND-03** | 8/10 | 9/10 | 7/10 | **24/30** | Production `.tfstate` migration and cloud IAM/OIDC credential trust create higher onboarding friction than a 1-click SaaS plugin; `K > 0` is mostly org-internal outside OSS repos and consultancies |
| **C11-CAND-10** | 6/10 | 8/10 | 9/10 | **23/30** | Enterprise Jira templates and Power BI connectors have low muted-feed drama on X/HN; `K > 0` depends on Atlassian Solution Partners and internal BI report viewers |
| **C11-CAND-09** | 6/10 | 7/10 | 8/10 | **21/30** | Webhook-synced Git panels and lightweight Gantt views are subtle in 15s demos and stay strictly internal to the company's Jira + Git org; onboarding requires both Jira Admin and GitHub/GitLab webhook scope |
| **C11-CAND-11** | 7/10 | 4/10 | 7/10 | **18/30** | `0` Google Autocomplete hits on both `cyber resilience act` and `cyclonedx sbom` buyer-intent templates, plus declining HN velocity on `cyclonedx sbom` (`0.75x` YoY), forcing reliance on regulatory education rather than existing search pull |

---

## C11-CAND-03: HCP Terraform RUM Pricing Shock & Outage Credential Remediation

- **Wedge:** Flat-rate Terraform/OpenTofu remote state, Slack/PR apply-approval gates, and continuous workspace/statefile secret-hygiene & rotation (avoiding HCP's $0.10-$0.99/resource/mo RUM shock and Dec 2026 HCSEC-2026-64 outage single-vendor lock-in).

### 15-Second Silent Demo Script
- **Shot 1 (0–5s — Before):** Split screen of DevOps pain: an HCP Terraform `$0.10–$0.99/resource/mo` RUM billing spike invoice sits next to a red `HCSEC-2026-64` outage banner and an unencrypted `.tfstate` secret-exposure alert.
- **Shot 2 (5–10s — 1-Click Action):** Engineer pastes an HCP workspace import token, clicks `"Migrate State + Enable PR/Slack Gate"`, and toggles `"Auto-Rotate Exposed State Secrets"`.
- **Shot 3 (10–15s — After):** GitHub PR receives a clean `plan` diff + secret-hygiene summary comment with an `"Approve Apply in Slack"` button, statefile secrets flip green (`"Encrypted & Rotated"`), and billing stamps `"Flat Rate • Unlimited Resources"`.

### Growth Loop Diagram & Bottleneck
- **Loop:** `[Engineer opens Terraform/OpenTofu PR] -> [Bot posts formatted Plan Diff, Secret-Hygiene Badge & Slack Apply-Approval card] -> [External contractors, DevOps peers on OSS repos, and multi-org consultants see the clean PR/Slack gate] -> [Click attribution link & install on their own org]`
- **Bottleneck:** Most Terraform/OpenTofu repositories are private to one organization, so `K > 0` relies heavily on DevOps consultancies, platform-engineering contractors, and open-source infrastructure modules rather than consumer-facing sharing.

### Primary Pull Channel + Free-Tool Wedge
- **Search & Trend Evidence (`verify_trends_and_killcheck.py`):**
  - `"hcp terraform"` returned `9` Google Autocomplete suggestions (`"hcp terraform alternative"`, `"hcp terraform pricing"`, `"hcp terraform cost"`, `"hcp terraform cost estimation"`, `"hcp terraform cloud pricing"`) with `48` HN hits in the last 12m vs `5` in the prior 12m (`9.6x` YoY, `rising`).
  - `"terraform cloud"` returned `13` Google Autocomplete suggestions (`"terraform cloud alternative"`, `"terraform cloud alternatives open source"`, `"terraform cloud free alternative"`, `"self hosted terraform cloud alternative"`, `"terraform cloud pricing calculator"`, `"terraform cloud pricing change"`) with `759` HN hits vs `627` prior 12m (`1.21x` YoY, `rising`).
  - Target channels: **High-intent Competitor Search + DevOps Communities** (`r/devops`, `r/terraform`, Hacker News, OpenTofu Discord/GitHub).
- **Free-Tool Wedge:** **HCP Terraform RUM Bill Shock & Statefile Secret Scanner** (`/tools/hcp-rum-calculator-and-state-audit`) — paste resource count or drop a local `.tfstate` in-browser (client-side only) to calculate exact monthly HCP RUM spend vs. flat-rate savings and flag plaintext credentials in state.
- **Programmatic SEO & ORB Targets:** `/alternatives/hcp-terraform-rum-pricing`, `/alternatives/terraform-cloud-open-source`, `/guides/migrate-hcp-terraform-state-to-opentofu`, `/guides/hcsec-2026-64-statefile-secret-rotation`.

### `<3 Min` Self-Serve Onboarding Path
1. **Click 1 (0:30):** Sign in via GitHub/GitLab OAuth and select an existing Terraform/OpenTofu repo.
2. **Click 2 (1:30):** Copy the generated 3-line `backend` / OIDC snippet (or run read-only state import preview from HCP).
3. **Click 3 (2:30):** Open a test PR (or click `"Simulate Plan + Secret Hygiene Scan"`) to see the live PR plan comment and Slack approval gate.

- **Crowd Attention Score:** `8/10`
- **Pull Distribution Score:** `9/10`
- **Self-Serve Conversion Score:** `7/10`

---

## C11-CAND-10: Jira Issue Templates & BI Reporting Add-on Reliability Decay

- **Wedge:** Reliable, deterministic Jira Cloud Forge/Connect add-on for ordered multi-level Epic/Issue templates (solving 60+ out-of-order task regressions) and filter-safe BI/Power BI export via Atlassian Marketplace ASO and billing.

### 15-Second Silent Demo Script
- **Shot 1 (0–5s — Before):** Screen capture of an incumbent Jira template app spawning 60+ subtasks in scrambled order (`Task 14 -> Task 3 -> Task 42`) alongside a Power BI Jira connector `"Timeout / Filter Dropped"` error.
- **Shot 2 (5–10s — 1-Click Action):** Jira admin clicks `"Apply Deterministic Epic Template"` (or `"Export Filter-Safe Power BI Feed"`) directly inside Jira Cloud.
- **Shot 3 (10–15s — After):** All 60+ Epic/Story/Subtask items render in exact `1 -> 2 -> 3 ... -> 60` sequence in 2 seconds, and Power BI refreshes cleanly with JQL filters intact (`"100% Order & Filter Parity"`).

### Growth Loop Diagram & Bottleneck
- **Loop:** `[Jira Admin builds ordered Epic template or publishes JQL-safe Power BI feed] -> [PMs, Scrum Masters, and BI stakeholders consume spawned Epics & live Power BI dashboards across departments] -> [Atlassian Solution Partners & Jira consultants migrating broken client sites adopt the reliable Forge add-on] -> [Install via Atlassian Marketplace across client instances]`
- **Bottleneck:** Workflows stay inside a single company's Jira Cloud and BI tenant; `K > 0` depends on Atlassian Solution Partners, cross-team Power BI report sharing, and Marketplace review velocity.

### Primary Pull Channel + Free-Tool Wedge
- **Marketplace ASO & Trend Evidence (`verify_trends_and_killcheck.py`):**
  - `"power bi connector jira"` returned `43` Google Autocomplete suggestions across its sub-queries (including `"power bi connector for jira pricing"`, `"power bi connector price"`, `"how to automate power bi dashboard refresh"`), with `0` vs `0` HN hits (`flat_zero`), confirming demand lives in **Google enterprise search & Atlassian Marketplace** rather than HN.
  - `"jira issue templates"` returned `9` Google Autocomplete suggestions across sub-queries (`"jira ticket alternative"`, `"jira ticket pricing"`, `"how to automate jira ticket creation"`), with `3` vs `1` HN hits (`3.0x` YoY, `rising`).
  - Target channels: **Atlassian Marketplace ASO** (`issue templates`, `epic templates`, `power bi connector for jira`, `jira bi export`, `ordered subtasks`) + Atlassian Community troubleshooting threads.
- **Free-Tool Wedge:** **Jira Epic-Tree Order & Power BI OData Filter Validator** (`/tools/jira-template-order-and-jql-validator`) — paste a CSV/JSON task hierarchy or JQL filter to preview deterministic creation order and detect Power BI OData pagination/filter truncation before installing.
- **Programmatic SEO & ORB Targets:** `/alternatives/intenso-issue-templates-jira`, `/alternatives/alpha-serve-power-bi-connector-jira`, `/guides/fix-out-of-order-jira-subtasks-templates`. Launch on Atlassian Community, `r/jira`, and Power BI user groups.

### `<3 Min` Self-Serve Onboarding Path
1. **Click 1 (0:30):** Click `"Get it now"` on Atlassian Marketplace for Jira Cloud (native Atlassian OAuth and unified billing).
2. **Click 2 (1:30):** Pick an existing Epic to clone as an ordered template (or select a saved JQL filter for Power BI).
3. **Click 3 (2:30):** Click `"Create Ordered Epic"` to verify exact `1..60+` task sequence (or paste the generated OData URL into Power BI).

- **Crowd Attention Score:** `6/10`
- **Pull Distribution Score:** `8/10`
- **Self-Serve Conversion Score:** `9/10`

---

## C11-CAND-09: Atlassian Guard SCIM Federation & Jira Paid Add-on Breakage

- **Wedge:** Lightweight, webhook-driven Atlassian Forge/Connect Jira Cloud add-ons replacing bloated paid Marketplace apps (e.g., Git Integration for Jira failing at 3,000+ repos or BigPicture upgrade blockers) with native Atlassian Marketplace ASO and billing.

### 15-Second Silent Demo Script
- **Shot 1 (0–5s — Before):** Incumbent Git Integration for Jira freezes with `"Indexing Timeout: 3,000+ Repos"` next to a BigPicture `"Upgrade Blocker"` modal.
- **Shot 2 (5–10s — 1-Click Action):** Jira admin installs the lightweight Forge/Connect add-on and pastes one org-level GitHub/GitLab webhook URL (zero full-repo polling).
- **Shot 3 (10–15s — After):** Commits, branches, and PR statuses pop into the Jira Issue Dev Panel in `<200ms` with a green status pill: `"5,000+ Repos • Webhook-Only • Zero Polling Bloat"`.

### Growth Loop Diagram & Bottleneck
- **Loop:** `[Developer pushes branch/PR with Jira issue key] -> [Instant webhook-driven Dev Panel updates on Jira tickets viewed by PMs & engineering leads] -> [Multi-client Atlassian admins & contractors frustrated by 3,000+ repo timeouts notice instant sync] -> [Search Atlassian Marketplace & install]`
- **Bottleneck:** Strictly internal to the organization's Jira Cloud and private Git repositories; produces almost zero external viewer touchpoints outside contractors and Atlassian consultants.

### Primary Pull Channel + Free-Tool Wedge
- **Marketplace ASO & Trend Evidence (`verify_trends_and_killcheck.py`):**
  - `"git integration for jira"` returned `4` Google Autocomplete suggestions (`"jira and alternatives"`, `"can we integrate jira with github"`), with `20` vs `14` HN hits (`1.43x` YoY, `rising`).
  - `"bigpicture jira"` returned `6` Google Autocomplete suggestions (`"jira bigpicture alternative"`, `"bigpicture jira pricing"`), with `23` vs `14` HN hits (`1.64x` YoY, `rising`).
  - Target channels: **Atlassian Marketplace ASO** (`git integration for jira`, `github jira integration`, `bigpicture alternative`, `lightweight jira gantt`) + Atlassian Community threads on repo-scaling limits and upgrade blockers.
- **Free-Tool Wedge:** **Jira Git-Scale & Marketplace Seat Savings Calculator** (`/tools/jira-git-scale-estimator`) — enter repo count, daily commit volume, and Jira user tier to benchmark webhook-only sync vs. polling timeouts and calculate Marketplace seat savings.
- **Programmatic SEO & ORB Targets:** `/alternatives/git-integration-for-jira-3000-repos`, `/alternatives/bigpicture-jira-alternative`, `/guides/webhook-only-git-sync-jira-cloud`. Launch on Atlassian Community, `r/jira`, and Atlassian Partner forums.

### `<3 Min` Self-Serve Onboarding Path
1. **Click 1 (0:30):** Install from Atlassian Marketplace for Jira Cloud (native OAuth and Atlassian billing).
2. **Click 2 (1:30):** Authorize the GitHub/GitLab App or copy the org-level webhook URL + secret into Git settings.
3. **Click 3 (2:30):** Open any Jira issue referenced in a recent branch/PR to see live commit and PR status immediately without waiting for a repo backfill.

- **Crowd Attention Score:** `6/10`
- **Pull Distribution Score:** `7/10`
- **Self-Serve Conversion Score:** `8/10`

---

## C11-CAND-11: EU Cyber Resilience Act (CRA) & CI/CD SBOM/VEX Enforcement Gap

- **Wedge:** GitHub Action + SaaS compliance pipeline that auto-generates signed CycloneDX SBOMs, filters non-exploitable CVEs via VEX, tracks release drift, and exports ENISA Article 14 24h/72h reporting dossiers (live Sept 2026 mandate).

### 15-Second Silent Demo Script
- **Shot 1 (0–5s — Before):** GitHub Actions release check fails with `"142 Critical/High CVEs"` next to an empty `"ENISA Article 14 24h Reporting Dossier"` deadline warning.
- **Shot 2 (5–10s — 1-Click Action):** Maintainer pastes 4 lines of `uses: .../cra-sbom-vex@v1` into `.github/workflows/release.yml` and clicks `"Run Workflow"`.
- **Shot 3 (10–15s — After):** PR check flips green (`"139 Non-Exploitable via VEX • 3 Actionable"`), signed CycloneDX SBOM attaches to the GitHub Release, and `"Export ENISA 24h/72h Dossier"` generates a ready-to-file PDF.

### Growth Loop Diagram & Bottleneck
- **Loop:** `[Maintainer runs CRA Action on release] -> [Attaches signed CycloneDX SBOM + VEX badge to GitHub Release & sends compliance dossier to EU enterprise buyers] -> [Downstream OEMs & OSS dependents inspect the VEX/SBOM bundle] -> [Adopt the Action to satisfy their own CRA supply-chain mandate]`
- **Bottleneck:** Public release badges and customer compliance packets create genuine external touchpoints, but conversion stalls if downstream buyers do not yet treat ENISA Article 14 / CycloneDX VEX as an urgent blocker.

### Primary Pull Channel + Free-Tool Wedge
- **Search & Trend Evidence (`verify_trends_and_killcheck.py`):**
  - `"cyber resilience act"` returned `0` Google Autocomplete suggestions across all 12 buyer-intent templates (`AUTO_REJECT` in `verify_trends_and_killcheck.py`), despite `97` vs `75` HN hits (`1.29x` YoY, `rising`).
  - `"cyclonedx sbom"` returned `0` Google Autocomplete suggestions across all 4 templates (`AUTO_REJECT`), with declining HN velocity (`47` vs `63`, `0.75x` YoY, `declining`).
  - Target channels: **GitHub Marketplace** (`sbom`, `cyclonedx`, `vex`, `eu cra`, `enisa`) + regulatory compliance content targeting EU software/IoT manufacturers.
- **Free-Tool Wedge:** **EU CRA Applicability & VEX Noise-Reduction Scanner** (`/tools/eu-cra-sbom-vex-checker`) — upload a `CycloneDX` JSON or lockfile in-browser to preview how many CVE alerts are suppressed as non-exploitable via VEX and check EU CRA Article 14 scope.
- **Programmatic SEO & ORB Targets:** `/guides/eu-cra-article-14-24h-72h-enisa-reporting`, `/guides/filter-false-positive-cves-with-vex-github-actions`, `/alternatives/manual-cyclonedx-sbom-compliance`. Launch on Hacker News, `r/cybersecurity`, `r/devops`, and EU OSS security mailing lists.

### `<3 Min` Self-Serve Onboarding Path
1. **Click 1 (0:30):** Install the app from GitHub Marketplace and copy the 4-line workflow YAML snippet.
2. **Click 2 (1:30):** Commit the workflow file to a repo with a lockfile or container image.
3. **Click 3 (2:30):** View the PR check showing VEX-filtered CVEs, signed CycloneDX artifact, and 1-click ENISA Article 14 dossier preview.

- **Crowd Attention Score:** `7/10`
- **Pull Distribution Score:** `4/10`
- **Self-Serve Conversion Score:** `7/10`
