# Cycle 12 Distribution & Crowd Attention Analysis

**Ranking (Zero-Ad-Budget Distribution Potential):**
1. **C12-CAND-01 (Shopify Subscriptions Rev-Share & Contract Lock-In (Recharge)): 25/30**
2. **C12-CAND-09 (Xero Multi-Entity Consolidation Latency & Accuracy Failures (Syft / Joiin / Fathom)): 20/30**

| Candidate | Crowd Attention | Pull Distribution | Self-Serve Conversion | Total | Primary Bottleneck |
| :--- | :---: | :---: | :---: | :---: | :--- |
| **C12-CAND-01** | 8/10 | 9/10 | 8/10 | **25/30** | Mid-market DTC brands often white-label `"Powered by"` portal badges, dampening consumer-to-merchant `K > 0` virality; production payment-token cutover from Recharge requires careful verification despite `<3 min` preview |
| **C12-CAND-09** | 6/10 | 7/10 | 7/10 | **20/30** | Financial consolidation tables have modest muted-feed drama on X/HN; `0` Google Autocomplete hits on generic `"xero consolidation"` templates; messy real-world Charts of Accounts add mapping friction after initial OAuth |

---

## C12-CAND-01: Shopify Subscriptions Rev-Share & Contract Lock-In (Recharge)

- **Wedge:** Contract-free, 0% rev-share Shopify subscription engine with 1-click Recharge migration and native membership/discount compatibility for mid-market brands outgrowing free Shopify Subscriptions (`$149-$499/mo + tx fees` displaced; `AC=8` buyer search pull).

### 15-Second Silent Demo Script
- **Shot 1 (0–5s — Before):** Split screen of Shopify merchant pain: a Recharge invoice (`"$499/mo + 1% + 19¢/tx"` + `"12-Month Contract Lock-In"`) sits next to a red Shopify Checkout banner (`"Discount Code Cannot Combine with Subscription"`).
- **Shot 2 (5–10s — 1-Click Action):** Merchant installs the app from Shopify App Store, pastes a Recharge API key, clicks `"Import Subscribers & Selling Plans"`, and toggles `"Native Shopify Discount Stacking"`.
- **Shot 3 (10–15s — After):** Customer portal loads in `<1s` with `"Skip / Swap / Pause"` cards, stacked VIP discount applies cleanly in Shopify Checkout, and a billing pill flips green: `"0% Rev-Share • Contract-Free • $1,420/mo Saved"`.

### Growth Loop Diagram & Bottleneck
- **Loop:** `[DTC brand launches subscription/membership storefront] -> [End-customers & rival DTC operators interact with the hosted "Manage Subscription" portal & Skip/Swap/Gift links] -> [Subtle "Powered by [App]" portal footer + Shopify Agency Partner referral attribution] -> [Other Shopify merchants & agencies click through and install via Shopify App Store]`
- **Bottleneck:** Mid-market and Shopify Plus brands frequently demand white-labeled customer portals (`"Powered by"` removal), which limits direct consumer-to-merchant `K > 0` exposure unless paired with a Shopify Agency Partner co-branded referral loop and growth-tier badge retention.

### Primary Pull Channel + Free-Tool Wedge
- **Search & Trend Evidence (`verify_trends_and_killcheck.py`):**
  - `"recharge shopify"`, `"shopify subscriptions"`, and `"shopify subscription app"` returned `15` relevant Google Autocomplete suggestions (`"recharge alternative shopify"`, `"recharge shopify pricing"`, `"recharge shopify app pricing"`, `"shopify subscriptions pricing"`, `"shopify subscriptions app pricing"`, `"what is the best subscription app for shopify"`), with `3` vs `2` HN hits (`1.5x` YoY, `rising`). Demand is concentrated in **Shopify App Store ASO + Google merchant search** rather than HN.
  - **Marketplace ASO Keywords:** `shopify subscription app`, `recharge alternative`, `subscriptions`, `recurring payments`, `membership subscriptions`, `0% transaction fee subscriptions`.
- **Free-Tool Wedge:** **Recharge Fee & Contract Bleed Calculator** (`/tools/recharge-fee-calculator`) — merchant enters monthly subscription GMV, AOV, and current Recharge plan (`Standard` vs `Pro`) to calculate exact annual rev-share + per-transaction fee bleed (`$X,XXX/yr` saved) and export a 1-click Recharge token-migration checklist.
- **Programmatic SEO & ORB Targets:** `/alternatives/recharge-shopify-subscriptions`, `/alternatives/shopify-subscriptions-app-limitations`, `/guides/migrate-from-recharge-zero-downtime`. Launch on Shopify App Store, `r/shopify`, Shopify Community Forums, DTC X (`#shopify`, `#dtc`), and Shopify Agency Partner groups.

### `<3 Min` Self-Serve Onboarding Path
1. **Click 1 (0:30):** Click `"Install"` on the Shopify App Store listing (native Shopify OAuth + unified Shopify App Billing).
2. **Click 2 (1:30):** Choose `"Migrate from Recharge"` (paste read-only Recharge API key) or `"Select Products"` to auto-generate native Shopify Selling Plan Groups.
3. **Click 3 (2:30):** Click `"Preview Customer Portal & Test Discount Checkout"` on a staging/live product to verify stacked discount behavior and dry-run subscriber import counts.

- **Crowd Attention Score:** `8/10`
- **Pull Distribution Score:** `9/10`
- **Self-Serve Conversion Score:** `8/10`

---

## C12-CAND-09: Xero Multi-Entity Consolidation Latency & Accuracy Failures (Syft / Joiin / Fathom)

- **Wedge:** Fast, flat-rate multi-entity Xero consolidation with verified intercompany eliminations, accurate AR/AP/cash rollups, and open API/MCP access after Xero's Syft acquisition and multi-org discount phase-out (`$59+/mo` per-entity tools displaced; `AC=5` buyer search pull).

### 15-Second Silent Demo Script
- **Shot 1 (0–5s — Before):** Split screen of multi-entity finance pain: an incumbent consolidation tool hangs on `"Syncing Entity 4 of 12 (Timeout)"`, an AR/AP cell flashes red (`"Intercompany Mismatch: -$14,200"`), and a Xero multi-org discount phase-out bill reads `"$59+/entity/mo"`.
- **Shot 2 (5–10s — 1-Click Action):** Finance lead clicks `"Connect Xero Orgs (Batch OAuth)"`, selects 8 entities, and clicks `"Run Verified Consolidation + Auto-Eliminate Intercompany"`.
- **Shot 3 (10–15s — After):** Consolidated P&L, Balance Sheet, and AR/AP/Cash rollup render in `1.8s` with green `"Intercompany Eliminated: $0.00 Variance"` badges, an `"Export Board Pack / MCP Query"` button, and `"Flat Rate • Unlimited Entities"`.

### Growth Loop Diagram & Bottleneck
- **Loop:** `[Fractional CFO or Accounting Firm publishes consolidated multi-entity Board Pack PDF / live read-only stakeholder link] -> [External board members, investors, auditors, and subsidiary controllers inspect the drilldown report] -> [Footer "Consolidated with [App] • Verified Intercompany Rollup" attribution] -> [Multi-entity CFOs & accounting partners click through and connect their Xero orgs]`
- **Bottleneck:** Board packs and financial statements circulate inside closed investor/audit groups and firms often expect white-labeling, keeping external `K > 0` exposure narrower than public web artifacts unless anchored by Accounting Firm Partner referrals.

### Primary Pull Channel + Free-Tool Wedge
- **Search & Trend Evidence (`verify_trends_and_killcheck.py`):**
  - `"syft analytics"`, `"joiin"`, `"fathom xero"`, and `"xero consolidation"` returned `22` total Google Autocomplete hits, of which `8` are directly relevant buyer-intent queries (`"syft analytics alternatives"`, `"syft analytics pricing"`, `"syft analytics pricing uk"`, `"what is syft analytics"`, `"syft cost"`, `"joiin pricing"`, `"fathom xero pricing"`), while `"xero consolidation"` returned `0` template hits and `"joiin"` drew unrelated `"best joint tool"` / Roblox noise. HN velocity on `"xero consolidation"` was `51` vs `27` (`1.89x` YoY, `rising`).
  - **Marketplace ASO Keywords:** `multi-entity consolidation`, `intercompany eliminations`, `syft alternative`, `joiin alternative`, `xero consolidated reporting`.
- **Free-Tool Wedge:** **Xero Multi-Entity Intercompany & Consolidation Cost Auditor** (`/tools/xero-intercompany-auditor`) — drop Trial Balance CSVs from 2+ Xero orgs (client-side only) to flag unmatched intercompany AR/AP/loan balances and calculate flat-rate savings vs. per-entity Syft/Joiin/Fathom pricing.
- **Programmatic SEO & ORB Targets:** `/alternatives/syft-analytics-xero-pricing`, `/alternatives/joiin-xero-consolidation`, `/alternatives/fathom-multi-entity-reporting`, `/guides/xero-intercompany-eliminations-checklist`. Launch on Xero App Store, `r/Accounting`, `r/xero`, AccountingWEB, and fractional CFO Slack communities.

### `<3 Min` Self-Serve Onboarding Path
1. **Click 1 (0:30):** Click `"Get this app"` on Xero App Store (native Xero OAuth) and authorize multi-org read access.
2. **Click 2 (1:30):** Select 2+ Xero entities in the org picker and accept auto-detected Chart of Accounts & intercompany elimination pairs.
3. **Click 3 (2:30):** Click `"Generate Consolidated Statements"` to view live P&L, Balance Sheet, and AR/AP rollup with green intercompany variance checks.

- **Crowd Attention Score:** `6/10`
- **Pull Distribution Score:** `7/10`
- **Self-Serve Conversion Score:** `7/10`
