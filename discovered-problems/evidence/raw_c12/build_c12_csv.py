import csv

rows = [
    # --- Cluster 1: Recharge 10% rev-share & annual contract lock-in ---
    (
        "C12-SIG-001", "marketplace_decay", "shopify_app_store", "Recharge Subscriptions",
        "https://apps.shopify.com/subscription-payments/reviews?ratings%5B%5D=1", "2026-03-07",
        "7 years using app", "1★", "over_10pct_recurring_revenue_fees",
        "Started using this app many years ago when they had fair pricing. Now we are locked into them since we cannot easily move subscribers, and they have massively raised prices while doing nothing. Their fees amount to over 10% of our recurring revenue, on top of merchant fees."
    ),
    (
        "C12-SIG-002", "marketplace_decay", "shopify_app_store", "Recharge Subscriptions",
        "https://apps.shopify.com/subscription-payments/reviews?ratings%5B%5D=1", "2025-12-01",
        "1 year using app", "1★", "6000_wasted_on_pro_subscription",
        "We opted to pay for the pro subscription vs the much cheaper $99 one so we could get help with installation. 12 months in and a lot of wasted time and money later, we're cancelling the app $6k in the hole having not been able to get it working whatsoever."
    ),
    (
        "C12-SIG-003", "marketplace_decay", "shopify_app_store", "Recharge Subscriptions",
        "https://apps.shopify.com/subscription-payments/reviews?ratings%5B%5D=1", "2025-03-27",
        "Shopify Merchant", "1★", "annual_contract_lock_in_no_exit",
        "We had to lock into an annual agreement that ended up costing a lot of money and there's no way out of it. If you by chance have a bad month or bad year, they will collect and sting you no matter what."
    ),
    (
        "C12-SIG-004", "marketplace_decay", "shopify_app_store", "Recharge Subscriptions",
        "https://apps.shopify.com/subscription-payments/reviews?ratings%5B%5D=1", "2025-02-05",
        "Shopify Merchant", "1★", "contract_refusal_on_incompatibility",
        "I signed a contract with Recharge and came to find out just a couple days later during our first implementation call that the app would not work with my store's existing membership/discount system. I asked them to cancel the contract. They have refused."
    ),
    (
        "C12-SIG-005", "marketplace_decay", "shopify_app_store", "Recharge Subscriptions",
        "https://apps.shopify.com/subscription-payments/reviews?ratings%5B%5D=1", "2026-01-08",
        "6 months using app", "1★", "broken_gift_redemption_revenue_loss",
        "I keep losing money and time responding to customer experience defects in the Recharge experience for gift redemption. Support team is generally lazy, lacking ownership, slow, and unresponsive. My customers are rightly upset they can't redeem their gift subscription."
    ),
    (
        "C12-SIG-006", "marketplace_decay", "shopify_app_store", "Recharge Subscriptions",
        "https://apps.shopify.com/subscription-payments/reviews?ratings%5B%5D=1", "2025-01-25",
        "Shopify Merchant", "1★", "paid_rechargesms_twilio_spreadsheet",
        "I got Recharge primarily for the RechargeSMS capabilities and it has been an atrocious user experience. There is nothing on the onboarding process about needing to be on Twilio before setting up workflows, and you have to fill out a spreadsheet instead of inputting into a website."
    ),
    (
        "C12-SIG-007", "marketplace_decay", "shopify_app_store", "Recharge Subscriptions",
        "https://apps.shopify.com/subscription-payments/reviews?ratings%5B%5D=1", "2026-05-19",
        "1 year using app", "1★", "migrated_recurring_billing_failure",
        "We are a small annual subscription business that migrated to Recharge from another payment provider in September 2025, expecting the platform to handle our recurring billing reliably. Instead, we have experienced the most damaging vendor relationship in our company's history."
    ),
    # --- Cluster 2: Loop & Seal Subscriptions billing/migration & silent renewal failures ---
    (
        "C12-SIG-008", "marketplace_decay", "shopify_app_store", "Loop Subscriptions",
        "https://apps.shopify.com/loop-subscriptions/reviews?ratings%5B%5D=1", "2026-11-16",
        "Shopify Merchant", "1★", "2403_billed_at_399_mo_pre_launch",
        "We've been charged US$2,403.50 for Loop since June, despite never completing our migration from Appstle or going live with Loop. Finding out we'd been paying US$399 per month for a platform we weren't using was a shock."
    ),
    (
        "C12-SIG-009", "marketplace_decay", "shopify_app_store", "Loop Subscriptions",
        "https://apps.shopify.com/loop-subscriptions/reviews?ratings%5B%5D=1", "2025-12-18",
        "4 months using app", "1★", "no_self_serve_plan_cancellation",
        "I tried to cancel my plan for 3 months, they don't let you to do so on their system, you need to send message to their customer support and they still charge me until this day."
    ),
    (
        "C12-SIG-010", "marketplace_decay", "shopify_app_store", "Loop Subscriptions",
        "https://apps.shopify.com/loop-subscriptions/reviews?ratings%5B%5D=1", "2026-04-29",
        "1 month using app", "1★", "slow_support_unresolved_bugs",
        "Super slow replies from support - have to wait 1-2 days to address issues. Also when they get back to you and claim to have resolved the issue nothing actually changed."
    ),
    (
        "C12-SIG-011", "marketplace_decay", "shopify_app_store", "Seal Subscriptions",
        "https://apps.shopify.com/seal-subscriptions/reviews?ratings%5B%5D=1", "2025-07-10",
        "Shopify Merchant", "1★", "address_billing_change_breaks_sub",
        "Be aware that every time a customer moves house and changes their address, or updates the billing details, the subscription will break, without notifying the seller. The link you can send to the customer to update their billing details does not resolve it."
    ),
    (
        "C12-SIG-012", "marketplace_decay", "shopify_app_store", "Seal Subscriptions",
        "https://apps.shopify.com/seal-subscriptions/reviews?ratings%5B%5D=1", "2025-02-09",
        "Shopify Merchant", "1★", "highest_tier_half_subs_fail",
        "This app has been nothing but a headache since day one, even paying for the highest tier. Half of my subscriptions don't go through (customer support blames shopify, shopify blames the app) - the only fix is to cancel and send a new link every month."
    ),
    (
        "C12-SIG-013", "marketplace_decay", "shopify_app_store", "Seal Subscriptions",
        "https://apps.shopify.com/seal-subscriptions/reviews?ratings%5B%5D=1", "2025-02-11",
        "10 months using app", "1★", "unsubscribed_customers_still_billed",
        "The app isn't functioning correctly. When our customers unsubscribe from our plan, they are not actually unsubscribed and continue to be charged the subscription fee every month."
    ),
    # --- Cluster 3: Smile.io order-limit pricing cliff, B2B/POS gaps & coupon exploit ---
    (
        "C12-SIG-014", "marketplace_decay", "shopify_app_store", "Smile.io Loyalty",
        "https://apps.shopify.com/smile-io/reviews?ratings%5B%5D=1", "2025-05-08",
        "Shopify Merchant", "1★", "200_mo_order_threshold_paywall",
        "The pricing and lack of features has gotten out of control. We are unsure how Smile calculates the 500 order threshold, but it is not accurate. Beware of the bait and switch for pricing and features behind paywalls. You'll be paying $200/month shortly."
    ),
    (
        "C12-SIG-015", "marketplace_decay", "shopify_app_store", "Smile.io Loyalty",
        "https://apps.shopify.com/smile-io/reviews?ratings%5B%5D=1", "2026-05-02",
        "3 months using app", "1★", "forced_199_mo_plan_lock_in",
        "Do not use. Zero customer support and once you sign up you will be forced to pay $199/mo FOREVER or Cancel."
    ),
    (
        "C12-SIG-016", "marketplace_decay", "shopify_app_store", "Smile.io Loyalty",
        "https://apps.shopify.com/smile-io/reviews?ratings%5B%5D=1", "2025-09-15",
        "Shopify Merchant", "1★", "12000_leaked_referral_discount_codes",
        "We discovered that more than 12,000 discount codes were created through this app and then published on coupon websites for anyone to use. Nobody ever warned us this was happening. Support didn't even apologize or offer a solution to delete or block these codes."
    ),
    (
        "C12-SIG-017", "marketplace_decay", "shopify_app_store", "Smile.io Loyalty",
        "https://apps.shopify.com/smile-io/reviews?ratings%5B%5D=1", "2025-07-01",
        "10 years using app", "1★", "1200_wasted_broken_shopify_sync",
        "They waited half a year to tell me their integration with Shopify has broken and their hands are tied. Instead of offering to refund $1200 for the months the program hasn't worked-- they wasted my time and embarrassed us to our customers."
    ),
    (
        "C12-SIG-018", "marketplace_decay", "shopify_app_store", "Smile.io Loyalty",
        "https://apps.shopify.com/smile-io/reviews?ratings%5B%5D=1", "2025-10-02",
        "Over 1 year using app", "1★", "b2b_transactions_unsupported",
        "Support is difficult to communicate with. If you have B2B transactions on the same website, don't use this app."
    ),
    (
        "C12-SIG-019", "marketplace_decay", "shopify_app_store", "Smile.io Loyalty",
        "https://apps.shopify.com/smile-io/reviews?ratings%5B%5D=1", "2026-02-03",
        "3 years using app", "1★", "pos_redemption_upgrade_push",
        "Not user friendly both for vendor and customers. Hard to redeem on POS and pushing you to upgrade to higher plans for easier to use features."
    ),
    # --- Cluster 4: Rebuy & Aftersell checkout-breaking scripts & unearned usage fees ---
    (
        "C12-SIG-020", "marketplace_decay", "shopify_app_store", "Rebuy Cart Upsell",
        "https://apps.shopify.com/rebuy/reviews?ratings%5B%5D=1", "2026-06-04",
        "Shopify Merchant", "1★", "rebuy_deploy_broke_store_cart",
        "A deployment made by Rebuy caused a critical issue on our Shopify store which prevented customers from accessing and using the cart. The issue effectively stopped customers from completing purchases and had a significant impact on our trading."
    ),
    (
        "C12-SIG-021", "marketplace_decay", "shopify_app_store", "Rebuy Cart Upsell",
        "https://apps.shopify.com/rebuy/reviews?ratings%5B%5D=1", "2026-03-16",
        "2 months using app", "1★", "2500_unexpected_billing_no_reply",
        "Doesn't respond and charges 2.5k+ usd for no reason."
    ),
    (
        "C12-SIG-022", "marketplace_decay", "shopify_app_store", "Rebuy Cart Upsell",
        "https://apps.shopify.com/rebuy/reviews?ratings%5B%5D=1", "2026-12-23",
        "6 months using app", "1★", "ai_recommendations_nonfunctional",
        "We used Rebuy for about six months on our furniture store. In our experience, the 'AI' recommendations never worked. Six months is more than enough time for an AI tool to collect data and start working, but it didn't. You practically need a master's degree in their app."
    ),
    (
        "C12-SIG-023", "marketplace_decay", "shopify_app_store", "Rebuy Cart Upsell",
        "https://apps.shopify.com/rebuy/reviews?ratings%5B%5D=1", "2026-04-16",
        "15 minutes using app", "1★", "free_plan_forces_3p_adverts",
        "Clearly says 'High converting post-purchase offers' as part of the free plan. Download the app and you can't actually put your OWN offers in the post-purchase journey... they're 3rd party adverts. So misleading."
    ),
    (
        "C12-SIG-024", "marketplace_decay", "shopify_app_store", "Aftersell Post Purchase Upsell",
        "https://apps.shopify.com/aftersell/reviews?ratings%5B%5D=1", "2026-04-03",
        "Shopify Merchant", "1★", "149_mo_auto_tier_jump_less_rev",
        "I was charged $149.99 USD because my store grew, yet Aftersell actually generated less revenue than the previous period. There was no warning about the price increase. They're simply charging more because my store grew, not because they delivered more value."
    ),
    (
        "C12-SIG-025", "marketplace_decay", "shopify_app_store", "Aftersell Post Purchase Upsell",
        "https://apps.shopify.com/aftersell/reviews?ratings%5B%5D=1", "2025-11-29",
        "Shopify Merchant", "1★", "no_apple_shop_google_pay_upsell",
        "Post-purchase upsells don't work with Apple Pay, Shop Pay, or Google Pay. It's unbelievable that an upsell app can't show upsells to customers using the most common payment methods. And AfterSell keeps charging you full price anyway."
    ),
    (
        "C12-SIG-026", "marketplace_decay", "shopify_app_store", "Aftersell Post Purchase Upsell",
        "https://apps.shopify.com/aftersell/reviews?ratings%5B%5D=1", "2026-10-07",
        "Shopify Merchant", "1★", "broke_paypal_checkout_for_week",
        "We installed AfterSell on Sept 25. From that point on, PayPal checkout stopped working in our store: the PayPal window kept loading and then showed an error, on both mobile and desktop. We only found the cause after about one week."
    ),
    (
        "C12-SIG-027", "marketplace_decay", "shopify_app_store", "Aftersell Post Purchase Upsell",
        "https://apps.shopify.com/aftersell/reviews?ratings%5B%5D=1", "2026-11-30",
        "8 months using app", "1★", "usage_fees_with_zero_roi",
        "The app charges usage fees even if it doesn't make you any extra money. I have been paying for this for months and it hasn't generated anything, yet charges you every month."
    ),
    (
        "C12-SIG-028", "switching_backlash", "hacker_news", "Shopify Post-Purchase Upsells / Stripe",
        "https://news.ycombinator.com/item?id=47124945", "2026-02-23",
        "points:0", "comment", "stripe_radar_flags_upsell_charges",
        "Stripe's risk engines (Radar + rules around 'unauthorized payments') will often treat multi-charge post-purchase upsells as suspicious when..."
    ),
    # --- Cluster 5: Shopify Product Options & File Upload slowness & dropped order metadata ---
    (
        "C12-SIG-029", "marketplace_decay", "shopify_app_store", "Infinite Options",
        "https://apps.shopify.com/custom-options/reviews?ratings%5B%5D=1", "2026-02-22",
        "Shopify Merchant", "1★", "storefront_options_fail_to_load",
        "This app constantly doesn't work for our customers. I'm having messages from customers every single day saying there's nowhere to leave a name or pick from the colours etc because the app doesn't load/work."
    ),
    (
        "C12-SIG-030", "marketplace_decay", "shopify_app_store", "Infinite Options",
        "https://apps.shopify.com/custom-options/reviews?ratings%5B%5D=1", "2025-01-24",
        "4 years using app", "1★", "stopped_transferring_order_data",
        "Completely stopped transferring option data to our sales orders so we have to find a new app. Customer service has been unable to help us even though we have shown what is happening. They simply stopped responding to us."
    ),
    (
        "C12-SIG-031", "marketplace_decay", "shopify_app_store", "Infinite Options",
        "https://apps.shopify.com/custom-options/reviews?ratings%5B%5D=1", "2025-02-06",
        "Shopify Merchant", "1★", "no_cart_edit_for_custom_options",
        "I made the costly mistake of trusting this app for my store and had countless option sets which took a long time to set up. 1st off, they lack the functionality to edit your order in the cart which literally every OTHER options app offers."
    ),
    (
        "C12-SIG-032", "marketplace_decay", "shopify_app_store", "SC Product Options (ex-Bold)",
        "https://apps.shopify.com/product-options/reviews?ratings%5B%5D=1", "2025-10-29",
        "2 years using app", "1★", "app_crashing_slow_hurts_sales",
        "APP IS CONSISTENTLY CRASHING. RESPONSES ARE VERY SLOW. IT DOES AFFECT SALES NEGATIVELY AND TODAY THEIR APP IS NOT LOADING AT ALL AND NO ONE IS RESPONDING TO EMAILS, CHATS."
    ),
    (
        "C12-SIG-033", "marketplace_decay", "shopify_app_store", "SC Product Options (ex-Bold)",
        "https://apps.shopify.com/product-options/reviews?ratings%5B%5D=1", "2025-05-09",
        "Shopify Merchant", "1★", "sync_update_corrupted_200_filters",
        "I had about 200 dynamic filters set up that worked fine for years. After doing a shop sync since the update, a bunch of options that were not supposed to be on items were. I had 100s of product listings with multiple option sets showing."
    ),
    (
        "C12-SIG-034", "marketplace_decay", "shopify_app_store", "Upload-Lift Image Upload",
        "https://apps.shopify.com/upload-lift/reviews?ratings%5B%5D=1", "2026-01-23",
        "5 years using app", "1★", "29_plan_billed_50_eur_monthly",
        "cobran importes que no corresponden con la TARIFA (PLAN). PLAN DE 29$ = A 50€ (Y CADA MES ES DIFERENTE). encima que sois caros esto ya es abuso."
    ),
    (
        "C12-SIG-035", "marketplace_decay", "shopify_app_store", "Upload-Lift Image Upload",
        "https://apps.shopify.com/upload-lift/reviews?ratings%5B%5D=1", "2026-05-28",
        "Shopify Merchant", "1★", "chaotic_logic_no_support_reply",
        "I've used the worst app ever. The customer service never responds to my messages. The overall experience is terrible, and the app's logic is completely chaotic."
    ),
    # --- Cluster 6: Dext & Hubdoc Xero connection drops & opaque pricing/OCR ---
    (
        "C12-SIG-036", "marketplace_decay", "xero_app_store", "Dext",
        "https://apps.xero.com/us/app/dext?rating=1", "2025-12-11",
        "3 helpful votes", "1★", "paying_while_xero_sync_broken",
        "The connection of Dext to Xero has not worked for months and each company is blaming the other. We are paying for nothing. Support centres consume a whole day each time. Enough. No one is helping."
    ),
    (
        "C12-SIG-037", "marketplace_decay", "xero_app_store", "Dext",
        "https://apps.xero.com/us/app/dext?rating=1", "2026-08-18",
        "Xero User", "1★", "pricing_hidden_behind_data_auth",
        "No Prices listed that i can see anywhere. Looks like you have to subscribe and give access to your data before knowing the costs."
    ),
    (
        "C12-SIG-038", "marketplace_decay", "xero_app_store", "Hubdoc",
        "https://apps.xero.com/us/app/hubdoc?rating=1", "2026-08-04",
        "4 helpful votes", "1★", "constant_xero_disconnects",
        "The app continues to disconnect from Xero making reconciliations time consuming and frustrating."
    ),
    (
        "C12-SIG-039", "marketplace_decay", "xero_app_store", "Hubdoc",
        "https://apps.xero.com/us/app/hubdoc?rating=1", "2026-06-12",
        "2 helpful votes", "1★", "legacy_ocr_extraction_failures",
        "Basic functionality would be nice. OCR Tech has existed since the 90s yet this is still somehow behind that. It's honestly just so awful."
    ),
    (
        "C12-SIG-040", "marketplace_decay", "xero_app_store", "Hubdoc",
        "https://apps.xero.com/us/app/hubdoc?rating=1", "2026-11-24",
        "Xero User", "1★", "repeated_xero_auth_drops",
        "Constantly disconnects from Xero like other reviews i have the same issue where it disconnects from xero."
    ),
    # --- Cluster 7: Syft, Fathom & Joiin multi-entity consolidation latency, accuracy & pricing ---
    (
        "C12-SIG-041", "marketplace_decay", "xero_app_store", "Syft Analytics",
        "https://apps.xero.com/us/app/syft?rating=1", "2026-04-22",
        "7 helpful votes", "1★", "2x_price_of_comparable_tools",
        "Disappointed with the pricing—it's roughly double that of comparable, high-quality alternatives. That said, the marketing team is doing an excellent job."
    ),
    (
        "C12-SIG-042", "marketplace_decay", "xero_app_store", "Syft Analytics",
        "https://apps.xero.com/us/app/syft?rating=1", "2026-03-05",
        "Multi-year user", "1★", "5_entity_consolidation_timeout",
        "Recently the platform became extremely slow. Processing data takes ages, reports can't be downloaded, and even changing views takes minutes. We only consolidate 5 entities and we're a consulting firm, so transactions are limited."
    ),
    (
        "C12-SIG-043", "marketplace_decay", "xero_app_store", "Syft Analytics",
        "https://apps.xero.com/us/app/syft?rating=1", "2026-10-19",
        "Xero User", "1★", "no_api_or_mcp_manual_uploads",
        "Antiquated. No API and No MCP whats the point! Manual upload of everything!"
    ),
    (
        "C12-SIG-044", "marketplace_decay", "xero_app_store", "Joiin",
        "https://apps.xero.com/us/app/joiin?rating=1", "2025-05-28",
        "1 helpful vote", "1★", "wrong_ar_ap_cash_consolidation",
        "Worst app. AR AP and cash data showing wrong figures, support cant work it out. Have requested a refund! Wasted all my time."
    ),
    (
        "C12-SIG-045", "marketplace_decay", "xero_app_store", "Fathom",
        "https://apps.xero.com/us/app/fathom?rating=1", "2025-03-25",
        "1 helpful vote", "1★", "poor_reporting_modules_no_support",
        "Very bad experience, no consultant available, and reporting modules are very bad."
    ),
    # --- Cluster 8: QuickBooks Online 3x price hikes & SMB ledger displacement ---
    (
        "C12-SIG-046", "switching_backlash", "hacker_news", "QuickBooks Online",
        "https://news.ycombinator.com/item?id=50801316", "2026-12-07",
        "points:0", "comment", "qbo_price_tripled_10_years",
        "Not to mention that the price of Quickbooks Online has tripled in the ~10 years I've used it and it doesn't really do anything significantly better (except useless AI stuff that no one asked for)."
    ),
    (
        "C12-SIG-047", "switching_backlash", "hacker_news", "QuickBooks Online",
        "https://news.ycombinator.com/item?id=48677045", "2026-06-25",
        "points:6", "story", "qbo_renewal_price_hikes_switching",
        "All businesses run on Quickbooks. And so the company keeps massively raising its prices each renewal cycle even though functionally nothing has changed. I am tired of this and looking to move to another provider."
    ),
    (
        "C12-SIG-048", "switching_backlash", "hacker_news", "QuickBooks / Xero",
        "https://news.ycombinator.com/item?id=43420562", "2025-03-20",
        "points:0", "comment", "smb_cant_afford_qbo_tier_jumps",
        "I really hope someone displaces quickbooks... More pricing transparency would be good. A lot of smb, mine included, might not fit in starter, but also can't/won't spend more than we're spending with qb."
    ),
    # --- Cluster 9: HubSpot Starter-to-Pro price cliff & per-seat/addon SaaS tax ---
    (
        "C12-SIG-049", "switching_backlash", "hacker_news", "HubSpot CRM",
        "https://news.ycombinator.com/item?id=48445540", "2026-06-08",
        "points:0", "comment", "hubspot_starter_to_pro_price_cliff",
        "A company spending 50k/m usually implies that this is a decent number of seats, on an enterprise contract. Ex - look at the price jump between starter and professional here..."
    ),
    (
        "C12-SIG-050", "switching_backlash", "hacker_news", "HubSpot CRM",
        "https://news.ycombinator.com/item?id=43274120", "2025-03-05",
        "points:0", "comment", "switched_off_hubspot_insane_cost",
        "You could go for a CRM that offers a unified solution and doesn't charge you for enterprise features. I was using Hubspot as well but made the switch, was getting insanely expensive."
    ),
    (
        "C12-SIG-051", "switching_backlash", "hacker_news", "HubSpot / QuickBooks Stack",
        "https://news.ycombinator.com/item?id=48134198", "2026-05-14",
        "points:0", "comment", "500_mo_addon_tier_gating",
        "Systems like quickbooks, hubspot, payment processors all have tiers where yes on paper they make it easy to properly setup good accounting practices, but you'll spend an additional 500..."
    ),
    (
        "C12-SIG-052", "switching_backlash", "hacker_news", "HubSpot / Salesforce / Jira",
        "https://news.ycombinator.com/item?id=47894330", "2026-04-24",
        "points:0", "comment", "linear_per_seat_saas_tax",
        "Most platforms (like Salesforce, HubSpot, or Jira) charge per-seat. As your company grows, your software costs scale linearly. We call this the 'SaaS Tax'."
    ),
]

out_path = r"c:\Users\vk7mm\Grind\startup-research\discovered-problems\evidence\cycle_12_signals.csv"
with open(out_path, "w", newline="", encoding="utf-8") as f:
    w = csv.writer(f)
    w.writerow([
        "signal_id", "channel", "source_platform", "target_product_or_topic",
        "url", "date", "installs_or_engagement", "rating_or_score",
        "spend_signal", "verbatim_quote"
    ])
    for r in rows:
        # Ensure quote <= 300 chars and no vertexaisearch redirects
        assert "vertexaisearch" not in r[4], f"Banned URL: {r[4]}"
        q = r[9][:295]
        w.writerow(list(r[:9]) + [q])

print(f"Wrote {len(rows)} clean rows to {out_path}")
