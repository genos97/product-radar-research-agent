# Red Team Report: V3-C5-CAND-01 (rev 2)

## Steelman
Scaling Shopify Brands (>100 orders/mo) fleeing Loop fees & carrier lock-in face recurring friction on Shopify Returns & RMA Flat-Rate BYO-Carrier Portal, evidenced by 6 public signals.

## Own searches
Queries: `Shopify Returns open source`, `Shopify Returns solved` -> ['EV-RT-backfill_v3-V3-C5-CAND-01-HN-001', 'EV-RT-backfill_v3-V3-C5-CAND-01-HN-002', 'EV-RT-backfill_v3-V3-C5-CAND-01-HN-003']

## 10-Vector Attack Table
| # | Vector | Attack | Severity | Evidence |
|---|---|---|---|---|
| 1 | vitamin_vs_painkiller | Standard risk check for vitamin_vs_painkiller | P2 | speculative |
| 2 | incumbent_bundling | Found open-source/free discussion: Pyversity with Thomas van Dongen | P1 | EV-RT-backfill_v3-V3-C5-CAND-01-HN-001 |
| 3 | willingness_to_pay_ceiling | Only 0 money-backed quotes (<3 bar) | P1 | EV-backfill_v3-V3-C5-CAND-01-HN-001 |
| 4 | distribution_stall | Standard risk check for distribution_stall | P2 | speculative |
| 5 | fix_once_churn | Standard risk check for fix_once_churn | P2 | speculative |
| 6 | platform_fragility | Standard risk check for platform_fragility | P2 | speculative |
| 7 | ops_support_drag | Standard risk check for ops_support_drag | P2 | speculative |
| 8 | evidence_quality | Only 6 verified signals (<15 bar) | P1 | EV-backfill_v3-V3-C5-CAND-01-HN-001 |
| 9 | lane_fit | Standard risk check for lane_fit | P2 | speculative |
| 10 | legal | Standard risk check for legal | P2 | speculative |

## Cheapest kill test
Ask 10 target buyers for a pre-order or paid pilot; kill if <2 commit within 7 days.

## Conclusion gaps
- Bottom-up size / conversion rate marked UNKNOWN; requires real pilot test.
