"""Editable c6 script (v6_run_302): adds high-WTP commercial spend & money-bleed query veins."""


def get_query_overrides() -> dict:
    return {
        "hn_comments_extra": [
            '"chargeback" OR "unexpected bill" shopify OR stripe',
            '"price hike" OR "renewal" "per month" saas',
            '"overpaying" "per seat" OR "annual plan"',
            '"hard to cancel" OR "auto-renew" "charged"',
        ],
        "shopify_apps_extra": [
            "bold-subscriptions",
            "loop-returns",
            "shipstation",
            "yotpo-social-reviews",
        ],
        "gplay_india_extra": [
            "in.vyapar.vyaparapp",
            "com.vaibhavkalpe.android.khatabook",
            "com.dreamplug.androidapp",
        ],
    }
