"""Editable c6 script (Round 2): adds Lane B India & Lane C AI cost veins."""

def get_query_overrides() -> dict:
    return {
        "hn_comments_extra": ["\"per month\" klaviyo OR recharge OR shipstation", "\"price hike\" OR \"overpaying\" saas", "\"per month\" llm OR openai cost"],
        "shopify_apps_extra": ["bold-subscriptions", "loop-returns", "aftership"],
        "gplay_india_extra": ["com.dreamplug.androidapp", "com.vaibhavkalpe.android.khatabook"],
    }
