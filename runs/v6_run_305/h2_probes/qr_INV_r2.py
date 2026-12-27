"""Editable c6 script (Round 1): adds high-WTP commercial Shopify & HN spend veins."""

def get_query_overrides() -> dict:
    return {
        "hn_comments_extra": ["\"per month\" klaviyo OR recharge OR shipstation", "\"price hike\" OR \"overpaying\" saas"],
        "shopify_apps_extra": ["bold-subscriptions", "loop-returns"],
        "gplay_india_extra": ["com.dreamplug.androidapp"],
    }
