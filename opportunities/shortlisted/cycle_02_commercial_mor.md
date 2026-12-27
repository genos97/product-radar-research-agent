# Cycle 2 Commercial & MoR Analysis (As of Dec 25, 2026)

> **Global MoR Note:** Lemon Squeezy stopped new sign-ups Nov 16, 2026 and winds down Mar 31, 2027 `[Verified Fact]`. Use **Paddle** (`5% + $0.50`), **Polar.sh** (`5% + $0.50` or `$20/mo + 3.8% + $0.40`), **Dodo Payments** (`4% + $0.40` US), or **Shopify App Store** (`0%` rev share on first `$1M` lifetime; `2.9%` processing) `[Verified Fact]`.

| Candidate | Est. 24-Mo SOM ARR | 6-Mo Churn Cliff | Day-1 MoR Stack | Est. Gross Margin |
| :--- | :--- | :--- | :--- | :--- |
| **C2-CAND-07 (Email QA & Auto-Fixer)** | `$706k` `[Bottom-Up Estimate]` | Low (weekly send QA) | Paddle / Polar | ~88% *if preview-capped* |
| **C2-CAND-09 (Shopify 2027 Auditor)** | `$418k` `[Bottom-Up Estimate]` | **Extreme** (post-Mar 2027) | Shopify App Store (`0%` <$1M) | ~95% |
| **C2-CAND-08 (Zero-Seat Proposals)** | `$421k` `[Bottom-Up Estimate]` | Moderate (agency vs solo) | Paddle + Stripe Connect | ~92% |
| **C2-CAND-03 (WooCommerce GA4)** | `$320k` `[Bottom-Up Estimate]` | High (set-and-forget) | Paddle / Polar | ~94% |

## C2-CAND-03: WooCommerce GA4 E-Commerce Tracker
- **WTP Proof:** PixelYourSite Pro `$199–$249/yr` (`400k+` installs), MonsterInsights Pro `$199–$399/yr` (`3M+` installs), GTM4WP (`700k+` installs). `[Verified Fact]`
- **Sizing:** TAM `4.31M` stores × `$99/yr` = `$426.7M/yr`; SAM `646.5k` commercial stores (`15%`) = `$64.0M/yr`; 24-mo SOM `0.5%` = `3,233` stores = **`$320k ARR`**. `[Bottom-Up Estimate]`
- **Scores:** Dem `8`, Sev `6`, Freq/Ret `5`, Tech `9`, Price/MoR `8`, Timing `6`.

## C2-CAND-07: HTML Email Cross-Client Preview & Broken-Layout Fixer
- **WTP Proof:** Litmus killed `$79–$199/mo` tiers Aug 1, 2025; Core starts `~$500/mo` (`$5,000/yr`). Email on Acid / Mailgun Inspect `$99–$199/mo` (metered). `[Verified Fact]`
- **Sizing:** TAM `600k` commercial email senders (`211k+` Klaviyo + `~400k` Mailchimp) × `$49/mo` = `$352.8M/yr`; SAM `120k` custom-HTML orgs (`20%`) = `$70.6M/yr`; 24-mo SOM `1%` = `1,200` orgs = **`$705.6k ARR`**. `[Bottom-Up Estimate]`
- **COGS Warning:** Real Outlook/VM renders cost `~$0.005–$0.02/preview`; must cap at `300 previews/mo` on `$49/mo` to keep `~88%` GM.
- **Scores:** Dem `8`, Sev `8`, Freq/Ret `9`, Tech `5`, Price/MoR `8`, Timing `9`.

## C2-CAND-08: Zero-Per-Seat Client Proposal + E-Sign + Deposit Link
- **WTP Proof:** PandaDoc `$100M ARR` (`56k+` customers, `$19–$65/seat/mo`), HoneyBook `$140M ARR` (`100k+` members, `$36/mo` flat). `[Verified Fact]`
- **Sizing:** Narrow software-buying TAM `300k` SMBs × `$39/mo` = `$140.4M/yr`; SAM `75k` 2–10 person micro-agencies = `$35.1M/yr`; 24-mo SOM `1.2%` = `900` agencies = **`$421.2k ARR`**. `[Bottom-Up Estimate]`
- **Compliance Rule:** Client deposits MUST route through the agency's own Stripe Connect, never the SaaS MoR.
- **Scores:** Dem `8`, Sev `7`, Freq/Ret `7`, Tech `8`, Price/MoR `8`, Timing `6`.

## C2-CAND-09: Shopify Theme/App Conflict & 2027 ScriptTag/Offline-Token Auditor
- **WTP Proof:** GhostCode (`$9–$29/mo`), Store Health (`$19.99/mo`), freelance ScriptTag audits (`$79–$399`). `[Verified Fact]`
- **Sizing:** TAM `2.86M–3.11M` Shopify stores + `4,243` Partner agencies × `$19/mo` = `$652M–$709M/yr`; SAM `300k` app-heavy stores × `$29/mo` = `$105.9M/yr`; 24-mo SOM `0.4%` = `1,200` stores = **`$417.6k ARR`**. `[Bottom-Up Estimate]`
- **Extreme Churn Cliff:** Shopify hard-stops ScriptTags **Mar 1, 2027** (~9 weeks away); must anchor on continuous theme/app conflict & ghost-code CI monitoring or die Q2 2027. `[Verified Fact]`
- **Scores:** Dem `7`, Sev `9`, Freq/Ret `4`, Tech `8`, Price/MoR `9`, Timing `10`.
