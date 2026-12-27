# Persistent Working Memory
- High-yield Lane A veins: WooCommerce+Stripe webhook/reconciliation, SaaS tier-cliff price hikes, LLM token/meter drift.
- High-yield Lane B veins: India UPI failed-debit refunds, GST/e-invoice/Tally sync, Razorpay/Shiprocket checkout failures.
- [v5_run_204] Added high-WTP money+pain intersection queries across Lanes A, B, C.
- [v5_run_205] Run 204 diagnostics (answer-free): 453 rows (255 unique dedup_keys); `money_signal_rate=0.0132` (9 flagged rows, 7 from WP India plugin-feature 'Subscription' / 'for WooCommerce' FPs, only 2 verified spend hits in Lane A, 0 `loses_money`/`pays_person`/`would_pay`).
- [v5_run_205] Multi-source yield gaps: `hn_india_comments` (0/8 on_topic) and `github_india_smb` (0/7 on_topic) returned hiring/AI-handoff/spec noise; Lane C exploration returned 0 rows. Highest-yield sources were `stackexchange_api` (25/42), `wp_india_support_rss` (35/72), `stackexchange_india` (9/22), and `wp_support_rss` (26/72).
- [v5_run_205] Priority next-cycle veins: Lane A (Stripe/QuickBooks/Xero double-charge, chargeback, reconciliation loss); Lane B India (UPI autopay failed-debit refunds, Razorpay settlement delays, GST e-invoice IRN rejections, Tally/CA compliance penalties, Shiprocket COD remittance & weight-discrepancy deductions); Lane C (Paddle/LemonSqueezy/Gumroad payouts, VAT/chargeback disputes, micro-SaaS dunning).
