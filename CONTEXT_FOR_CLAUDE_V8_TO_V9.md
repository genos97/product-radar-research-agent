# Full Context for Claude: Product Radar (V8 to V9)

> **Purpose:** Self-contained technical & product briefing for Claude inside [`genos97/product-radar-research-agent`](https://github.com/genos97/product-radar-research-agent). It documents: (1) what was requested via `PRODUCT_RADAR_V9_PLAN.md` (`claudev9`), (2) every architectural change from **V8 to V9** ([`tools/v9/`](https://github.com/genos97/product-radar-research-agent/tree/main/tools/v9), [`v9/`](https://github.com/genos97/product-radar-research-agent/tree/main/v9), [`config/`](https://github.com/genos97/product-radar-research-agent/tree/main/config), 7 new V9 skills & plugin `9.0.0`), (3) the first live agent-reasoned deep weekly cycle (`v9_run_601`), and (4) honest gaps, verification results, and next questions for Claude.
>
> **Prior Context:** See [`CONTEXT_FOR_CLAUDE_V7_TO_V8_AND_TIMELINE_MAKER.md`](https://github.com/genos97/product-radar-research-agent/blob/main/CONTEXT_FOR_CLAUDE_V7_TO_V8_AND_TIMELINE_MAKER.md) for V7 to V8 and the Celera Timeline Maker code.

---

## 1. What Was Implemented From `PRODUCT_RADAR_V9_PLAN.md`

Claude's V9 plan diagnosed the core flaw in V8: **zero thinking in the loop** — every reasoning step in `tools/v8/` was Python string templates, keyword regexes, hardcoded TAM tables, or tuple sorting (`synthesizer.py`, `extractor.py`, `judge.py`, `market_reality.py`), plus `yt-dlp` scraping in `m8_viral_diy_miner.py`.

V9 **inverts the architecture**:
- **The Antigravity agent itself thinks** (guided by 7 plugin skill files + live `search_web` + real URL inspection).
- **Python (`tools/v9/`) only does deterministic work**: compliant feed fetching, unconditional PII scrubbing/scanning, immutable snapshot storage, source health tracking, strict schema/template/arithmetic validators, and checklist orchestration.

### Preflight Verification ([`audits/v9_preflight_report.md`](https://github.com/genos97/product-radar-research-agent/blob/main/audits/v9_preflight_report.md))
- **All 8 V8 code citations verified verbatim:** `synthesizer.py:54,91,122,154,159,162`, `extractor.py:20-27`, `judge.py:80,103`, `market_reality.py:14`, `m8_viral_diy_miner.py:59-64`.
- **Version Isolation:** `v4/` through `v8/`, `tools/v4/` through `tools/v8/`, and `config/{locks,v5_locks,v6_locks,v7_locks,v8_locks}.json` remain 100% untouched (`LOCKS_OK` across all 6 versions `v4` to `v9`).
- **Compliance Checks:**
  - **YouTube Data API v3:** Replaced `yt-dlp` completely. Google Developer Policies (§III.E.4) cap non-authorized metadata/stats caching at 30 calendar days -> V9 implements `purge_expired_youtube_cache()` and reports `awaiting_owner_key: YOUTUBE_API_KEY` cleanly when unset.
  - **Google Trends RSS:** Verified `trends.google.com/robots.txt` disallows only `/explore?` and `/trends/explore?`. Capped at 1 fetch/day as planner prior only (`0` evidence rows).
  - **Apple App Store Official Top Charts:** Verified HTTP `200` on all 6 feeds (US & IN: overall top-free, Photo & Video `6008`, Entertainment `6016`).
  - **Pairwise Judge Model Family:** Antigravity `invoke_subagent` exposes Gemini tiers only, so V9 runs two separate independent `pro` subagent tasks (`AB` and `BA`) with written evidence-cited reasoning and routes any disagreements to [`human/review_queue/`](https://github.com/genos97/product-radar-research-agent/tree/main/human/review_queue).

---

## 2. Everything Added & Changed in V9

### A. Configs & Human Input Scaffolding
- [`config/v9_settings.yaml`](https://github.com/genos97/product-radar-research-agent/blob/main/config/v9_settings.yaml): Single source of truth for thresholds, banned template phrases, `anti_anchoring_banned_seeds`, Track W/B rules, source-health auto-disable (`2` zero runs), 14-day throttle, and funnel targets (`3% / 20% / 2%`).
- [`config/v9_calendar.yaml`](https://github.com/genos97/product-radar-research-agent/blob/main/config/v9_calendar.yaml): Cited Q1/Q2 2027 dates 30 to 100 days out (Makar Sankranti/Pongal, JEE Main, Republic Day, Super Bowl LXI/Valentine's Day, CBSE Boards, Holi, India FY tax deadline, US IRS tax deadline).
- [`config/v9_locks.json`](https://github.com/genos97/product-radar-research-agent/blob/main/config/v9_locks.json): SHA-256 locks covering 7 core V9 guardrail files (`v9_settings.yaml`, `fetch.py`, `orchestrator.py`, `pii_scan.py`, `relock.py`, `scrubber.py`, `validate.py`).
- [`v9/sources.json`](https://github.com/genos97/product-radar-research-agent/blob/main/v9/sources.json): Compliant source registry + explicit `forbidden_sources` list.
- Human input folders (zero fake ratings or fake funnels): [`human/sightings/`](https://github.com/genos97/product-radar-research-agent/tree/main/human/sightings), [`human/taste/`](https://github.com/genos97/product-radar-research-agent/tree/main/human/taste), [`human/funnel/`](https://github.com/genos97/product-radar-research-agent/tree/main/human/funnel), [`human/review_queue/`](https://github.com/genos97/product-radar-research-agent/tree/main/human/review_queue).

### B. Pure Deterministic Plumbing & Validators ([`tools/v9/`](https://github.com/genos97/product-radar-research-agent/tree/main/tools/v9))
- [`fetch.py`](https://github.com/genos97/product-radar-research-agent/blob/main/tools/v9/fetch.py): `robots.txt` + `>=2.0s` delay + unconditional PII scrubbing + `save_verified_text_snapshot()` writing `v9/snapshots/url_index.json`.
- [`intake.py`](https://github.com/genos97/product-radar-research-agent/blob/main/tools/v9/intake.py): Daily/weekly compliant intake (Apple top charts, YouTube Data API v3 w/ 30-day purge, Trends RSS max 1/day, owner sightings, Track B feeds, source health tracking disabling after 2 consecutive zero-row runs).
- [`validate.py`](https://github.com/genos97/product-radar-research-agent/blob/main/tools/v9/validate.py): Template linter, anti-anchoring check, pairwise cosine cap (`<=0.90`), verbatim quote-in-snapshot check for every `sourced_number`, arithmetic check (`buyer_count * price_anchor`), step validators (`extract`, `free_default_check`, `wave_card`, `thesis`, `redteam`, `pairwise_compare`, `build_kit`, `test_kit`), cumulative `load_all_audits()` (missing audit returns `"pending"`, never `"fail"`), AST `--lint-code`, and `--check-part8`.
- [`scrubber.py`](https://github.com/genos97/product-radar-research-agent/blob/main/tools/v9/scrubber.py), [`pii_scan.py`](https://github.com/genos97/product-radar-research-agent/blob/main/tools/v9/pii_scan.py) (zero shared code; expanded `ALLOW_CONTEXT` for `sha256` hex and Apple App Store `/id` URLs), [`ledger.py`](https://github.com/genos97/product-radar-research-agent/blob/main/tools/v9/ledger.py), [`relock.py`](https://github.com/genos97/product-radar-research-agent/blob/main/tools/v9/relock.py).
- [`orchestrator.py`](https://github.com/genos97/product-radar-research-agent/blob/main/tools/v9/orchestrator.py) (checklist manifest, max 3 retries), [`planner.py`](https://github.com/genos97/product-radar-research-agent/blob/main/tools/v9/planner.py) (14-day test/funnel/taste throttle), [`harness2_engine.py`](https://github.com/genos97/product-radar-research-agent/blob/main/tools/v9/harness2_engine.py) (filters out `seen_claude_verdict: true`), [`funnel_learner.py`](https://github.com/genos97/product-radar-research-agent/blob/main/tools/v9/funnel_learner.py) (correlates gate evidence vs real funnels after 5 tests), [`report.py`](https://github.com/genos97/product-radar-research-agent/blob/main/tools/v9/report.py), [`validate_customizations.py`](https://github.com/genos97/product-radar-research-agent/blob/main/tools/v9/validate_customizations.py).

### C. 7 New V9 Agent Skills & Plugin `9.0.0`
Installed in both [`plugin-product-radar/`](https://github.com/genos97/product-radar-research-agent/tree/main/plugin-product-radar) and [`.agents/skills/`](https://github.com/genos97/product-radar-research-agent/tree/main/.agents/skills):
- `v9-extract`, `v9-free-default-check`, `v9-wave-card`, `v9-thesis`, `v9-redteam`, `v9-pairwise-compare`, `v9-weekly-run`.
- `plugin.json`, `product-radar/SKILL.md`, and `startup-opportunity-research/SKILL.md` upgraded to **`9.0.0`**.

---

## 3. First Live Agent-Reasoned Cycle (`v9_run_601`)

- **Weekly Brief:** [`final-reports/v9_weekly_brief_601.md`](https://github.com/genos97/product-radar-research-agent/blob/main/final-reports/v9_weekly_brief_601.md)
- **Migration Log:** [`audits/v9_migration_log.md`](https://github.com/genos97/product-radar-research-agent/blob/main/audits/v9_migration_log.md)
- **Intake & Source Health:** [`v9/intake/v9_run_601_weekly_intake.json`](https://github.com/genos97/product-radar-research-agent/blob/main/v9/intake/v9_run_601_weekly_intake.json), [`runs/v9_run_601/source_health_report.json`](https://github.com/genos97/product-radar-research-agent/blob/main/runs/v9_run_601/source_health_report.json), [`v9/demand_priors.json`](https://github.com/genos97/product-radar-research-agent/blob/main/v9/demand_priors.json).
  - Live feeds emitting rows: 6 Apple charts (`25` each), `app_store_us_b2b_rss` (`4`), `google_play_in` (`4`), `npm_registry_search` (`5`), `stackexchange_questions` (`5`), `remoteok_jobs` (`5`), `us_federal_register` (`4`). Zero-row warnings (first run, not yet disabled): `owner_sightings`, `shopify_app_reviews`, `github_repos_api`; `youtube_data_api_v3` = `awaiting_owner_key`.
- **Track W Wave Cards ([`v9/waves/v9_run_601_waves.json`](https://github.com/genos97/product-radar-research-agent/blob/main/v9/waves/v9_run_601_waves.json)) + Kits ([`build_kit`](https://github.com/genos97/product-radar-research-agent/blob/main/v9/kits/v9_run_601_build_kit.json), [`test_kit`](https://github.com/genos97/product-radar-research-agent/blob/main/v9/kits/v9_run_601_test_kit.json)):**
  1. **`WAVE-02` (`W3`, Score `0.5646`, 48d to Feb 14, 2027):** Valentine couple newspaper print PDF + interactive opening-envelope mini-site + 9:16 reaction Reel bundle (`YourLovePage` `$6.99` web-only, `GoGirgit` `Rs 699` print, `Canva`, `CapCut` checked live; `5d` Celera build kit & `$7.99 / Rs 299` test kit).
  2. **`WAVE-03` (`W4`, Score `0.5214`, 76d):** Multi-function Indian wedding animated video invite + WhatsApp-ready itinerary PDF pack (`Rs 599` vs `Rs 2,399` InviteMart studio; 5 free/watermarked defaults checked live).
  3. **`WAVE-01` (`W1`, Score `0.3945`, 90d):** Auto-flow 20-slide 3:4 Instagram scrapbook carousel studio (`Postfolio` free 3-slide cap / `EUR 4.99` launch / `EUR 7.99` one-time).
  - **Honestly Killed Live on `G3`:** Fake text-chat video story maker (`chatclip.app` free animated MP4 w/ no watermark in `<2 min`) and Super Bowl LXI squares pool generator.
- **Track B Theses ([`extract`](https://github.com/genos97/product-radar-research-agent/blob/main/v9/extract/v9_run_601_extract.json), [`theses`](https://github.com/genos97/product-radar-research-agent/blob/main/v9/theses/v9_run_601_theses.json), [`redteam`](https://github.com/genos97/product-radar-research-agent/blob/main/v9/redteam/v9_run_601_redteam.json), [`audit/`](https://github.com/genos97/product-radar-research-agent/tree/main/v9/audit)):**
  1. **`V9-THESIS-v9_run_601-001` (`NARROWED`):** Shopify post-migration double-billing & external card-spend auditor for multi-store agencies (`4,243` Partner Directory agencies × `$108/yr` = `$458,244/yr`; free `Watchdog: App Spend Audit` + `$9/invoice` `AppTrim` narrowed it to multi-store agency QA).
  2. **`V9-THESIS-v9_run_601-002` (`NARROWED`):** PDF/UA preflight & HTML-vs-tag triage (`90,837` US local governments × `$400/yr` CommonLook Office = `$36,334,800/yr` statutory cap; live Federal Register IFR Apr 20, 2026 extended DOJ ADA Title II deadlines to Apr 26, 2027 / Apr 26, 2028; free `PDFix Lite`, `veraPDF`, `axes4`).
- **Independent Pairwise Judging ([`AB`](https://github.com/genos97/product-radar-research-agent/blob/main/v9/judge/v9_run_601_ab.json) vs [`BA`](https://github.com/genos97/product-radar-research-agent/blob/main/v9/judge/v9_run_601_ba.json), [`summary`](https://github.com/genos97/product-radar-research-agent/blob/main/runs/v9_run_601/pairwise_summary.json)):**
  - **Real `order_swap_consistency = 0.90` (`9/10` consistent)** across 2 separate `pro` subagents with written evidence-cited reasoning (`min_reason >= 820` chars).
  - Top 2 agreed in both orders: `#1 WAVE-02` (`4-0`), `#2 WAVE-03` (`3-1`), `#5 V9-THESIS-v9_run_601-002` (`0-4`).
  - 1 disagreement (`WAVE-01` vs `V9-THESIS-v9_run_601-001`) routed automatically to [`human/review_queue/v9_run_601_disagreements.json`](https://github.com/genos97/product-radar-research-agent/blob/main/human/review_queue/v9_run_601_disagreements.json).

---

## 4. Verification Gates Passed & Honest Open Items
- `validate.py --lint-code`: `V9_CODE_LINT_OK`
- `validate.py --check-part8 --run-id v9_run_601`: `automated_tests_1_to_3_pass: true`, `errors: []`
- `validate_customizations.py`: `ALL_CUSTOMIZATIONS_VALID (55 files checked)`
- `relock.py --verify`: `LOCKS_OK` across all 6 versions (`v4`, `v5`, `v6`, `v7`, `v8`, `v9`)
- `pii_scan.py`: `0` findings across `v9/` (`113` files), `runs/v9_run_601`, `final-reports/v9_weekly_brief_601.md`, `audits/v9_*`, `config/v9_*`, `human/review_queue`
- **Owner-Side Items Still Pending (Honestly Open):**
  1. Owner taste ratings in `human/taste/2026-W52.yaml` (`seen_claude_verdict: false`), plus blind scoring [`final-reports/v8_vs_v7_blind_comparison.md`](https://github.com/genos97/product-radar-research-agent/blob/main/final-reports/v8_vs_v7_blind_comparison.md).
  2. Owner spot-check of 2 free-default URLs (`https://www.yourlovepage.com/`, `https://www.canva.com/create/newsletters/`).
  3. Optional `YOUTUBE_API_KEY` env var to activate official YouTube Data API v3 intake.
  4. First measured 7-day test funnel recorded in `human/funnel/<test_id>.json`.

### Questions for Claude
1. Review `WAVE-02` (Valentine 3-in-1 bundle), `WAVE-03` (multi-function Indian wedding invite pack), and `WAVE-01` (20-slide IG scrapbook carousel) — which single 5 to 7 day test would you launch first before Feb 14, 2027, and what price/paywall would you test?
2. Audit `tools/v9/validate.py` and the 7 `v9-*` skills — are there any remaining loopholes where a future run could slip templates, weak free-default checks, or inflated sizing past the validator?
3. Should we drop `shopify_app_reviews` / `github_repos_api` unauthenticated scraping if they return 0 rows on the next run, or swap in a more reliable compliant source?
