# Product Radar v9 — Preflight Verification Report

> **Date:** `2026-12-28` | **Base Workspace:** `c:\Users\vk7mm\Grind\startup-research`

## 1. Code Citations Verified (`V8 -> V9` Audit)
All 8 code-level findings from `PRODUCT_RADAR_V9_PLAN.md` were verified verbatim on disk:
1. `tools/v8/synthesizer.py:54`: Hard-codes `1200000` buyers x `$12` (`"saas", "consumer_viral_freemium", 1200000, 12`).
2. `tools/v8/synthesizer.py:91,122,154,159,162`: Builds f-string template titles (`"Cross-Sector {obj} Automation & Proof Engine"`), `"Automate {title} without manual scripts or expensive consultants."`, and `"Focused 8-week MVP solving {title} with <3-min self-serve onboarding."`.
3. `tools/v8/extractor.py:20-27`: Assigns `buyer_role` via keyword regexes (`"video"` -> `creator_prosumer`, `"api"` -> `software_builder`).
4. `tools/v8/judge.py:80`: Defaults missing entries in `runs/<run_id>/f8_audits.json` to `{"verdict": "fail"}` instead of reading cumulative `v8/audit/*.json`.
5. `tools/v8/judge.py:103`: Deterministic Python tuple comparison (`"A" if ka > kb else "B"`) guaranteeing `1.0` swap consistency without LLM semantic judging.
6. `tools/v8/market_reality.py:14`: `CAPCUT_KILL_PAT` regex matches evidence text rather than live-checking CapCut/Canva templates.
7. `tools/v8/miners/m8_viral_diy_miner.py:59-64`: Invokes `yt-dlp --flat-playlist --dump-json ytsearch...` for YouTube searches.

## 2. Version Isolation Policy
- `v4/`, `v5/`, `v6/`, `v7/`, `v8/` and `tools/v4/` through `tools/v8/` plus `config/{locks,v5_locks,v6_locks,v7_locks,v8_locks}.json` remain 100% untouched (`LOCKS_OK`).
- V9 lives strictly in `tools/v9/`, `v9/`, `config/v9_*`, `runs/v9_*`, `final-reports/v9_*`, `audits/v9_*`, and `human/{sightings,taste,funnel,review_queue}/`.

## 3. External API & Terms Verification
- **YouTube Data API v3 (`YOUTUBE_API_KEY` currently unset):** Under Google *YouTube API Services Developer Policies* (§III.E.4), non-authorized public metadata/statistics cannot be stored or cached longer than 30 calendar days without live refresh or deletion (`videoId` keys may be retained). V9 `tools/v9/intake.py` enforces 30-day TTL purge, reports `awaiting_owner_key: YOUTUBE_API_KEY` when unset, and **never invokes `yt-dlp`**.
- **Google Trends RSS (`https://trends.google.com/trending/rss`):** `https://trends.google.com/robots.txt` disallows only `/explore?` and `/trends/explore?`. Governed by Google general Terms of Service -> capped at max 1 fetch/day as planner prior only (`0` evidence rows).
- **Apple App Store Official Top Charts (Live HTTP `200` Verified):**
  - `https://rss.applemarketingtools.com/api/v2/us/apps/top-free/25/apps.json` (`200`)
  - `https://rss.applemarketingtools.com/api/v2/in/apps/top-free/25/apps.json` (`200`)
  - `https://itunes.apple.com/us/rss/topfreeapplications/limit=25/genre=6008/json` (`200`, Photo & Video)
  - `https://itunes.apple.com/in/rss/topfreeapplications/limit=25/genre=6008/json` (`200`, India Photo & Video)
  - `https://itunes.apple.com/us/rss/topfreeapplications/limit=25/genre=6016/json` (`200`, Entertainment)
  - `https://itunes.apple.com/in/rss/topfreeapplications/limit=25/genre=6016/json` (`200`, India Entertainment)
- **Pairwise Judge Model Family:** Antigravity `invoke_subagent` exposes Gemini tiers only (no native non-Gemini model family). V9 runs two separate independent `pro` subagent tasks (`AB` and `BA`) with written evidence-cited reasoning, computes real order-swap consistency, and routes any disagreements to `human/review_queue/`.
