# Product Radar v3 — Cycle 06 Final Report

**Date:** 2026-12-26  
**Formula:** `Total_100 = 1.5*Dem + 1.5*Att + 1.5*Dist + 1.2*Wedge + 1.0*Sev + 1.0*Freq + 0.8*Conv + 0.5*Tech + 0.5*Price + 0.5*Time`  
**Funnel:** 12 mined candidates -> 8 killed in Phase 2 early gate/changelog checks (`C6-CAND-02`, `03`, `04`, `07`, `09`, `10`, `11`, `12`) -> 4 shortlisted -> 3 killed at P0 by independent Fatal Flaw Critic (`C6-CAND-05`, `C6-CAND-06`, `C6-CAND-08`) -> **1 survivor (`>= 70/100`)**.

---

## Executive Scorecard

| Rank | ID | Concept | Verdict | Score / 100 | Confidence | Est. Year-1 SOM | Day-1 MoR Stack |
|---:|---|---|---|---:|---|---|---|
| **1** | **C6-CAND-01** | **Vimeo Studio Refugee Flat-Rate B2B Video Hosting** | `INVESTIGATE FURTHER (Pre-Code Validation Required)` | **73.6** | `High` | `$220,500–$441,000 ARR` | Paddle / Polar.sh (`$29–$79/mo`) |
| — | **C6-CAND-08** | Jira Forge Timesheet & Clean Export | `REJECT (P0)` | `63.8` | `High` | `$0 (Killed P0)` | N/A |
| — | **C6-CAND-06** | Flat-Rate BYO-Stripe Agency Time-Tracking & Invoicing | `REJECT (P0)` | `61.1` | `Medium-High` | `$0 (Killed P0)` | N/A |
| — | **C6-CAND-05** | Lightweight Gutenberg Quiz/Survey Plugin | `REJECT (P0)` | `46.5` | `High` | `$0 (Killed P0)` | N/A |

---

## Survivor 1: `C6-CAND-01` — Vimeo Studio Refugee Flat-Rate B2B Video Hosting (**73.6 / 100**)

- **10x Wedge:** Predictable `$29–$79/mo` B2B video hosting (with capped 2–5 TB/mo bandwidth pools to protect `>= 78%` gross margins) + `<3-min` Vimeo API bulk importer targeting agencies, course creators, and SMBs forced off legacy Vimeo tiers onto Bending Spoons' **`$400/mo` (`$4,800/yr` upfront) Studio plan** ([vimeo.com/upgrade](https://vimeo.com/upgrade)).
- **Score Breakdown:** `Dem=9`, `Att=8`, `Dist=8`, `Wedge=4`, `Sev=8`, `Freq=8`, `Conv=6`, `Tech=6`, `Price=7`, `Time=8` -> **`73.6 / 100` (`High` confidence)**.
- **Distribution & `<3 Min` Aha:**
  - **Pull:** `20` high-intent Google Autocomplete queries (`"vimeo alternatives"`, `"vimeo pricing increase"`), `66,478` HN hits (`1.02x` YoY), plus `r/videography`, `r/SaaS`, and Show HN.
  - **Free-Tool Wedge:** **Vimeo Renewal & Embed Scanner Calculator** (`/tools/vimeo-escape-calculator`).
  - **Onboarding:** Email/Google signup -> paste Vimeo Personal Access Token -> preview imported folders, privacy rules, and drop-in player embed in `<3 min`.
- **Critic Risks & 7-Day Pre-Code Test:**
  - **Key P1 Risks:** **Gumlet** ([gumlet.com/pricing](https://www.gumlet.com/pricing)) already ships an automated Vimeo migration tool preserving video IDs at `$0` / `$9/mo`; **Bunny Stream** ([bunny.net/pricing/](https://bunny.net/pricing/)) prices storage/egress at `$0.01/GB`; uncapped flat-rate egress destroys margins; `<iframe src>` URLs still require CMS find-and-replace.
  - **7-Day Test:** Launch the Vimeo Embed Scanner + `$49/mo` (2 TB/mo) founding-member pilot; require `>= 10` qualified Vimeo refugees to commit `$49` after explaining why Gumlet/Bunny failed their workflow.

---

## P0 Critic Kills (Excluded from Master Catalog)

1. **`C6-CAND-08` (`REJECT (P0)`, `63.8/100`):** Multiple Forge-native Marketplace apps (**Advanced Timesheets & Worklogs**, **Worklogs & Timesheets**, **TimeEase**) already ship free-to-10-user Jira timesheets with XLSX/CSV exports; Atlassian rolled back/softened the Aug 2026 report deprecation catalyst; Marketplace still enforces whole-site seat billing ([marketplace.atlassian.com/apps/6572/tempo-timesheets](https://marketplace.atlassian.com/apps/6572/tempo-timesheets), [marketplace.atlassian.com/apps/1219004/com.soldevelo.apps.worklogs](https://marketplace.atlassian.com/apps/1219004/com.soldevelo.apps.worklogs)).
2. **`C6-CAND-06` (`REJECT (P0)`, `61.1/100`):** **Invoice Ninja Pro** (`$14/mo`; [invoiceninja.com/pricing/](https://invoiceninja.com/pricing/)) already includes unlimited clients, time tracking, and BYO-Stripe at half the proposed `$29/mo` price, **Clockify** is `$0–$5.49/seat/mo` ([clockify.me/pricing](https://clockify.me/pricing)), and FreshBooks HN velocity is declining (`0.41x` YoY, `AUTO_REJECT`) in saturated SERPs.
3. **`C6-CAND-05` (`REJECT (P0)`, `46.5/100`):** `0` Google Autocomplete demand (`AUTO_REJECT`); **Forminator** ([wordpress.org/plugins/forminator/](https://wordpress.org/plugins/forminator/)) natively includes Gutenberg quizzes/polls + Stripe/PayPal for `$0`, while **Fluent Forms Pro** ([fluentforms.com/pricing/](https://fluentforms.com/pricing/)) already covers lightweight standalone Gutenberg forms/quizzes at `$79/yr`.

---

## Verified Reference URLs (HTTP 200 Checked)
- [vimeo.com/upgrade](https://vimeo.com/upgrade) | [gumlet.com/pricing](https://www.gumlet.com/pricing) | [bunny.net/pricing/](https://bunny.net/pricing/) | [cloudflare.com/products/cloudflare-stream/](https://www.cloudflare.com/products/cloudflare-stream/) | [mux.com/pricing](https://www.mux.com/pricing) | [wistia.com/pricing](https://wistia.com/pricing) | [spotlightr.com](https://spotlightr.com/)
- [kadencewp.com/kadence-blocks/pro/](https://www.kadencewp.com/kadence-blocks/pro/) | [quizandsurveymaster.com/pricing/](https://quizandsurveymaster.com/pricing/) | [fluentforms.com/pricing/](https://fluentforms.com/pricing/) | [wordpress.org/plugins/forminator/](https://wordpress.org/plugins/forminator/)
- [getharvest.com/pricing](https://www.getharvest.com/pricing) | [invoiceninja.com/pricing/](https://invoiceninja.com/pricing/) | [clockify.me/pricing](https://clockify.me/pricing) | [waveapps.com/pricing](https://www.waveapps.com/pricing) | [kimai.org](https://www.kimai.org/)
- [marketplace.atlassian.com/apps/6572/tempo-timesheets](https://marketplace.atlassian.com/apps/6572/tempo-timesheets) | [marketplace.atlassian.com/apps/1219004/com.soldevelo.apps.worklogs](https://marketplace.atlassian.com/apps/1219004/com.soldevelo.apps.worklogs)
- [paddle.com/pricing](https://paddle.com/pricing) | [polar.sh](https://polar.sh/)
