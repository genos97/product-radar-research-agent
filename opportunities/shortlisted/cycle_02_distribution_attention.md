# Cycle 2 Distribution & Crowd Attention Analysis

**Ranking (Zero-Ad-Budget Distribution Potential):**
1. **C2-CAND-07 (HTML Email Preview & Fixer): 26/30**
2. **C2-CAND-09 (Shopify 2027 Deprecation & Conflict Auditor): 25/30**
3. **C2-CAND-08 (Zero-Per-Seat Proposal + E-Sign + Deposit): 21/30**
4. **C2-CAND-03 (WooCommerce GA4 Tracker & Dashboard): 20/30**

| Candidate | Crowd Attention | Pull Distribution | Self-Serve Conversion | Total | Primary Bottleneck |
| :--- | :---: | :---: | :---: | :---: | :--- |
| **C2-CAND-07** | 9/10 | 8/10 | 9/10 | **26/30** | Rendering infra cost on free tier |
| **C2-CAND-09** | 8/10 | 9/10 | 8/10 | **25/30** | Offline-token check needs Shopify OAuth |
| **C2-CAND-08** | 6/10 | 7/10 | 8/10 | **21/30** | Crowded SEO; Stripe Connect setup step |
| **C2-CAND-03** | 5/10 | 8/10 | 7/10 | **20/30** | Dry silent demo; no natural K>0 loop |

---

## C2-CAND-03: Lightweight WooCommerce GA4 E-Commerce Event Tracker
- **15s Silent Demo:** Split screen: WooCommerce `$4,820` vs GA4 `$0.00` ("420KB JS bloat") -> Paste `G-9X2K` + toggle Server-Side Dedup -> GA4 Realtime + WP widget green (`purchase: $149`, `1.8KB script`).
- **Viral Loop:** Weakest (`K ≈ 0`). Only viable loop is Agency Multi-Site + Client Monthly Audit PDF.
- **Pull Channel:** WP.org ASO (`ga4-woocommerce-tracker`) + Free URL DataLayer Checker + Programmatic SEO (`/fix-woocommerce-ga4-[event]`).
- **<3 Min Onboarding:** Install plugin -> paste `G-XXXX` -> click Sandbox Test Order.

## C2-CAND-07: HTML Email Cross-Client Preview & Broken-Layout Fixer
- **15s Silent Demo:** Paste raw HTML -> Outlook 2019 mangled + Gmail Dark Mode invisible CTA -> Click `"Auto-Fix MSO + Dark Mode"` -> 4-up grid snaps aligned + `"Copy Fixed HTML"`.
- **Viral Loop:** `"Share Client QA Link"` (`preview.tool/qa/x9k2`) -> Client/copywriter opens without login -> clicks `"Test your own email HTML free"`.
- **Pull Channel:** VS Code / Chrome / Figma ASO + Free Outlook & Dark Mode Breakage Checker + Programmatic SEO (`/fix-email-bug/[client]-[issue]`).
- **<3 Min Onboarding:** Zero-signup sandbox editor -> paste HTML -> instant render + auto-fix diff.

## C2-CAND-08: Zero-Per-Seat Client Proposal + E-Sign + Deposit Link
- **15s Silent Demo:** `"PandaDoc: $49/seat x 4 = $2,352/yr"` -> Toggle `"50% Deposit ($2,500)"` -> Client mobile finger-sign + Apple Pay `"Signed & $2,500 Paid"` + `"0 Seat Fees"`.
- **Viral Loop:** Every sent proposal hits an external B2B buyer with `"Sent with [Tool] — $0/seat proposals + instant deposits"` footer CTA.
- **Pull Channel:** Stripe App Marketplace + Free SOW/Deposit Clause Generator + Programmatic SEO (`/templates/[service]-proposal-with-deposit`).
- **<3 Min Onboarding:** Pick template -> set deposit % -> Test Mode preview (Stripe Express KYC deferred until live send).

## C2-CAND-09: Shopify Theme/App Conflict & 2027 ScriptTag/Offline-Token Auditor
- **15s Silent Demo:** Paste `mystore.myshopify.com` -> Red alert: `"DEADLINE: March 1, 2027 — 3 Legacy ScriptTag Apps Will Silently Vanish + 2 Theme CSS Collisions"` -> Click `"Export Fix Brief"` -> Shareable report + dev email draft.
- **Viral Loop:** Merchant shares Fix Report URL with Shopify agency/freelancer -> Agency scans all 15+ client stores on retainer.
- **Pull Channel:** Shopify App Store ASO (`scripttag deprecation`, `2027 shopify audit`) + No-login public storefront ScriptTag scanner + Programmatic SEO (`/shopify-2027-check/[app-name]`).
- **<3 Min Onboarding:** Paste public store URL (0:30) -> immediate ScriptTag/CSS score (1:15) -> 1-click OAuth for private app & offline token audit (2:30).
