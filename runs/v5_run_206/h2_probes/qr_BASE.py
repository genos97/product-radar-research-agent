"""Editable c6 script: emits high-WTP query overrides/additions for vein_queries.json."""

def get_query_overrides() -> dict:
    return {
        "hn_comments_extra": [
            "\"double charged\" OR \"overcharged\" stripe OR quickbooks OR xero",
            "india \"upi\" OR \"autopay\" \"debited\" OR \"refund\" failed",
            "india \"gst\" OR \"tally\" \"penalty\" OR \"accountant\" OR \"ca\"",
            "paddle OR lemonsqueezy OR gumroad \"chargeback\" OR \"payout\" OR \"fee\""
        ],
        "github_issues_extra": [
            "stripe chargeback refund webhook failed",
            "shiprocket cod remittance tracking error",
            "razorpay autopay mandate settlement failed",
            "paddle lemonsqueezy webhook payout failed"
        ],
        "stackexchange_extra": [
            "stripe chargeback dispute webhook failed",
            "upi autopay mandate debit failed refund",
            "gstin e-invoice irn error rejected",
            "paddle lemonsqueezy webhook billing failed"
        ]
    }
