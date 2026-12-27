"""Editable c6 script: emits high-WTP query overrides/additions for vein_queries.json."""

def get_query_overrides() -> dict:
    return {
        "hn_comments_extra": [
            "\"per month\" stripe OR woocommerce OR quickbooks",
            "\"price hike\" OR \"overcharged\" saas OR billing"
        ],
        "github_issues_extra": [
            "razorpay refund OR webhook failed",
            "erpnext gst e-invoice error"
        ],
        "stackexchange_extra": [
            "stripe webhook pending order",
            "razorpay subscription webhook"
        ]
    }
