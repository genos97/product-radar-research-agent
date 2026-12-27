# Cycle 10 — Product Radar Final Report

**Date:** 2026-12-26
**Pipeline:** Signal Mining → 5-Gate Early Kill (`8` killed) → Competitor Wedge, Distribution & Commercial MoR → Independent Fatal Flaw Critic (`2` P0 kills, `1` survivor)
**Scoring Formula:** `1.5*Dem + 1.5*Att + 1.5*Dist + 1.2*Wedge + 1.0*Sev + 1.0*Freq + 0.8*Conv + 0.5*Tech + 0.5*Price + 0.5*Time`

---

## Executive Summary

Out of 11 candidates mined in Cycle 10, 8 failed early Gate/Trend checks (`cycle_10_rejected.md`), and 2 more (`C10-CAND-04`, `C10-CAND-08`) were killed at **P0** by the independent Fatal Flaw Critic. **One survivor (`C10-CAND-09`)** cleared all gates and critic checks with a weighted score of **`74.6 / 100`** (`INVESTIGATE FURTHER (Pre-Code Validation Required)`).

| Rank | ID | Concept | Verdict | Score | Confidence | Est. Year-1 SOM | Day-1 MoR |
|---:|---|---|---|---:|---|---|---|
| **1** | `C10-CAND-09` | **Shopify High-Volume Shipping Rules & GMC Parity Engine** | `INVESTIGATE FURTHER (Pre-Code Validation Required)` | **74.6** | `High` | `$60.2k–$120.4k ARR` | Shopify App Store (`0% <$1M` + `2.9%` proc.) |
| — | `C10-CAND-04` | Shopify Custom Bundle Builder (`$99/mo` paywall) | `REJECT (P0)` | `0.0` | `High` | — | Killed: `Bundler` already sells Mix & Match at `$9.99/mo` |
| — | `C10-CAND-08` | Shopify Dimensional Box-Packing (`$100–$250/mo`) | `REJECT (P0)` | `0.0` | `Medium-High` | — | Killed: `Boxify` starts at `$19/mo`; missing native `L×W×H` blocks `<3 min` |

---

## Survivor Deep Dive: `C10-CAND-09` — Shopify High-Volume Shipping Rules & GMC Parity Engine

### Problem & 10x Wedge
- **Incumbent Pain:** High-volume Shopify stores outgrow native shipping profiles and hit punitive order-volume cliffs on **`ShipperHQ`** (`~$75/mo` @ `≤200` orders → `~$350/mo` @ `≤1,000` orders → `~$600/mo` @ `≤2,000` orders; [shipperhq.com](https://shipperhq.com/), [apps.shopify.com/shipperhq](https://apps.shopify.com/shipperhq)) and **`Intuitive Shipping`** (`$70/mo` @ `≤500` orders → `$150/mo` @ `2,000` → `$300/mo` @ `5,000`; [intuitiveshipping.com](https://intuitiveshipping.com/), [apps.shopify.com/intuitive-shipping](https://apps.shopify.com/intuitive-shipping)), while struggling with Google Merchant Center (GMC) shipping-mismatch disapprovals because Shopify's Google & YouTube app only reads native General Shipping Profiles.
- **10x Wedge:** A hybrid **Shopify Delivery Customization Function** ([shopify.dev/docs/api/functions/latest/delivery-customization](https://shopify.dev/docs/api/functions/latest/delivery-customization)) + `CarrierService` rule engine at **`$39/mo` flat** (up to 2,500 orders/mo) and **`$89/mo` flat** (unlimited orders, zero reinstall hikes), with defensive fallback rates (preventing blank-checkout crashes) and an automated GMC shipping-table parity exporter/audit.

### Scorecard Breakdown (`74.6 / 100`)
| Criterion | Weight | Raw (0–10) | Weighted | Rationale |
|---|---:|---:|---:|---|
| **Proven Demand & Spend** | 15% | 8.0 | 12.00 | Intuitive Shipping (`500+` reviews, `$70–$300+/mo`) & ShipperHQ (`$75–$600/mo`) prove heavy B2B spend; tempered by `Parcelify` (`$19.99/mo`, [parcelify.co](https://www.parcelify.co/), [apps.shopify.com/parcelify](https://apps.shopify.com/parcelify)) serving simpler tag/zip rules. |
| **Crowd Attention & Demo** | 15% | 5.0 | 7.50 | Backend shipping rules & GMC parity lack 15s social-feed drama and produce zero shopper-facing `K > 0` loops. |
| **Pull Distribution** | 15% | 7.5 | 11.25 | `4` Google Autocomplete hits each on `"shipperhq"` (`"shipperhq alternatives"`, `"shipperhq pricing"`) and `"intuitive shipping"` + Shopify App Store ASO; `0` hits on generic `"shopify shipping rules"`. |
| **10x Wedge** | 12% | 7.5 | 9.00 | `4x–7x` cheaper than ShipperHQ (`$350–$600/mo`) and Intuitive Shipping (`$150–$300+/mo`) for high-volume multi-origin + GMC parity stores. |
| **Severity & Urgency** | 10% | 8.5 | 8.50 | Misquoted shipping erodes margin; GMC mismatches suspend Shopping ads; blank-checkout rule errors halt 100% of revenue. |
| **Frequency & Retention** | 10% | 9.0 | 9.00 | Live checkout infrastructure triggered on every order, annual carrier GRI, and catalog/warehouse update. |
| **Self-Serve Conversion** | 8% | 7.0 | 5.60 | Requires Shopify CCS (Grow annual/+$20/mo, Advanced, or Plus) for `CarrierService`, plus separate Google OAuth / manual disable of Shopify Google channel auto-import for GMC parity. |
| **Technical Feasibility** | 5% | 7.0 | 3.50 | Delivery Customization Functions capped at 25 active customizations with zero network I/O; `CarrierService` requires strict sub-3–10s latency SLA. |
| **Pricing & MoR Margin** | 5% | 9.0 | 4.50 | `$39–$89/mo` via Shopify App Store Billing API (`0%` rev share `<$1M` + `2.9%` proc.; [shopify.dev/docs/apps/launch/billing](https://shopify.dev/docs/apps/launch/billing)) → `~91.5%–94.6%` gross margin. |
| **Timing / Unlock** | 5% | 7.5 | 3.75 | Delivery Customization Functions maturity + Google Content-to-Merchant API shift + ongoing ShipperHQ/Intuitive Shipping volume-cliff backlash. |
| **Total** | **100%** | — | **74.60** | **`INVESTIGATE FURTHER (Pre-Code Validation Required)`** |

### Pre-Code Validation Next Step
Run a 7-day validation test: launch the free **Shopify-to-GMC Shipping Parity Checker** + `"ShipperHQ / Intuitive Shipping Alternative"` landing page; require **10+ high-volume (`>500 orders/mo`) CCS-enabled stores** to submit their rule matrix or GMC mismatch warning and commit to a `$39–$89/mo` pilot before writing production code.

---

## Verified Citations (All HTTP 200 Checked)
- `https://apps.shopify.com/shipperhq` · `https://shipperhq.com/`
- `https://apps.shopify.com/intuitive-shipping` · `https://intuitiveshipping.com/`
- `https://apps.shopify.com/parcelify` · `https://www.parcelify.co/`
- `https://apps.shopify.com/bundler-product-bundles` · `https://bundler.app/`
- `https://apps.shopify.com/shopify-bundles` · `https://apps.shopify.com/easy-bundles` · `https://apps.shopify.com/bundle-builder`
- `https://apps.shopify.com/boxify` · `https://www.boxifyapp.com/` · `https://apps.shopify.com/calcurates`
- `https://shopify.dev/docs/apps/launch/billing` · `https://shopify.dev/docs/api/functions/latest/delivery-customization` · `https://shopify.dev/docs/api/functions/latest/cart-transform`
