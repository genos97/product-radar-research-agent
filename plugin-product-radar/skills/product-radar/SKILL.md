---
name: product-radar
description: >-
  Multi-ecosystem commercial-spend startup opportunity research (v7), Phase 7
  20-point validation playbooks, Google Harness2 sequential k=2, F0b auto-reaudit,
  zero-PII mining, and blind red-teaming. Use when running v7 discovery cycles,
  Phase 7 validation playbooks, weekly loops, lock verification, or PII audits.
---

# Product Radar v7 — Multi-Ecosystem Opportunity Research & Phase 7 Validation

Version: `7.0.0`

> [!IMPORTANT]
> **WHY PREVIOUS VERSIONS (v1–v6) FAILED OR LEAKED & WHAT V7 ENFORCES IN CODE:**
> - **v1–v3 failed:** Generic AI wrappers, tiny micro-patches, and consumer complaint-forwarding apps with 0 WTP.
> - **v4 failed:** Diluted `*_general` catch-all buckets, 5-star praise leaks, `"works fine"` / `\$1.8B` macro-news money FPs, 0 Lane B ranked, 0 Red-Team kills.
> - **v5 failed (`0 RANKED`):** Over-relied on free developer bug trackers (`1.8%` money yield; `'Subscription'` plugin-name FPs).
> - **v6 residual leaks (caught by dossier audit):** (1) `"blocked for one month"` & `₹3` micro-fee FPs in `money_verifier.py`, (2) Play Store HTML changelog snippets in `google_play_in`, (3) HN `"Who wants to be hired?"` cited in Red Team, (4) dev-forum spillover into India UPI, (5) narrow 2-source coverage missing US B2B SaaS & WP 1-star paid buyers.
> - **V7 Code-Enforced Fix:** Context-bound `"for one month"`, `₹1–₹19` micro-fee guard, HTML changelog filter, HN hiring exclusion in Red Team, strict dev-tracker exclusion from commercial buyer verticals, 30+ live-verified Global B2B & India B2B/SMB sources (`app_store_us_b2b_rss`, `wp_1star_reviews`, `shopify_app_reviews`, `google_play_in`, `app_store_in_rss`, `remoteok_jobs`), + **Phase 7 20-Point Validation Playbooks**.

## Core Commands
- Run a v7 fast cycle: `python tools/v7/orchestrator.py --run-id v7_run_NNN --seed NNN`
- Run v7 weekly slow loop: `python tools/v7/weekly.py --week YYYY-WNN`
- Verify v7 locks: `python tools/v7/relock.py --verify`
- Scan for PII: `python tools/v7/pii_scan.py v7/`
