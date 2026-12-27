# V6 Editable Anti-Failure Guardrails

\
> [!IMPORTANT]
> **WHY PREVIOUS VERSIONS (v1–v6) FAILED OR LEAKED & WHAT V7 ENFORCES IN CODE:**
> - **v1–v3 failed:** Generic AI wrappers, tiny micro-patches, and consumer complaint-forwarding apps with 0 WTP.
> - **v4 failed:** Diluted `*_general` catch-all buckets, 5-star praise leaks, `"works fine"` / `\$1.8B` macro-news money FPs, 0 Lane B ranked, 0 Red-Team kills.
> - **v5 failed (`0 RANKED`):** Over-relied on free developer bug trackers (`1.8%` money yield; `'Subscription'` plugin-name FPs).
> - **v6 residual leaks (caught by dossier audit):** (1) `"blocked for one month"` & `₹3` micro-fee FPs in `money_verifier.py`, (2) Play Store HTML changelog snippets in `google_play_in`, (3) HN `"Who wants to be hired?"` cited in Red Team, (4) dev-forum spillover into India UPI, (5) narrow 2-source coverage missing US B2B SaaS & WP 1-star paid buyers.
> - **V7 Code-Enforced Fix:** Context-bound `"for one month"`, `₹1–₹19` micro-fee guard, HTML changelog filter, HN hiring exclusion in Red Team, strict dev-tracker exclusion from commercial buyer verticals, 30+ live-verified Global B2B & India B2B/SMB sources (`app_store_us_b2b_rss`, `wp_1star_reviews`, `shopify_app_reviews`, `google_play_in`, `app_store_in_rss`, `remoteok_jobs`), + **Phase 7 20-Point Validation Playbooks**.

- Reject 4-5 star praise, Show HN promo, /pull/ PRs, macro M&A chatter, and plugin-feature Subscription FPs.
- Enforce strict Lane A vs Lane B India isolation.
- [v7_run_401 R2] Reject bug-tracker-only candidates lacking commercial spend.
- [v7_run_403 R1] Drop HN hiring/job threads (`Who wants to be hired?`, `Who is hiring?`, `| Remote | Full-time |`), Show HN launch promo, Play Store vendor replies, HTML changelog snippets, threat-intel RSS dumps, GitHub ops/screenshot stubs, non-Latin spam, and 4-word placeholder stubs before clustering.
- [v7_run_403 R1] Prioritize candidates with >=3 confirmed commercial-money evidence rows across verified Lane A Shopify/US-B2B/HN spend and Lane B India B2B/SMB/OTA sources; reject zero-spend technical Q&A clusters.
