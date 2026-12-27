# Red Team Report: V3-C10-CAND-09 (rev 2)

## Steelman
High-Volume Shopify Merchants (>500 orders/mo, CCS-enabled) & PPC/Plus Agencies face recurring friction on Shopify High-Volume Shipping Rules & GMC Parity Engine, evidenced by 6 public signals.

## Own searches
Queries: `Shopify High-Volume open source`, `Shopify High-Volume solved` -> ['EV-RT-backfill_v3-V3-C10-CAND-09-HN-001', 'EV-RT-backfill_v3-V3-C10-CAND-09-GH-001', 'EV-RT-backfill_v3-V3-C10-CAND-09-GH-002', 'EV-RT-backfill_v3-V3-C10-CAND-09-GH-003']

## 10-Vector Attack Table
| # | Vector | Attack | Severity | Evidence |
|---|---|---|---|---|
| 1 | vitamin_vs_painkiller | Standard risk check for vitamin_vs_painkiller | P2 | speculative |
| 2 | incumbent_bundling | Found open-source/free discussion: Launch HN: Convoy (YC W22) – Open-source cloud-native webhooks service | P1 | EV-RT-backfill_v3-V3-C10-CAND-09-HN-001 |
| 3 | willingness_to_pay_ceiling | Only 0 money-backed quotes (<3 bar) | P1 | EV-backfill_v3-V3-C10-CAND-09-GH-003 |
| 4 | distribution_stall | Standard risk check for distribution_stall | P2 | speculative |
| 5 | fix_once_churn | Standard risk check for fix_once_churn | P2 | speculative |
| 6 | platform_fragility | Standard risk check for platform_fragility | P2 | speculative |
| 7 | ops_support_drag | Standard risk check for ops_support_drag | P2 | speculative |
| 8 | evidence_quality | Only 6 verified signals (<15 bar) | P1 | EV-backfill_v3-V3-C10-CAND-09-GH-003 |
| 9 | lane_fit | Standard risk check for lane_fit | P2 | speculative |
| 10 | legal | Standard risk check for legal | P2 | speculative |

## Cheapest kill test
Ask 10 target buyers for a pre-order or paid pilot; kill if <2 commit within 7 days.

## Conclusion gaps
- Bottom-up size / conversion rate marked UNKNOWN; requires real pilot test.
