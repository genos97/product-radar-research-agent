# V3-C3-CAND-07 WooStripe Watchdog & Dispute Layer, memo rev 1 (v3 Import)
Lane: A_indie_b2b | Imported from: c:\Users\vk7mm\Grind\startup-research\final-reports\cycle_03_product_radar_report.md

1. Problem Overview: WooCommerce Stripe Gateway 10.8.x-11.x auto-enabled Adaptive Pricing/Checkout Sessions that dropped order_id metadata, leaving paid orders stuck in Pending until auto-cancelled; Chargeflow also takes a 25% cut on won chargebacks.
2. Solution Wedge: External SaaS watchdog (zero WP plugin) polling Stripe Checkout Sessions/PaymentIntents vs WooCommerce REST every 5 min to reconcile orphaned paid orders plus Visa CE 3.0 dispute evidence PDFs at $29-$79/mo (0% cut).
3. Overall Description: Revenue-protection monitor for >$10k/mo WooCommerce stores and WP agencies via Paddle/Dodo (~91.2% GM). Rising HN interest (1.89x YoY), though Stripe patches and DisputeGuard's free tier create P1 churn/retention checks.
4. Pricing/MoR: Paddle / Dodo Payments ($29-$79/mo) | v3 Score: 71.2
5. Snapshot status: UNKNOWN (v3 dossier has no v4 scrubbed snapshots)
