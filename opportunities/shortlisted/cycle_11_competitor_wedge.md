# Cycle 11 — Competitor & 10x Wedge Analysis

**Evaluation Date:** 2026-12-26  
**Analyst Role:** `product-radar-competitor-wedge`  
**Scope:** 3-Layer Existence Check (Direct Paid, Ecosystem Plugins, Free Defaults/Workarounds) + 10x Wedge Verification across `C11-CAND-03`, `C11-CAND-09`, `C11-CAND-10`, and `C11-CAND-11`.

---

## Summary Ranking

| Rank | Candidate ID | Name | Wedge Score | Confidence | Verdict |
| :--- | :--- | :--- | :---: | :---: | :--- |
| 1 | `C11-CAND-11` | EU Cyber Resilience Act (CRA) & CI/CD SBOM/VEX Enforcement Gap | **8.0 / 10** | High | **Strong Wedge** (Live Sept 2026 ENISA 24h/72h mandate + 1/5th price vs. enterprise SCA) |
| 2 | `C11-CAND-03` | HCP Terraform RUM Pricing Shock & Outage Credential Remediation | **5.5 / 10** | Medium-High | **Crowded Wedge** (TACOS alternatives already exist; only secret-hygiene/OIDC angle differentiates) |
| 3 | `C11-CAND-10` | Jira Issue Templates & BI Reporting Add-on Reliability Decay | **4.5 / 10** | High | **Incremental / Split** (Power BI Connector is 4.8–5.0★; Issue Templates fix is narrow) |
| 4 | `C11-CAND-09` | Atlassian Guard SCIM Federation & Jira Paid Add-on Breakage | **3.5 / 10** | High | **Weak Wedge** (Free native `GitHub for Jira` + `Jira Automation` already cover lightweight hooks) |

---

## 1. C11-CAND-03 — HCP Terraform RUM Pricing Shock & Outage Credential Remediation

### 3-Layer Competitor Matrix

| Name | Layer | Live Pricing | Verified Weakness | Source URL |
| :--- | :--- | :--- | :--- | :--- |
| **HCP Terraform** | Layer 1 (Direct Paid) | Free ≤500 resources; Essentials ~$0.10/resource/mo; Standard ~$0.47/resource/mo; Premium ~$0.99/resource/mo | Unpredictable RUM bill spikes (500–600% on dormant/modular resources); Dec 5–9, 2026 `HCSEC-2026-64` CI compromise & service suspension forced static secret rotation | [hashicorp.com](https://www.hashicorp.com/pricing), [hashicorp.com (HCSEC-2026-64)](https://www.hashicorp.com/security) |
| **Scalr** | Layer 1 (Direct Paid) | Free ≤50 runs/mo; Business ~$99/mo for 100 runs (~$0.99/run) | Strictly Terraform/OpenTofu; administrative UI; does not automate statefile secret hygiene or post-outage credential rotation | [scalr.com](https://www.scalr.com/pricing) |
| **Spacelift** | Layer 1 (Direct Paid) | Free (2 users); paid worker-concurrency blocks; Enterprise custom quote | Idle worker waste or queue bottlenecks; SAML/SSO & audit logs gated behind enterprise contracts; steep OPA learning curve | [spacelift.io](https://spacelift.io/pricing) |
| **env0** | Layer 1 (Direct Paid) | Free ≤250 runs/mo (30 active envs); paid per-run/environment tiers | Costs scale with workspace/user growth; adds another dashboard alongside native CI | [env0.com](https://www.env0.com/pricing) |
| **Digger / OpenTaco** | Layer 2 (Ecosystem) | OSS core (free in your CI); paid Digger Pro tier | Inherits GitHub Actions/GitLab CI queue delays; debugging requires digging through CI logs; no continuous statefile secret scanner | [opentaco.dev](https://opentaco.dev) |
| **Terrateam** | Layer 2 (Ecosystem) | Free small team tier; paid Team/Enterprise GitHub App tiers | Coupled to GitHub PRs; lacks continuous statefile credential-hygiene & rotation workflows | [terrateam.io](https://terrateam.io) |
| **OpenTofu + S3 Native Lock + OIDC** | Layer 3 (Free Default) | $0 software (OpenTofu MPL 2.0 + pennies for S3 `use_lockfile = true`) | Zero built-in Slack/PR approval UX, drift dashboard, or automated secret-hygiene/rotation | [opentofu.org](https://opentofu.org) |
| **Atlantis** | Layer 3 (Free Workaround) | $0 OSS (self-hosted) | High self-hosting overhead (webhooks, tokens, container security); lacks native drift detection, RBAC, and secret hygiene | [runatlantis.io](https://www.runatlantis.io) |

### Exact 10x Wedge Statement
Flat-rate remote state + Slack/PR apply gates are already commoditized by Scalr, Digger, and Atlantis; the only defensible wedge is **Newly Unlocked Capability + 1/5th Price**: a drop-in HCP Terraform state/run proxy that eliminates RUM billing while continuously scanning statefiles/workspaces for static secrets and auto-migrating teams to short-lived OIDC credentials after `HCSEC-2026-64`.

### Switching Trigger & Switching Cost
- **Switching Trigger:** Teams hit by 500%+ HCP Terraform RUM renewals or rattled by the Dec 2026 `HCSEC-2026-64` outage and HashiCorp's guidance to rotate static workspace variables and migrate to OIDC.
- **Switching Cost:** Low-to-medium if compatible with Terraform CLI/API remote backend (`terraform init -migrate-state`), but **high competitive friction** because Scalr already markets itself as a drop-in HCP replacement and OpenTofu + S3 native locking + GitHub Actions OIDC costs ~$0.

### Wedge Score: `5.5 / 10` (Confidence: Medium-High)
- **Why not higher:** TACOS (Terraform Automation & Collaboration Software) is heavily crowded across all 3 layers. Escaping RUM pricing alone is not a 10x wedge when Scalr, Digger, Terrakube, and Atlantis already do it.

---

## 2. C11-CAND-09 — Atlassian Guard SCIM Federation & Jira Paid Add-on Breakage

### 3-Layer Competitor Matrix

| Name | Layer | Live Pricing | Verified Weakness | Source URL |
| :--- | :--- | :--- | :--- | :--- |
| **Atlassian Guard Standard** | Layer 1 (Direct Paid) | ~$3.00–$4.50/managed org user/mo (Premium higher) | Charged across *all* managed Atlassian org users even if only a subset uses Jira; SCIM cannot be unbundled by third-party Forge apps | [atlassian.com](https://www.atlassian.com/software/guard/pricing) |
| **Git Integration for Jira (GitKraken)** | Layer 1 (Direct Paid) | Jira user-tiered Marketplace pricing (30-day free trial) | Rated ~4.4/5 (340+ reviews); initial backfill bottlenecks, OAuth/PAT drops, and 2GB JGit object / indexing lag at 3,000–10,000+ repos | [marketplace.atlassian.com](https://marketplace.atlassian.com/apps/4984/com.xiplink.jira.git.jira_git_plugin?tab=reviews) |
| **BigPicture (Appfire)** | Layer 1 (Direct Paid) | Free ≤10 users; Standard user-tiered; Advanced adds ~$100/mo base + user tiers | Rated ~3.9/5 (500+ reviews); steep learning curve, Gantt lag on large portfolios, staged version upgrade blockers | [marketplace.atlassian.com](https://marketplace.atlassian.com/apps/1212259/eu.softwareplant.bigpicture?tab=reviews) |
| **GitHub for Jira (Official)** | Layer 2 (Ecosystem) | **$0 (Free native Atlassian app)** | Less flexible for obscure self-hosted Git servers, but covers branches, commits, PRs, deployments, and smart commits natively | [marketplace.atlassian.com](https://marketplace.atlassian.com/apps/1219592/github-for-jira) |
| **Jira Automation (Built-in)** | Layer 2 (Ecosystem) | Included in Jira Cloud plans | Execution limits on lower tiers, but handles PR-opened/merged issue transitions natively | [atlassian.com](https://www.atlassian.com) |
| **Jira Plans / Native Webhooks + REST** | Layer 3 (Free Default) | Included in Jira Premium (Plans) / $0 webhooks | Requires admin setup for custom webhooks; Plans lacks deep Waterfall/resource capacity vs. BigPicture | [atlassian.com](https://www.atlassian.com) |

### Exact 10x Wedge Statement
No 10x wedge verified: Atlassian's own **free** `GitHub for Jira` + `Jira Automation` already own the lightweight webhook-driven Git-to-Jira workflow, while replacing BigPicture's full PPM/Gantt engine or Atlassian's org-level SCIM is either out of API scope or just a "slightly cleaner UI" rebuild.

### Switching Trigger & Switching Cost
- **Switching Trigger:** Large orgs hitting JGit indexing lag at 3,000+ repos or BigPicture upgrade friction.
- **Switching Cost:** High migration pain for BigPicture (box hierarchies, resource plans, custom fields); near-zero urgency for Git integration because teams already on GitHub/GitLab/Bitbucket can switch to free native Atlassian apps.

### Wedge Score: `3.5 / 10` (Confidence: High)
- **Why low:** Fails the Wedge Verification Rule ("reject same app with slightly cleaner UI"). Layer 2 already offers a $0 native substitute (`GitHub for Jira`) for the lightweight webhook slice, and SCIM federation is locked to Atlassian Guard.

---

## 3. C11-CAND-10 — Jira Issue Templates & BI Reporting Add-on Reliability Decay

### 3-Layer Competitor Matrix

| Name | Layer | Live Pricing | Verified Weakness | Source URL |
| :--- | :--- | :--- | :--- | :--- |
| **Issue Templates for Jira (Deviniti/Intenso)** | Layer 1 (Direct Paid) | Free ≤10 users; ~$162/yr (11–15), ~$1,080/yr (51–100), ~$3,010/yr (501–600) | Rated ~3.6–3.9/5 (120+ reviews); child tasks/subtasks generated out of order, missing workflow post-functions silently breaking subtask creation, legacy Data Center UI | [marketplace.atlassian.com](https://marketplace.atlassian.com/apps/1211044/com.intenso.jira.issue-templates?tab=reviews) |
| **Power BI Connector for Jira (Alpha Serve)** | Layer 1 (Direct Paid) | Free ≤10 users; scales by total Jira user count | Rated **4.8–5.0/5** (high reliability); main complaints are Jira whole-instance seat tax and OData timeouts on massive unfiltered changelogs | [marketplace.atlassian.com](https://marketplace.atlassian.com/apps/1221150/com.alphaserve.powerbi-connector-jira?tab=reviews) |
| **Dashboard Hub (Appfire / RoninPixels)** | Layer 1 (Direct Paid) | Free ≤10 users; ~$965/yr (50 users) | Rated ~4.3–4.6/5; whole-instance Jira seat tax; less flexible than full external BI | [marketplace.atlassian.com](https://marketplace.atlassian.com/apps/1223898/com.roninpixels.dashboards.jira?tab=reviews) |
| **Easy Templates / Custom Charts** | Layer 1 (Direct Paid) | Free ≤10 users; Custom Charts from $10.50/mo (≤10 users) | Still subject to Atlassian Marketplace per-seat scaling | [marketplace.atlassian.com](https://marketplace.atlassian.com/apps/1222453/easy-templates-work-issue-templates-for-jira) |
| **Jira Automation / Smart Checklists** | Layer 2 (Ecosystem) | Jira Automation built-in; Smart Checklists user-tiered | Automation lacks clean 60+ ordered hierarchy UI; Smart Checklists uses in-issue lists rather than real Jira child issues | [atlassian.com](https://www.atlassian.com) |
| **CSV Import / REST API Scripts / Clone** | Layer 3 (Free Workaround) | $0 (native Jira CSV / Python REST scripts) | Manual CSV prep or engineering script maintenance for non-technical PMs | [atlassian.com](https://www.atlassian.com) |

### Exact 10x Wedge Statement
Only the **templates** half has verified reliability pain (3.6–3.9★ out-of-order tasks and broken post-functions), whereas Alpha Serve's Power BI Connector is a **4.8–5.0★** incumbent; a deterministic Forge app for ordered 60+ Epic/Issue hierarchies without workflow post-functions is a cleaner replacement, not a 10x wedge.

### Switching Trigger & Switching Cost
- **Switching Trigger:** Admins frustrated by Deviniti's out-of-order Epic/subtask generation or broken JSM post-functions; large Jira orgs resenting paying Marketplace seat tax for all users when only 5 analysts use Power BI.
- **Switching Cost:** Low for templates (re-creating JSON/issue templates), but Atlassian Marketplace billing still forces per-Jira-seat pricing unless billed off-platform.

### Wedge Score: `4.5 / 10` (Confidence: High)
- **Why not higher:** Half the premise ("BI Reporting Add-on Reliability Decay") is contradicted by live Marketplace ratings (Power BI Connector sits at 4.8–5.0★, Dashboard Hub at 4.3–4.6★). The Issue Templates angle is a real bug fix, but incremental against Easy Templates + Jira Automation.

---

## 4. C11-CAND-11 — EU Cyber Resilience Act (CRA) & CI/CD SBOM/VEX Enforcement Gap

### 3-Layer Competitor Matrix

| Name | Layer | Live Pricing | Verified Weakness | Source URL |
| :--- | :--- | :--- | :--- | :--- |
| **Aikido Security** | Layer 1 (Direct Paid) | Free (2–10 repos); Basic $350/mo ($3,780/yr, ≤100 repos); Pro $700/mo; Advanced $1,050/mo | Broad AppSec suite (SAST/DAST/SCA); not purpose-built for ENISA Article 14 24h/72h SRP reporting dossiers or 10-year Annex VII WORM archives | [aikido.dev](https://www.aikido.dev/pricing) |
| **FOSSA** | Layer 1 (Direct Paid) | Custom quote (~$1,500+/mo Business L + $5k–$25k implementation) | Opaque enterprise sales cycle; prohibitive cost and setup overhead for SMB software/hardware teams | [fossa.com](https://fossa.com) |
| **Endor Labs** | Layer 1 (Direct Paid) | Custom quote per code contributor/year | Enterprise-only pricing; focused on reachability/SCA rather than turnkey ENISA Article 14 24h/72h regulatory exports | [endorlabs.com](https://www.endorlabs.com) |
| **Cybeats (SBOM Studio)** | Layer 1 (Direct Paid) | Custom enterprise quote | No self-serve tier; built for large medical/OT enterprises rather than fast-moving dev teams | [cybeats.com](https://www.cybeats.com) |
| **CRA Compliance Portals (e.g., crafordevices / cra-portal)** | Layer 1 (Direct Paid) | ~€1,000–€5,000 fixed setup packages | Static documentation portals disconnected from live GitHub CI/CD release drift and automated VEX triage | [crafordevices.com](https://crafordevices.com) |
| **GitHub Actions (`anchore/sbom-action`, `trivy-action`, OpenVEX)** | Layer 2 (Ecosystem) | $0 OSS Actions (GitHub runner minutes only) | Point-in-time build scans only; zero continuous post-release KEV monitoring, zero release-drift tracking, zero ENISA 24h/72h dossier export | [github.com/anchore/sbom-action](https://github.com/anchore/sbom-action) |
| **Syft + Trivy + OWASP Dependency-Track + Spreadsheets** | Layer 3 (Free Workaround) | $0 OSS (self-hosted infra + DevSecOps labor) | Requires hosting/maintaining Dependency-Track, wiring VEX rules, managing 10-year Annex VII retention, and manually assembling ENISA reports under a 24h clock | [dependencytrack.org](https://dependencytrack.org) |

### Exact 10x Wedge Statement
**Newly Unlocked Capability + 1/5th Price + 10x Speed:** A 3-minute GitHub Action + `$49–$149/mo` SaaS that replaces `$18k+/yr` enterprise SCA suites and DIY Dependency-Track setups by auto-archiving signed CycloneDX SBOMs (10-year Annex VII), applying VEX noise filtering, and exporting one-click **ENISA Article 14 24h/72h reporting dossiers** when a shipped release matches a new KEV.

### Switching Trigger & Switching Cost
- **Switching Trigger:** EU CRA **Article 14** 24-hour early warning & 72-hour notification mandate went live **September 11, 2026** (with penalties up to €15M or 2.5% global turnover). Teams currently using point-in-time `trivy-action` / `sbom-action` cannot answer *"which shipped release contains this newly exploited CVE?"* within 24 hours.
- **Switching Cost:** Near-zero (`<3 min`): drop a single GitHub Action step into existing release workflows; ingests existing CycloneDX/SPDX/OpenVEX artifacts without replacing the team's existing CI scanners.

### Wedge Score: `8.0 / 10` (Confidence: High)
- **Why strongest:** Clear regulatory cliff (live Sept 2026), verified $18k+/yr enterprise pricing gap (FOSSA/Endor/Cybeats) and $350–$1,050/mo generalist gap (Aikido), and a concrete workflow that turns raw Syft/Trivy outputs into legally required ENISA Article 14 dossiers.
