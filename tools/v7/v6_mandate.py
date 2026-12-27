"""
V6 Anti-Failure Mandate & Commercial Spend Sources Registry.
Highlights WHY v1-v5 failed and enforces V6's code-level fixes across all outputs.
"""

ANTI_FAILURE_HIGHLIGHT = """\
> [!IMPORTANT]
> **WHY PREVIOUS VERSIONS (v1–v5) FAILED & WHAT V6 FIXES IN CODE:**
> - **v1–v3 failed:** Generic AI wrappers, tiny micro-patches, and consumer complaint-forwarding apps with zero verified willingness-to-pay.
> - **v4 failed:** Diluted `*_general` catch-all buckets, 5-star WordPress praise leaks, `"works fine"` / `$1.8B` macro-news money false positives, 0 Lane B India ranked, and 0 Red-Team kills.
> - **v5 failed (`0 RANKED`):** Over-relied on free developer bug trackers (GitHub Issues, StackOverflow, WP Support Forums) where users file technical bugs instead of budget-holding buyers losing real money or paying for painful software (`1.8%` money yield; `'Subscription'` plugin-name FPs).
> - **V6 Code-Enforced Fix:** Mine proven **commercial spend & money-bleed sources** (`shopify_app_reviews`, `remoteok_jobs`, `google_play_in`, `app_store_in_rss`, `hn_algolia` spend/price-hike comments, paid `mozilla_amo`, `devto_api`) + enforce the **Commercial Spend Gate** (`>= 2` verified money quotes from commercial sources; `P0_BUG_TRACKER_ONLY` kills bug-tracker-only ideas).
"""

COMMERCIAL_MONEY_SOURCES = {
    "shopify_app_reviews",
    "remoteok_jobs",
    "google_play_in",
    "app_store_in_rss",
    "hn_algolia",
    "hn_india_comments",
    "mozilla_amo",
    "devto_api",
}
