"""Editable c6 script (v7_run_403): live-verified HTTP 200 commercial-spend Shopify, India Play Store B2B/SMB/OTA, and HN spend/chargeback/price-hike veins."""


def get_query_overrides() -> dict:
    return {
        "hn_comments_extra": [
            "\"per month\" klaviyo OR recharge OR shipstation",
            "\"price hike\" OR \"overpaying\" saas",
            "\"chargeback\" OR \"dispute\" stripe OR shopify",
            "\"billing error\" OR \"double charged\" quickbooks OR xero OR gusto",
            "\"refund stuck\" OR \"payout frozen\" razorpay OR shiprocket OR paytm",
        ],
        "shopify_apps_extra": [
            "bold-subscriptions",
            "loop-returns",
            "omnisend",
            "privy",
            "klaviyo-email-marketing",
            "aftership",
        ],
        "gplay_india_extra": [
            "com.indiamart.m",
            "com.justdial.search",
            "com.zoho.books",
            "com.shiprocket.shiprocket",
            "com.makemytrip",
            "com.goibibo",
        ],
    }
