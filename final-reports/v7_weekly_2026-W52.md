# Product Radar v7 — Weekly Report (2026-W52)

\
> [!IMPORTANT]
> **WHY PREVIOUS VERSIONS (v1–v6) FAILED OR LEAKED & WHAT V7 ENFORCES IN CODE:**
> - **v1–v3 failed:** Generic AI wrappers, tiny micro-patches, and consumer complaint-forwarding apps with 0 WTP.
> - **v4 failed:** Diluted `*_general` catch-all buckets, 5-star praise leaks, `"works fine"` / `\$1.8B` macro-news money FPs, 0 Lane B ranked, 0 Red-Team kills.
> - **v5 failed (`0 RANKED`):** Over-relied on free developer bug trackers (`1.8%` money yield; `'Subscription'` plugin-name FPs).
> - **v6 residual leaks (caught by dossier audit):** (1) `"blocked for one month"` & `₹3` micro-fee FPs in `money_verifier.py`, (2) Play Store HTML changelog snippets in `google_play_in`, (3) HN `"Who wants to be hired?"` cited in Red Team, (4) dev-forum spillover into India UPI, (5) narrow 2-source coverage missing US B2B SaaS & WP 1-star paid buyers.
> - **V7 Code-Enforced Fix:** Context-bound `"for one month"`, `₹1–₹19` micro-fee guard, HTML changelog filter, HN hiring exclusion in Red Team, strict dev-tracker exclusion from commercial buyer verticals, 30+ live-verified Global B2B & India B2B/SMB sources (`app_store_us_b2b_rss`, `wp_1star_reviews`, `shopify_app_reviews`, `google_play_in`, `app_store_in_rss`, `remoteok_jobs`), + **Phase 7 20-Point Validation Playbooks**.

- **Wall-clock duration:** `0.0 min` (budget: `380 min`)
- **Pool Summary:** `RANKED=2` | `PARKED=5` | `KILLED=1`
- **Human Approvals:** `2` | **Validation Outcomes:** `0`
- **Allowed Sources:** `23/38`
- **Calibration:** `waiting for >=10 validation outcomes`

## Harness² Experience Library (`v7/harness_library/sequential/`)
# V6 Harness² Experience Library (sequential/product_discovery)

- `v7_run_401` (COMPOSED_r2): Adopted COMPOSED_r2 modifying ['c2_guardrails.md', 'c6_scripts/query_rewriter.py', 'c8_plugins/purity_hook.py']; added 8 commercial query veins. [Sequential k=2 score 0.4986 -> 0.5786.]
- `v7_run_403` (COMPOSED_r1): Adopted COMPOSED_r1 modifying ['c2_guardrails.md', 'c6_scripts/query_rewriter.py', 'c8_plugins/purity_hook.py']; added 11 commercial query veins. [Sequential k=2 score 0.5832 -> 0.5898.]


## Locked File Hashes (`config/v7_locks.json`)
- `config/v7_objective.yaml`: `731207e285188e5c...`
- `tools/v7/evaluate.py`: `ab66c08f360c35f8...`
- `tools/v7/judge.py`: `05178b326dc2fc4b...`
- `tools/v7/money_verifier.py`: `682a9082fd0a359b...`
- `tools/v7/orchestrator.py`: `70b161869116bbef...`
- `tools/v7/pain_classifier.py`: `025da70b43b89f06...`
- `tools/v7/pii_scan.py`: `673b375643b195cf...`
- `tools/v7/planner.py`: `097d57c8b95b136a...`
- `tools/v7/reaudit.py`: `e0986442772ed365...`
- `tools/v7/relock.py`: `79aa0444725dff97...`
- `tools/v7/scrubber.py`: `fcff2157093a8914...`
- `v7/gold/label_guide_v7.md`: `7a5fc316b299b159...`
