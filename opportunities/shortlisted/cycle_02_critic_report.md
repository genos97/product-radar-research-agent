# Cycle 2 Fatal Flaw Critic Report (`startup-research/opportunities/shortlisted/cycle_02_critic_report.md`)

Zero-sycophancy adversarial teardown of `C2-CAND-03`, `C2-CAND-07`, `C2-CAND-08`, `C2-CAND-09`.

| Candidate | Verdict | Highest Severity | Primary Fatal Flaw / Gate Reason |
|---|---|---|---|
| **C2-CAND-09** (Shopify 2027 Auditor) | **REJECT (P0)** | **P0** | Impossible Admin API premise (`scriptTags` returns only own app's tags; offline token state inaccessible) + Mar 1 / Apr 1 2027 9–14 week churn cliff. |
| **C2-CAND-08** (Zero-Seat Proposals) | **REJECT (P0)** | **P0** | Red ocean: Dubsado ($28–$44/mo), HoneyBook ($29–$109/mo), DocuSeal ($0 OSS / $20/mo), Better Proposals ($13–$21/mo) already own it. |
| **C2-CAND-03** (WooCommerce GA4) | **REJECT (P0)** | **P0** | SweetCode Pixel Manager (Free + Pro ACR) already owns gateway-redirect purchase recovery + deduplication; `K ≈ 0` distribution. |
| **C2-CAND-07** (Email QA & Auto-Fixer) | **INVESTIGATE FURTHER** | **P1** | Survives P0 only if buyers pay $29–$49/mo for static MSO/Dark-Mode auto-patching *without* Windows Outlook VM farm, beating Parcel ($0–$29/mo) & EoA ($99/mo). |

## Detailed Critic Findings

### 1. C2-CAND-07: HTML Email Cross-Client Preview & Broken-Layout Fixer — `INVESTIGATE FURTHER`
- **P1 (Ops/Tech Trap):** Classic Windows Outlook uses the Microsoft Word HTML/CSS engine (`mso-`, VML, ghost tables). Chromium/WebKit cannot render it accurately. A real Windows Outlook VM farm bleeds `$0.005–$0.02/render` + Windows ops for a 1–2 dev team; a static MSO/Dark-Mode linter + auto-patcher + simulated preview is cheap, *but* unproven whether buyers pay `$29–$49/mo` without real screenshots.
- **P1 (Incumbent Squeeze):** `Parcel.io` (Customer.io) offers a Free Community plan (50 emails, MSO-aware editor, *Can I Email* hover, dark-mode preview) and `$29/user/mo` Pro; `Email on Acid` offers 1,000 real inbox renders + unlimited seats at `$99/mo`.
- **P1 (Narrower SAM):** Most SMBs use drag-and-drop ESP builders; real custom-HTML pain is concentrated in email devs, lifecycle teams, and CRM agencies.
- **P2 (Templating Safety):** Auto-patching raw HTML must never mangle Liquid, Handlebars, or AMPscript merge tags.
- **7-Day Falsification Test:** Ship static MSO + Dark-Mode Auto-Fixer prototype (preserves Liquid/Handlebars, visual diff + patched HTML, no VM farm). Post 15s silent before/after GIF in Email Geeks / `r/emailmarketing` / X + outreach to 30 email agencies with `$29/mo` Founding Plan. **Kill threshold:** `<5` paid signups OR `>40%` saying *"I need real Outlook screenshots / Parcel already does this."*

### 2. C2-CAND-09: Shopify 2027 Auditor — `REJECT (P0)`
- `shopify.dev` `scriptTags` GraphQL returns only script tags created by the requesting app; Admin API exposes no field for other apps' offline token expiry. Shopify surfaces Admin banners Jan 15, 2027, hard-kills ScriptTags Mar 1, 2027, and blocks legacy offline tokens Apr 1, 2027—creating an instant Q2 2027 churn cliff.

### 3. C2-CAND-08: Zero-Seat Proposals — `REJECT (P0)`
- Dubsado ($28–$44/mo), HoneyBook ($29–$109/mo), Better Proposals ($13–$21/mo), DocuSeal ($0 OSS / $20/mo), and PandaDoc Free (5 docs/mo unlimited seats) already eliminate the alleged per-seat pain.

### 4. C2-CAND-03: WooCommerce GA4 Tracker — `REJECT (P0)`
- SweetCode's Pixel Manager for WooCommerce (Free + Pro ACR) already owns gateway-redirect recovery + deduplication, alongside GTM4WP (700k+ installs) and PixelYourSite (400k+ installs).
