# Cycle 2 Competitor & Wedge Analysis

| Candidate | Wedge Score (/10) | Evidence Confidence | Core 10x Wedge |
|---|---:|---|---|
| **C2-CAND-09** (Shopify 2027 Auditor) | **8.5** | High | Hard 2027 ScriptTag/Token enforcement deadline; 30s scan vs $850–$2,500 agency audit |
| **C2-CAND-07** (HTML Email Preview & Auto-Fixer) | **8.0** | High | $19–$29/mo flat + 1-click MSO/Dark-Mode auto-patcher vs $500/mo Litmus & $99/mo EoA |
| **C2-CAND-03** (WooCommerce GA4 Webhook Tracker) | **6.5** | High | Webhook-first `purchase` dedup + <5KB script at $49–$79/yr vs 2.5★/2.8★ plugins (SweetCode competes) |
| **C2-CAND-08** (Zero-Seat Proposal + E-Sign + Deposit) | **5.5** | High | Red ocean: HoneyBook ($36/mo flat), Dubsado ($20/mo), PandaDoc (5 free/mo), DocuSeal (free OSS) |

## C2-CAND-03: WooCommerce GA4 E-Commerce Tracker
- **Layer 1:** ExactMetrics ($99.50–$199.50/yr), PixelYourSite Pro (~$249/yr), WooCommerce Pixel Manager Pro (SweetCode).
- **Layer 2:** Official `GA for WooCommerce` (2.8★, 100k installs — misses `purchase` events on gateway redirects & cache plugins), `GTM4WP` (free, requires GTM skill).
- **Layer 3:** Manual GTM container + cache exclusions + custom PHP snippets.

## C2-CAND-07: HTML Email Cross-Client Preview & Broken-Layout Fixer
- **Layer 1:** Litmus (~$500/mo Core), Email on Acid ($99–$199/mo metered), Parcel.io ($29–$56/seat/mo).
- **Layer 2:** Mailtrap (HTML compatibility checker only, no auto-fix), MJML/Maizzle (require full template rewrite).
- **Layer 3:** Postdrop.io, Unspam.email, manual test sends to personal Gmail/Outlook.

## C2-CAND-08: Zero-Per-Seat Proposal + E-Sign + Deposit Link
- **Layer 1:** DocuSign ($25–$65/user/mo), PandaDoc ($19–$65/seat/mo; Free 5 docs/mo unlimited seats), Better Proposals ($19–$49/user/mo), HoneyBook ($36/mo flat unlimited), Dubsado ($20–$55/mo), Bonsai ($15–$39/user/mo).
- **Layer 2:** DocuSeal (free self-hosted OSS; $20/user/mo Cloud Pro).
- **Layer 3:** Google Docs PDF + PandaDoc free tier + Stripe Payment Link.

## C2-CAND-09: Shopify Theme/App Conflict & 2027 Deprecation Auditor
- **Layer 1:** Boutique Shopify Agencies ($850–$2,500 audit; $3k–$5k+ Plus), generic monthly speed/SEO apps ($100–$150/mo).
- **Layer 2:** Shopify CLI Theme Check (static Liquid/JSON linter only; no live ScriptTag/AJAX-cart/offline-token check), ThemeSafe/Theme Drift (malware/version diff only).
- **Layer 3:** Manual page-source search for `"asyncLoad"` + manual App Embed toggling on theme clones.
