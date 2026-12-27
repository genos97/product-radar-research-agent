# Cycle 13 — Commercial & MoR Evaluation Dossier

Evaluated candidates: `C13-CAND-03` (WPML WooCommerce Alternative), `C13-CAND-05` (Polylang FSE Block-Theme Alternative), `C13-CAND-06` (WordPress Appointment & Booking Plugin), `C13-CAND-09` (Structure by Tempo / Gantt Charts Forge Alternative), and `C13-CAND-10` (Tempo Timesheets Forge Alternative).
Assessment date: 2026-12-26. Note: Lemon Squeezy has wound down and is excluded from Day-1 MoR options.

---

## Executive Summary Comparison

| Candidate | WTP Classification | Bottom-Up SAM (Annual) | Realistic Y1 SOM | Day-1 MoR Rail | Gross Margin at Target Tier | Overall Commercial Viability |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **C13-CAND-03:** WPML WooCommerce Alternative | **Strong** (verified €99–€199/yr + AI translation spend) | **$17.7M – $24.8M** `[Bottom-Up Estimate]` | **$88.7K – $177.3K ARR** (806–1,612 paid stores @ $110/yr blended ARPU) `[Bottom-Up Estimate]` | **Paddle** (`5% + $0.50`) or **Dodo Payments** (`4% + $0.40` + `1.5%` intl + `0.5%` sub) + license webhook `[Verified Fact]` | **~93% – 94%** (zero/BYOK AI translation; CDN update zip only) `[Bottom-Up Estimate]` | **Solid Annual WP Play, Moderate Renewal Cliff** (checkout safety + zero `icl_strings` bloat is a real wedge, but WP annual pricing caps ARPU) |
| **C13-CAND-05:** Polylang FSE Block-Theme Alternative | **Moderate** (900K+ free Polylang base; FSE is 12%–18% of WP) | **$7.5M – $10.0M** `[Bottom-Up Estimate]` | **$37.4K – $74.8K ARR** (378–756 paid sites @ $99/yr ARPU) `[Bottom-Up Estimate]` | **Paddle** (`5% + $0.50`) or **Polar.sh** (`5% + $0.50` Starter / `$20/mo + 3.8% + $0.40` Pro) `[Verified Fact]` | **~92% – 94%** (static license + update server) `[Bottom-Up Estimate]` | **Niche & Vulnerable** (small FSE-only SAM, high free-tier anchor, high 6–12 mo fix-once churn cliff) |
| **C13-CAND-06:** WordPress Appointment & Booking Plugin | **Strong** (verified $49–$399/yr spend on Amelia/Bookly/SSA) | **$11.9M – $19.0M** `[Bottom-Up Estimate]` | **$59.5K – $119.0K ARR** (500–1,000 paid sites @ $119/yr ARPU) `[Bottom-Up Estimate]` | **Paddle** (`5% + $0.50`) or **Dodo Payments** (`4% + $0.40`) `[Verified Fact]` | **~92% – 94%** (BYO Twilio/Stripe/PayPal keys; no bundled SMS COGS) `[Bottom-Up Estimate]` | **Strong Retention, LTD Price Pressure** (daily booking loop prevents churn, but Amelia/Bookly LTDs compress annual pricing) |
| **C13-CAND-09:** Structure by Tempo / Gantt Charts Forge Alternative | **Strong** (B2B PMO spend + avoided $7–$10/seat Jira Premium hike) | **$30.0M – $72.0M** `[Bottom-Up Estimate]` | **$180K – $360K ARR** (125–250 paid orgs @ $1,440/yr blended ARPU) `[Bottom-Up Estimate]` | **Atlassian Marketplace Native Billing (Forge)** (`0%` rev share on first `$1M` lifetime; `17%` post-`$1M` from Oct 2026) `[Verified Fact]` | **~95% – 98%** pre-`$1M` (`~80%–82%` post-`$1M`) `[Bottom-Up Estimate]` | **Top-Tier Commercial Fit** (B2B seat-based recurring ARPU, zero-fee Forge MoR to $1M, zero churn cliff) |
| **C13-CAND-10:** Tempo Timesheets Forge Alternative | **Strong** (`25,200+` installs; `~$5.99/user/mo` after 15% hike) | **$28.4M – $47.3M** `[Bottom-Up Estimate]` | **$144K – $288K ARR** (80–160 paid orgs @ $1,800/yr blended ARPU) `[Bottom-Up Estimate]` | **Atlassian Marketplace Native Billing (Forge)** (`0%` rev share on first `$1M` lifetime; `17%` post-`$1M` from Oct 2026) `[Verified Fact]` | **~95% – 98%** pre-`$1M` (`~80%–82%` post-`$1M`) `[Bottom-Up Estimate]` | **Top-Tier Commercial Fit** (mission-critical billing/payroll loop, 15% incumbent hike umbrella, native `asUser` JQL wedge) |

---

## Candidate 1: `C13-CAND-03` — WPML WooCommerce Checkout Breakage & Database Bloat

### 1. Buyer vs. User & WTP Signal Ladder
* **User (Experiences Pain):** WordPress/WooCommerce Developer, Agency Maintainer, or Store Ops Manager debugging `icl_strings` / `icl_string_translations` database bloat, slow TTFB on checkout, and broken multilingual cart/checkout flows.
* **Buyer (Swipes Card):** WooCommerce Store Owner or Digital Agency Director managing client e-commerce stores.
* **Budget Line Replaced:**
  * **WPML Multilingual CMS:** `€99/yr` (`~$108/yr`, covers 3 production sites; minimum tier required for WooCommerce Multilingual) `[Verified Fact]`.
  * **WPML Multilingual Agency:** `€199/yr` (`~$217/yr`, unlimited production sites) `[Verified Fact]`.
  * **WPML Automatic AI Translation:** `€0.40 – €3.00 per 1,000 words` pay-as-you-go after initial 15,000 free words `[Verified Fact]`.
* **WTP Classification:** **`Strong`**
  * *Evidence:* Over `1M–1.5M` websites run WPML (`~630K+` live domains via BuiltWith) `[Verified Fact]`, and WooCommerce stores cannot use WPML's `€39/yr` Blog tier—they are forced onto `€99–€199/yr` `[Verified Fact]`. Checkout breakage directly costs store revenue, creating urgent replacement willingness.

### 2. WTP Proof & Pricing Hypothesis
Keep transparent annual MoR billing (explicit renewal reminders, one-click cancel) to directly weaponize WPML's surprise auto-renewal backlash:

| Tier | Price | Target Segment | Included Capabilities |
| :--- | :--- | :--- | :--- |
| **Free (Lite)** | `$0/yr` | Single-site non-WooCommerce blogs | Core post/page/taxonomy translation with custom post-meta tables (no `icl_strings` bloat). |
| **Store Pro** | **`$89/yr`** (1 WooCommerce site) | Independent WooCommerce merchants | Full WooCommerce product/variation/checkout/email translation, multi-currency switcher, HPOS-native tables, BYOK DeepL/OpenAI. |
| **Agency** | **`$179/yr`** (up to 10 sites) / **`$299/yr`** (unlimited) | WordPress/WooCommerce agencies | Everything in Store Pro + WPML-to-Clean importer (`icl_strings` cleanup), staging/dev site exemptions, priority support. |

* **Blended Paid ARPU Hypothesis:** `$110/yr` (`~$9.17/mo` eq.) assuming 75% Store Pro (`$89/yr`) and 25% Agency (`$179/yr`) `[Unvalidated Hypothesis]`.

### 3. Bottom-Up TAM / SAM / SOM Table

| Metric | Formula & Assumptions | Value | Tag |
| :--- | :--- | :--- | :--- |
| **Universe (Live WooCommerce Stores)** | Store Leads tracks `4.1M–4.5M` live, actively operating WooCommerce stores globally (mid-point `4.3M`; `6.3M–6.7M` total BuiltWith footprint). | `4,300,000` live stores | `[Verified Fact]` |
| **TAM (Multilingual WooCommerce Stores)** | `~15%` of live WooCommerce stores sell cross-border / multi-language (`4,300,000 × 15% = 645,000` stores) × `$110/yr` blended ARPU. | **$70.95M / yr** (`645,000` stores) | `[Bottom-Up Estimate]` |
| **SAM (Reachable Dissatisfied / New Stores)** | `25%–35%` of multilingual WooCommerce stores experiencing WPML bloat/checkout friction or launching HPOS-native builds (`161,250–225,750` stores) × `$110/yr` ARPU. | **$17.7M – $24.8M / yr** (`161,250–225,750` stores) | `[Bottom-Up Estimate]` |
| **Year-1 SOM (0.5%–1.0% of Conservative SAM)** | `161,250` reachable stores × `0.5%–1.0%` capture = `806–1,612` paid stores × `$110/yr` ARPU. | **$88.7K – $177.3K ARR** (`806–1,612` stores) | `[Bottom-Up Estimate]` |

### 4. Retention Loop vs. Churn Risk
* **Recurring Retention Trigger:** Every new WooCommerce product/SKU launch, seasonal promo/email update, and WooCommerce core/HPOS checkout update requiring continuous compatibility.
* **6-Month Fix-Once Churn Cliff?** **Moderate-High.** Static catalogs that rarely add SKUs may cancel annual renewal after initial translation unless updates are gated to WooCommerce checkout compatibility patches and automated new-product/review translation sync.

### 5. Day-1 MoR Stack & Gross Margin
* **Day-1 MoR Rail:** **Paddle** (`5% + $0.50`, zero monthly fee, PayPal included, no intl card surcharge) `[Verified Fact]` or **Dodo Payments** (`4% + $0.40` + `1.5%` intl + `0.5%` sub) `[Verified Fact]`, paired with a lightweight webhook license/update server. (Paddle is preferred for WordPress agencies expecting PayPal + EU VAT invoicing).
* **Variable COGS / Store / Year (at `$110/yr` Blended ARPU):**
  * Paddle MoR Fee (`5%` of `$110` + `$0.50`): `$6.00/yr` `[Verified Fact]`
  * License check & plugin zip CDN bandwidth (Cloudflare R2/Workers): `~$0.50/yr` `[Bottom-Up Estimate]`
  * AI Translation COGS: `$0.00` (BYOK DeepL/OpenAI API key) `[Bottom-Up Estimate]`
  * **Total Variable COGS:** `~$6.50 / store / yr` (`~$0.54/mo`) `[Bottom-Up Estimate]`
  * **Gross Margin:** **`94.1%`** (exceeds `>=80%` threshold) `[Bottom-Up Estimate]`.

### 6. Candidate 1 Scores (`0–10`)

| Dimension | Score | Rationale |
| :--- | :---: | :--- |
| **Demand** | **8 / 10** | `4.3M` live WooCommerce stores and `1M–1.5M` WPML installs; persistent, high-intent search for lightweight WPML alternatives. |
| **Severity** | **8 / 10** | Checkout breakage and `icl_strings` DB bloat directly hit store conversion rates and hosting costs. |
| **Frequency / Retention** | **6 / 10** | Active SKU stores renew for WooCommerce compatibility, but static catalogs face a 12-month renewal cliff. |
| **Pricing / MoR** | **7 / 10** | Strong `~94%` gross margin via Paddle, but WordPress annual plugin pricing (`$89–$179/yr`) yields lower ARPU than B2B SaaS. |
| **Tech Feasibility** | **7 / 10** | HPOS-native custom tables and clean WooCommerce hooks are straightforward for an experienced WP dev, though WPML migration edge cases add QA load. |
| **Timing** | **7 / 10** | WooCommerce High-Performance Order Storage (HPOS) adoption and Core Web Vitals pressure expose WPML's legacy table architecture. |

---

## Candidate 2: `C13-CAND-05` — WordPress Multilingual Manual Duplication Friction (Polylang)

### 1. Buyer vs. User & WTP Signal Ladder
* **User (Experiences Pain):** WordPress Site Builder, Content Editor, or Freelancer manually duplicating pages, menus, and templates one-by-one in Polylang.
* **Buyer (Swipes Card):** Freelancer, Small Agency, or SMB Site Owner.
* **Budget Line Replaced:**
  * **Polylang Pro:** `€99/yr` (1 site), `€198/yr` (3 sites), `€297/yr` (5 sites), `€495/yr` (25 sites) `[Verified Fact]`.
  * **Polylang Business Pack:** `€139/yr` (1 site) `[Verified Fact]`.
* **WTP Classification:** **`Moderate`**
  * *Evidence:* Polylang has `900,000+` active free installations `[Verified Fact]`, proving massive demand for multilingual WordPress, but the free-tier anchor is strong. Furthermore, FSE block themes represent only `12%–18%` of active WordPress sites in 2025–2026 (`~82%` remain classic/page-builder themes) `[Verified Fact]`, narrowing the immediate paid buyer pool.

### 2. WTP Proof & Pricing Hypothesis

| Tier | Price | Target Segment | Included Capabilities |
| :--- | :--- | :--- | :--- |
| **Free** | `$0/yr` | Basic FSE blogs | 2 languages, manual post/page linking, native block editor UI. |
| **Pro (1 Site)** | **`$79/yr`** | SMBs & creators on FSE themes | 1-click template/pattern/navigation sync, unlimited languages, slug translation. |
| **Agency (10 Sites)** | **`$199/yr`** | Modern FSE WordPress agencies | Multi-site license, Polylang migration importer, synced block pattern overrides. |

* **Blended Paid ARPU Hypothesis:** `$99/yr` assuming 83% Pro (`$79/yr`) and 17% Agency (`$199/yr`) `[Unvalidated Hypothesis]`.

### 3. Bottom-Up TAM / SAM / SOM Table

| Metric | Formula & Assumptions | Value | Tag |
| :--- | :--- | :--- | :--- |
| **Universe (Multilingual WP Sites on FSE)** | `900,000+` Polylang installs + `~500,000` other multilingual WP sites (`1.4M` total) × `18%` FSE block theme adoption (`2026`). | `252,000` FSE multilingual sites | `[Bottom-Up Estimate]` |
| **TAM (All FSE Multilingual Sites)** | `252,000` FSE multilingual sites × `$99/yr` blended ARPU. | **$24.9M / yr** (`252,000` sites) | `[Bottom-Up Estimate]` |
| **SAM (Reachable Paid Switchers)** | `30%–40%` of FSE multilingual sites willing to pay for automated template/page sync (`75,600–100,800` sites) × `$99/yr` ARPU. | **$7.5M – $10.0M / yr** (`75,600–100,800` sites) | `[Bottom-Up Estimate]` |
| **Year-1 SOM (0.5%–1.0% of Conservative SAM)** | `75,600` reachable sites × `0.5%–1.0%` capture = `378–756` paid sites × `$99/yr` ARPU. | **$37.4K – $74.8K ARR** (`378–756` sites) | `[Bottom-Up Estimate]` |

### 4. Retention Loop vs. Churn Risk
* **Recurring Retention Trigger:** Publishing new translated pages or updating FSE header/footer block templates.
* **6-Month Fix-Once Churn Cliff?** **High.** Brochure and content sites typically set up their FSE templates and pages once; once duplicated and translated, many SMBs let annual licenses expire because the site continues rendering without active plugin updates.

### 5. Day-1 MoR Stack & Gross Margin
* **Day-1 MoR Rail:** **Paddle** (`5% + $0.50`) or **Polar.sh** (`5% + $0.50` Starter / `$20/mo + 3.8% + $0.40` Pro) `[Verified Fact]`.
* **Variable COGS / Site / Year (at `$99/yr` ARPU):**
  * Paddle MoR Fee (`5%` of `$99` + `$0.50`): `$5.45/yr` `[Verified Fact]`
  * Update CDN & license validation: `~$0.50/yr` `[Bottom-Up Estimate]`
  * **Total Variable COGS:** `~$5.95 / site / yr` `[Bottom-Up Estimate]`
  * **Gross Margin:** **`94.0%`** `[Bottom-Up Estimate]`.

### 6. Candidate 2 Scores (`0–10`)

| Dimension | Score | Rationale |
| :--- | :---: | :--- |
| **Demand** | **6 / 10** | Large Polylang base (`900K+`), but restricting the wedge to FSE block themes cuts addressable sites to `12%–18%`. |
| **Severity** | **6 / 10** | Manual duplication is tedious, but it is a setup-time annoyance rather than revenue-breaking checkout failure. |
| **Frequency / Retention** | **4 / 10** | High 6–12 month fix-once churn cliff for brochure sites once templates are synced. |
| **Pricing / MoR** | **7 / 10** | Clean `~94%` gross margin on Paddle/Polar, but low `$99/yr` ARPU and small Y1 SOM (`$37K–$75K`). |
| **Tech Feasibility** | **7 / 10** | WordPress `theme.json` and block parser APIs are well-documented, though Polylang/Gutenberg sync edge cases require care. |
| **Timing** | **6 / 10** | FSE adoption is growing (`~12%` in 2025 to `~18%` in 2026), but Polylang or core WP Multilingual (Phase 4) could close the gap. |

---

## Candidate 3: `C13-CAND-06` — WordPress Appointment & Booking Plugin Reliability & Support Decay

### 1. Buyer vs. User & WTP Signal Ladder
* **User (Experiences Pain):** Clinic Receptionist, Salon Owner, Coach, or WordPress Freelancer dealing with broken international phone inputs, plugin database clutter, and unresponsive 2-month support queues.
* **Buyer (Swipes Card):** Local Service Business Owner or WordPress Agency building client booking sites.
* **Budget Line Replaced:**
  * **Amelia:** `~$49/yr` (Starter) to `~$99/yr` (Standard) to `$149–$399/yr` (Pro/Elite); also sells `$229–$699` lifetime deals `[Verified Fact]`.
  * **Bookly:** `~$39–$99/yr` (Pro) to `$69–$159/yr` (Business/Ultimate), or `$99–$299` lifetime; historically notorious for paid add-ons `[Verified Fact]`.
  * **Simply Schedule Appointments (SSA):** `$99/yr` (Plus), `$199/yr` (Professional with Stripe/PayPal), `$399/yr` (Business); no lifetime tier `[Verified Fact]`.
* **WTP Classification:** **`Strong`**
  * *Evidence:* Over `200,000+` active WordPress sites run just the top 3 competitors (`Amelia ~90K`, `Bookly ~60K`, `SSA ~50K`) `[Verified Fact]`, and businesses routinely pay `$99–$199/yr` for Stripe/PayPal booking checkout and calendar sync.

### 2. WTP Proof & Pricing Hypothesis
All-in-one pricing (no paid add-on traps for Stripe/PayPal/phone validation) positioned under SSA Pro (`$199/yr`):

| Tier | Price | Target Segment | Included Capabilities |
| :--- | :--- | :--- | :--- |
| **Free** | `$0/yr` | Solo freelancers testing | Unlimited services, 1 staff, intl phone validation (`libphonenumber`), clean uninstall. |
| **Pro (All-In-One)** | **`$99/yr`** (1 site) | Clinics, salons, consultants | Stripe + PayPal checkout, Google/Outlook 2-way sync, Zoom/Meet, unlimited staff, automated reminders. |
| **Agency (10 Sites)** | **`$249/yr`** | WordPress client agencies | Multi-site license, white-label emails, webhooks/REST API, priority support SLA. |

* **Blended Paid ARPU Hypothesis:** `$119/yr` assuming 87% Pro (`$99/yr`) and 13% Agency (`$249/yr`) `[Unvalidated Hypothesis]`.

### 3. Bottom-Up TAM / SAM / SOM Table

| Metric | Formula & Assumptions | Value | Tag |
| :--- | :--- | :--- | :--- |
| **Universe (WP Booking Sites)** | Top 3 plugins alone (`Amelia 90K + Bookly 60K + SSA 50K = 200K`) `[Verified Fact]`; total active WP appointment/booking category `~400,000` sites `[Bottom-Up Estimate]`. | `400,000` active sites | `[Bottom-Up Estimate]` |
| **TAM (All WP Booking Sites)** | `400,000` active booking sites × `$119/yr` blended ARPU. | **$47.6M / yr** (`400,000` sites) | `[Bottom-Up Estimate]` |
| **SAM (Reachable Switchers & New Builds)** | `25%–40%` of WP booking sites frustrated by add-on bloat, phone/timezone bugs, or support decay (`100,000–160,000` sites) × `$119/yr` ARPU. | **$11.9M – $19.0M / yr** (`100,000–160,000` sites) | `[Bottom-Up Estimate]` |
| **Year-1 SOM (0.5%–1.0% of Conservative SAM)** | `100,000` reachable sites × `0.5%–1.0%` capture = `500–1,000` paid sites × `$119/yr` ARPU. | **$59.5K – $119.0K ARR** (`500–1,000` sites) | `[Bottom-Up Estimate]` |

### 4. Retention Loop vs. Churn Risk
* **Recurring Retention Trigger:** Every client appointment booked, every Stripe/PayPal deposit collected, and every Google Calendar sync / reminder sent.
* **6-Month Fix-Once Churn Cliff?** **Low.** Booking engines require ongoing Stripe/PayPal API maintenance, Google OAuth token/calendar sync stability, and PHP/WP compatibility.
* **Primary Pricing Risk:** **Lifetime Deal (LTD) Expectations.** Both Amelia and Bookly offer `$99–$299` LTDs `[Verified Fact]`, creating price-anchor friction against pure annual subscriptions unless reliability and support SLA are clearly superior (like SSA, which avoids LTDs `[Verified Fact]`).

### 5. Day-1 MoR Stack & Gross Margin
* **Day-1 MoR Rail:** **Paddle** (`5% + $0.50`) or **Dodo Payments** (`4% + $0.40` + `1.5%` intl + `0.5%` sub) `[Verified Fact]`.
* **Variable COGS / Site / Year (at `$119/yr` ARPU):**
  * Paddle MoR Fee (`5%` of `$119` + `$0.50`): `$6.45/yr` `[Verified Fact]`
  * License/update server & Google Calendar OAuth proxy (if centralized): `~$1.50/yr` `[Bottom-Up Estimate]`
  * SMS/WhatsApp COGS: `$0.00` (BYO Twilio/WhatsApp API keys) `[Bottom-Up Estimate]`
  * **Total Variable COGS:** `~$7.95 / site / yr` `[Bottom-Up Estimate]`
  * **Gross Margin:** **`93.3%`** `[Bottom-Up Estimate]`.

### 6. Candidate 3 Scores (`0–10`)

| Dimension | Score | Rationale |
| :--- | :---: | :--- |
| **Demand** | **8 / 10** | `200K+` active installs across top 3 plugins alone; universal SMB need. |
| **Severity** | **7 / 10** | Broken phone fields and unresponsive support directly lose customer bookings, though workarounds (Calendly) exist. |
| **Frequency / Retention** | **8 / 10** | Daily operational booking & calendar sync loop prevents fix-once churn. |
| **Pricing / MoR** | **7 / 10** | `~93%` gross margin on Paddle, but Amelia/Bookly LTDs and SaaS alternatives (Cal.com/Calendly) cap annual ARPU. |
| **Tech Feasibility** | **7 / 10** | Standard WP custom tables + Stripe/PayPal/Google Calendar OAuth; main complexity is timezone/DST and recurring slot edge cases. |
| **Timing** | **7 / 10** | Incumbent support decay and add-on fatigue create steady switching demand. |

---

## Candidate 4: `C13-CAND-09` — Structure by Tempo / Gantt Charts Billing & Formula Friction

### 1. Buyer vs. User & WTP Signal Ladder
* **User (Experiences Pain):** Engineering Manager, Scrum Master, or PMO Lead struggling with Structure's cryptic proprietary formula syntax or hitting Jira Standard's lack of cross-project hierarchy/Gantt rollups.
* **Buyer (Swipes Card):** VP of Engineering, Head of PMO, or IT/Atlassian Admin.
* **Budget Line Replaced:**
  * **Structure by Tempo (Jira Cloud):** `~12,300–12,550+` active installs `[Verified Fact]`. Standard starts at `$10/mo` (1–10 users); **Advanced (required for Gantt)** starts at `$20.01/mo` (1–10 users) and scales per user `[Verified Fact]`.
  * **Avoided Jira Cloud Premium Upgrade:** Jira Standard is `~$8.48–$9.70/user/mo` vs. Jira Premium `~$15.56–$19.60/user/mo` `[Verified Fact]`. Avoiding the Premium upgrade solely for Advanced Roadmaps saves a 50-user team **`~$350–$500/mo` (`$4,200–$6,000/yr`)** `[Bottom-Up Estimate]`.
* **WTP Classification:** **`Strong`**
  * *Evidence:* Enterprise and mid-market Jira teams already pay per-seat Marketplace bills for Structure + Gantt or upgrade to Jira Premium (`+$7–$10/seat/mo`) just to get issue hierarchies and timeline rollups `[Verified Fact]`.

### 2. WTP Proof & Pricing Hypothesis
Per-user Marketplace pricing matching Atlassian's seat-tier model, priced ~50%–65% below upgrading to Jira Premium (`+$7–$10/seat/mo`):

| Tier | Price | Target Segment | Included Capabilities |
| :--- | :--- | :--- | :--- |
| **Free (Up to 10 Users)** | `$0/mo` | Small teams & evaluators | Unlimited hierarchy views, visual rollup builder (story points, dates, status), Gantt view. |
| **Standard (11+ Users)** | **`$2.40/user/mo`** (annual discount ~17%) | Jira Standard teams (`15–250` seats) | Full visual formula/rollup builder (no cryptic syntax), interactive Gantt with dependencies & auto-scheduling, Jira Standard cross-project hierarchies. |
| **Enterprise / High-Scale** | **`$1.80/user/mo`** (250+ seats) | Larger PMO orgs | Volume tiering, Forge data-residency compliance, export to CSV/PDF, priority support. |

* **Blended Paid ARPU Hypothesis:** `$120/mo` (`$1,440/yr`) based on a `~50-seat` average team at `$2.40/user/mo` `[Bottom-Up Estimate]`.

### 3. Bottom-Up TAM / SAM / SOM Table

| Metric | Formula & Assumptions | Value | Tag |
| :--- | :--- | :--- | :--- |
| **Universe (Atlassian Customers)** | `350,000+` total active Atlassian organizations globally (`57,334` Cloud customers >$10K ARR); `12,300–12,550+` active Structure installs. | `350,000` orgs | `[Verified Fact]` |
| **TAM (Hierarchy / Gantt Orgs)** | `~20%` of Atlassian orgs requiring multi-level hierarchy/Gantt (`70,000` orgs) × `$1,800/yr` blended ARPU. | **$126.0M / yr** (`70,000` orgs) | `[Bottom-Up Estimate]` |
| **SAM (Jira Standard + Structure Switchers)** | `~25,000–40,000` Jira Standard teams (`15–250` seats) using Structure/Gantt or avoiding Jira Premium × `$1,200–$1,800/yr` ARPU. | **$30.0M – $72.0M / yr** (`25,000–40,000` orgs) | `[Bottom-Up Estimate]` |
| **Year-1 SOM (0.5%–1.0% of Conservative SAM)** | `25,000` reachable orgs × `0.5%–1.0%` capture = `125–250` paid orgs × `$1,440/yr` blended ARPU. | **$180K – $360K ARR** (`125–250` orgs) | `[Bottom-Up Estimate]` |

### 4. Retention Loop vs. Churn Risk
* **Recurring Retention Trigger:** Daily standups, sprint planning, quarterly PI planning, and executive roadmap reviews run directly inside the hierarchy/Gantt view.
* **6-Month Fix-Once Churn Cliff?** **None.** Roadmaps and hierarchies are live operational views updated every sprint.

### 5. Day-1 MoR Stack & Gross Margin
* **Day-1 MoR Rail:** **Atlassian Marketplace Native Billing (Forge)** `[Verified Fact]`.
  * *Fee Structure:* **0% revenue share** on the first **$1,000,000 USD** in lifetime Forge app revenue (for fully native Forge apps without Connect modules) `[Verified Fact]`. Above `$1M` lifetime, Atlassian's Forge share is **16%** (Apr–Sep 2026) and **17%** (from Oct 1, 2026 onwards) `[Verified Fact]`.
* **Variable COGS / Org / Month (at `$120/mo` Blended ARPU):**
  * Atlassian Rev Share (`0%` under `$1M` lifetime): `$0.00` `[Verified Fact]`
  * Forge Compute & Storage (hosted by Atlassian Forge runtime; minimal overage for hierarchy queries): `~$2.00–$5.00/org/mo` `[Bottom-Up Estimate]`
  * **Total Variable COGS (Pre-$1M):** `~$2.00 – $5.00 / org / mo` `[Bottom-Up Estimate]`
  * **Gross Margin (Pre-$1M Lifetime):** **`95.8% – 98.3%`** `[Bottom-Up Estimate]`.
  * **Gross Margin (Post-$1M Lifetime, 17% share):** **`78.8% – 81.3%`** (stays at/above `~80%`) `[Bottom-Up Estimate]`.

### 6. Candidate 4 Scores (`0–10`)

| Dimension | Score | Rationale |
| :--- | :---: | :--- |
| **Demand** | **8 / 10** | `12,300+` Structure installs and `350K+` Atlassian orgs; clear pull from Jira Standard teams priced out of Jira Premium. |
| **Severity** | **8 / 10** | Avoiding a `$7–$10/seat/mo` Jira Premium upgrade saves thousands per year; Structure's formula syntax blocks non-technical PMs. |
| **Frequency / Retention** | **9 / 10** | Embedded in weekly sprint and quarterly roadmap workflows; near-zero churn cliff. |
| **Pricing / MoR** | **10 / 10** | Native Atlassian Marketplace Forge billing gives `0%` fee up to `$1M` lifetime + enterprise procurement/tax out of the box (`96%–98%` margin). |
| **Tech Feasibility** | **7 / 10** | Native Forge UI Kit / Custom UI + Jira REST APIs are well-documented; main challenge is rendering large issue trees (`1,000+` issues) fast within Forge limits. |
| **Timing** | **9 / 10** | Jira Cloud price hikes and Tempo's portfolio consolidation push cost-sensitive Jira Standard teams to seek lighter Forge-native alternatives. |

---

## Candidate 5: `C13-CAND-10` — Tempo Timesheets App-Access Lockout & JQL Worklog Breakage

### 1. Buyer vs. User & WTP Signal Ladder
* **User (Experiences Pain):** Software Engineer logging time, Project Manager running `worklogAuthor` JQL filters that break under Tempo's app-user storage, or Finance Ops exporting billable hours.
* **Buyer (Swipes Card):** Engineering Director, Agency Managing Partner, or Jira/IT Admin.
* **Budget Line Replaced:**
  * **Timesheets by Tempo (Jira Cloud):** `~25,200+` active installs `[Verified Fact]`. `$10/mo` (1–10 users), scaling to **`~$5.99/user/mo`** for 11–100 users following Tempo's recent **15% Cloud list price increase** `[Verified Fact]`.
  * For a 50-user team, Tempo Timesheets costs **`~$300/mo` (`$3,600/yr`)** `[Bottom-Up Estimate]`.
* **WTP Classification:** **`Strong`**
  * *Evidence:* `25,200+` active installations make Tempo Timesheets one of the highest-grossing apps on the Atlassian Marketplace `[Verified Fact]`. Agencies, IT consultancies, and R&D tax-credit teams cannot operate without accurate worklogs and billing rates.

### 2. WTP Proof & Pricing Hypothesis
Undercut Tempo's post-15%-hike `~$5.99/user/mo` rate by ~50% while delivering native `asUser` Jira worklogs so `worklogAuthor` JQL works out of the box:

| Tier | Price | Target Segment | Included Capabilities |
| :--- | :--- | :--- | :--- |
| **Free (Up to 10 Users)** | `$0/mo` | Small dev shops | Native `asUser` worklog logging, `worklogAuthor` JQL compatibility, weekly timesheet grid. |
| **Pro (11+ Users)** | **`$3.00/user/mo`** (annual discount ~17%) | Agencies, IT services, R&D teams (`15–200` seats) | Dated billing & cost rate tables, approval workflows, CSV/Xero/QuickBooks export, zero app-access lockouts. |
| **Enterprise (200+ Users)** | **`$2.25/user/mo`** | Mid-market / enterprise orgs | Volume discounting, audit logs, Forge data residency, multi-currency rate cards. |

* **Blended Paid ARPU Hypothesis:** `$150/mo` (`$1,800/yr`) based on a `~50-seat` average team at `$3.00/user/mo` `[Bottom-Up Estimate]`.

### 3. Bottom-Up TAM / SAM / SOM Table

| Metric | Formula & Assumptions | Value | Tag |
| :--- | :--- | :--- | :--- |
| **Universe (Tempo-Scale Market)** | `25,200+` active Tempo Timesheets installs; `350,000+` total Atlassian orgs (`57,334` Cloud >$10K ARR). | `350,000` orgs (`25,200+` on Tempo) | `[Verified Fact]` |
| **TAM (Jira Time-Tracking Orgs)** | `~15%` of Atlassian orgs doing formal time tracking/billing (`52,500` orgs) × `$2,400/yr` ARPU. | **$126.0M / yr** (`52,500` orgs) | `[Bottom-Up Estimate]` |
| **SAM (Reachable Tempo Switchers / Agencies)** | `30%–50%` of time-tracking orgs (`15,750–26,250` orgs) impacted by Tempo's `15%` price hike, app-access lockouts, or `worklogAuthor` JQL breakage × `$1,800/yr` ARPU. | **$28.4M – $47.3M / yr** (`15,750–26,250` orgs) | `[Bottom-Up Estimate]` |
| **Year-1 SOM (0.5%–1.0% of Conservative SAM)** | `15,750` reachable orgs × `0.5%–1.0%` capture = `79–158` (`80–160`) paid orgs × `$1,800/yr` ARPU. | **$144K – $288K ARR** (`80–160` orgs) | `[Bottom-Up Estimate]` |

### 4. Retention Loop vs. Churn Risk
* **Recurring Retention Trigger:** Weekly/bi-weekly timesheet submission, manager approval, and monthly client invoicing / R&D capitalization exports.
* **6-Month Fix-Once Churn Cliff?** **None.** Time-tracking and dated billing rates are core financial/operational infrastructure; historical worklog auditability creates high switching friction.

### 5. Day-1 MoR Stack & Gross Margin
* **Day-1 MoR Rail:** **Atlassian Marketplace Native Billing (Forge)** `[Verified Fact]`.
  * *Fee Structure:* **0% revenue share** on the first **$1,000,000 USD** lifetime Forge revenue; **17%** post-`$1M` from Oct 1, 2026 onwards `[Verified Fact]`.
* **Variable COGS / Org / Month (at `$150/mo` Blended ARPU):**
  * Atlassian Rev Share (`0%` under `$1M` lifetime): `$0.00` `[Verified Fact]`
  * Forge Compute & Storage (lightweight worklog reads + dated rate lookups): `~$2.00–$4.00/org/mo` `[Bottom-Up Estimate]`
  * **Total Variable COGS (Pre-$1M):** `~$2.00 – $4.00 / org / mo` `[Bottom-Up Estimate]`
  * **Gross Margin (Pre-$1M Lifetime):** **`97.3% – 98.7%`** `[Bottom-Up Estimate]`.
  * **Gross Margin (Post-$1M Lifetime, 17% share):** **`80.3% – 81.7%`** (exceeds `>=80%` threshold) `[Bottom-Up Estimate]`.

### 6. Candidate 5 Scores (`0–10`)

| Dimension | Score | Rationale |
| :--- | :---: | :--- |
| **Demand** | **9 / 10** | `25,200+` active Tempo Timesheets installs prove massive, validated B2B demand. |
| **Severity** | **8 / 10** | `worklogAuthor` JQL breakage and app-access lockouts break reporting/billing workflows; `15%` price hike sharpens urgency. |
| **Frequency / Retention** | **10 / 10** | Weekly timesheets + monthly client billing/payroll is one of the stickiest retention loops in SaaS. |
| **Pricing / MoR** | **10 / 10** | Atlassian Marketplace Forge billing (`0%` rev share to `$1M`, `97%–99%` gross margin) + `$150/mo` blended B2B ARPU. |
| **Tech Feasibility** | **8 / 10** | Writing Jira worklogs via Forge `asUser()` API + storing dated billing rate tables in Forge Storage is clean and well-scoped for 1–2 devs. |
| **Timing** | **9 / 10** | Tempo's `15%` Cloud price increase and Atlassian's Forge `0%` up-to-`$1M` incentive create an immediate 2026 entry window. |
