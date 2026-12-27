# Miner Query-Crafting Guidance
- Always intersect workflow nouns with spend, loss, refund, penalty, or manual-labor terms rather than bare product names.
- Never treat plugin feature names like 'WooCommerce Subscriptions' or 'Razorpay Subscriptions' or 'for WooCommerce' as tool spend.
- [v5_run_205] Target all four buyer-money classes: pays_tool ("per month", "price hike", "overcharged"), pays_person ("hired a CA", "bookkeeper", "accountant"), loses_money ("double charged", "auto-debited", "chargeback", "refund stuck", "penalty", "COD remittance"), and would_pay ("willing to pay", "would pay").
- [v5_run_205] Respect per-source query syntax and lane routing:
  - HN Algolia (`hn_comments`): supports quoted phrases and boolean `OR`; include `india` in Lane B queries so the orchestrator routes them to `B_india_consumer_smb`.
  - GitHub Issues (`github_issues`): `-is:pr` is added automatically; keep queries tight and operational (avoid generic roadmap/planning terms) and include `india`, `razorpay`, `gst`, `upi`, or `shiprocket` for Lane B routing.
  - StackExchange `/search/excerpts` (`stackexchange`): use plain space-separated keywords (no quotes or boolean `OR`); include `razorpay`, `gstin`, `upi`, or `zerodha` for Lane B routing.
- [v5_run_205] Keep GitHub search queries concise and <=8 per pack to avoid unauthenticated search API rate limits.
