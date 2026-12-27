# Red Team Report: V3-C7-CAND-02 (rev 2)

## Steelman
Shopify Merchants with Square POS & multi-supplier feeds face recurring friction on Shopify Supplier & POS Inventory Sync, evidenced by 5 public signals.

## Own searches
Queries: `Shopify Supplier open source`, `Shopify Supplier solved` -> ['EV-RT-backfill_v3-V3-C7-CAND-02-GH-002']

## 10-Vector Attack Table
| # | Vector | Attack | Severity | Evidence |
|---|---|---|---|---|
| 1 | vitamin_vs_painkiller | Standard risk check for vitamin_vs_painkiller | P2 | speculative |
| 2 | incumbent_bundling | Found open-source/free discussion: MASTER BRIEF — Intelligent Product Catalog & Validation Engine | P1 | EV-RT-backfill_v3-V3-C7-CAND-02-GH-002 |
| 3 | willingness_to_pay_ceiling | Only 0 money-backed quotes (<3 bar) | P1 | EV-backfill_v3-V3-C7-CAND-02-WP-001 |
| 4 | distribution_stall | Standard risk check for distribution_stall | P2 | speculative |
| 5 | fix_once_churn | Standard risk check for fix_once_churn | P2 | speculative |
| 6 | platform_fragility | Standard risk check for platform_fragility | P2 | speculative |
| 7 | ops_support_drag | Standard risk check for ops_support_drag | P2 | speculative |
| 8 | evidence_quality | Only 5 verified signals (<15 bar) | P1 | EV-backfill_v3-V3-C7-CAND-02-WP-001 |
| 9 | lane_fit | Standard risk check for lane_fit | P2 | speculative |
| 10 | legal | Standard risk check for legal | P2 | speculative |

## Cheapest kill test
Ask 10 target buyers for a pre-order or paid pilot; kill if <2 commit within 7 days.

## Conclusion gaps
- Bottom-up size / conversion rate marked UNKNOWN; requires real pilot test.
