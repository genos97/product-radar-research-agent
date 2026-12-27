# Product Radar v5 — Living Product Inventory

## Summary Dashboard
- **Total Verified Evidence Rows:** `599` (`11` with verified buyer `money.basis_quote`)
- **Live Candidates:** `RANKED=0` | `PARKED=1` | `KILLED=2`
- **Median Cluster Purity:** `0.9091` (v5 RANKED bar: `>= 0.75`)
- **Compliance:** `LOCKS_OK` | `0` PII findings | `0` general catch-all clusters

## Tier 1: `RANKED` Product Opportunities
- None yet.
## Tier 2: High-Potential `PARKED` Watchlist
- **V5-CAND-201-01 (Stripe Woo Order Reconcile)** [`A_indie_b2b`, purity `1.0`]: 20 sig, 11 grp, 4 src, 2 money — *P1 willingness_to_pay_ceiling (from v5/redteam/V5-CAND-201-01_r2.md): audit v5/audit/V5-CAND-201-01_r2.json reports 2 money quotes (<3 bar; red-team row cites EV-v5_run_201-WPG1-003), and both flagged rows (EV-v5_run_201-WPI1-002, EV-v5_run_201-WPI1-005) matched pays_tool only on the generic substring 'Subscription' rather than tool spend, leaving 0 verified third-party-tool WTP quotes. Secondary P1 incumbent_bundling cites EV-RT-v5_run_202-V5-CAND-201-01-GH-003 (a weak PayPal sandbox hit; real bundling check against Stripe/WooCommerce native alerts remains open).*

## Tier 3: `KILLED` Graveyard (Adversarial Red Team)
- **V5-CAND-201-02 (Wp Plugin Outage Guard)** [`A_indie_b2b`]: Resolve (Upheld evidence-backed P0 (1)) with snapshotted evidence
- **V5-CAND-202-08 (India Upi Refund Autopay)** [`B_india_consumer_smb`]: Resolve (Upheld evidence-backed P0 (1)) with snapshotted evidence
