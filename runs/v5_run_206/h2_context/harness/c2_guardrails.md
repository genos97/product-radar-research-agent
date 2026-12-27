# Editable Anti-Noise Guardrails
- Reject 4-5 star praise, Show HN self-promo, /pull/ PRs, /releases/tag/ URLs, and macro M&A/valuation chatter.
- Match /pull/ and /releases/tag/ against the URL only, never against inline release links inside bug reports.
- Enforce strict lane isolation across Lane A (Indie B2B), Lane B (India Consumer/SMB), and Lane C (Exploration).
- [v5_run_205] Drop hiring/freelancer thread comments ("Who wants to be hired", "Who is hiring", "Freelancer? Seeking freelancer", "SEEKING WORK |").
- [v5_run_205] Drop WP Engine/Automattic/Mullenweg corporate legal drama unless paired with explicit buyer spend, migration, or outage pain.
- [v5_run_205] Drop automated PHP compatibility scan reports, AI handoff briefs/planning specs ("part of #N. plan features"), and React UI homework snippets matching invoice variable names.
- [v5_run_205] Drop consumer ad-bloat/rate-prompt complaints, emoji-only or non-English-dominant reviews, duplicate "X: X" stubs, and short (<35 char) reviews lacking hard pain or money terms.
- [v5_run_205] Safety override: preserve rows containing explicit buyer-money, spend, refund-delay, auto-debit, chargeback, penalty, or CA/bookkeeper hiring signals unless blocked by hard structural exclusions (PR URL, promo, hiring thread, or macro news).
- [v5_run_205] Prevent false-positive spend hits: never treat plugin feature names ("WooCommerce Subscriptions", "Razorpay Subscriptions", "for WooCommerce") or benign phrases ("works fine") as buyer spend.
