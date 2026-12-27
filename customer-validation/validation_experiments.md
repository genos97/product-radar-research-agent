# Pre-Code Validation Experiments (`startup-research/customer-validation/validation_experiments.md`)

**Rule:** Zero application code is written until an opportunity passes its cheapest disproof experiment below.

---

## Experiment 1: OPP-6 (`FlakeGuard` — CI/CD Flaky Test Quarantine & Log Triage)
- **Hypothesis Being Tested:** Engineering teams (15–150 devs on GitHub Actions or GitLab CI) feel enough daily CI pain that they will switch from native `retries` / Trunk free tier / Datadog CI Visibility and pay **$149/mo** for automated raw-log triage + anti-rot quarantine.
- **Cheapest Experiment (10 Days, $0 Ad Spend):**
  1. **Customer Discovery Interviews (15 Eng Leads / DevOps):** Reach out to 40 teams actively posting about flaky CI in `r/devops`, HN, and GitHub issues. Ask strictly about *past behavior*: how many hours/week lost, whether they already tried Trunk/BuildPulse/Datadog, and why they didn't keep/buy them.
  2. **Concierge Pilot (No Full SaaS):** Offer 5 teams a manual + lightweight script triage of their last 30 failed CI runs (separating infra OOM/timeouts vs. real regressions + listing top 10 recurring flakes with PR blame). Ask for a **$149/mo paid pilot commitment** (or signed LOI/Stripe test checkout) before automating it into a GitHub App.
- **Pass / Fail Criteria:**
  - **PASS:** >= 10/15 interviewed teams report weekly CI triage pain; >= 4/5 pilot teams confirm the triage output saved measurable review time; **>= 2 teams commit to $149/mo** upon automation.
  - **FAIL (Kill/Pivot):** Teams say native `pytest-rerunfailures` / Playwright `retries: 2` or Copilot is "good enough," or 0/5 commit to paying $149/mo.

---

## Experiment 2: OPP-1 (`VaultFill` — Evidence-Locked Security Questionnaire Autofiller)
- **Hypothesis Being Tested:** Post-SOC 2 startups (5–99 FTEs) still face enough un-deflected custom Excel/portal questionnaires that Vanta Plus ($21.5k–$25k/yr) / Drata / SafeBase fail to cover—making them willing to pay **$249–$499/mo standalone**.
- **Cheapest Experiment (10 Days, $0 Ad Spend):**
  1. **Customer Discovery Interviews (15 Seed/Series A Founders / SEs):** Message 40 B2B SaaS founders/CTOs who recently posted about SOC 2 or enterprise deals on HN / `r/SaaS`. Ask: *How many custom Excels did you fill in the last 90 days? Did Vanta/Drata/Trust Center deflect them? What did you pay?*
  2. **Concierge Service Trial:** Take 2 real 150+ question Excel security sheets + their SOC 2 PDF from 3 startups; run a human-verified, citation-locked autofill script preserving exact `.xlsx` formatting/dropdowns and deliver in <24h. Ask for a **$249/mo** pilot or **$199/questionnaire** payment for the next 3 questionnaires.
- **Pass / Fail Criteria:**
  - **PASS:** >= 8/15 founders still fill >10 custom Excels/portals per year despite having Vanta/Drata; **>= 2 of 3 concierge trials convert to a paid $249/mo or $199/sheet commitment**.
  - **FAIL (Kill/Pivot):** Majority say Vanta/Drata Trust Centers already deflect 80%+ of questionnaires or they face <5 custom sheets/yr (well under Vanta Plus's 25/yr cap).
