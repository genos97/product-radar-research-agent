# Product Radar Research Agent (V1 to V8) + Celera Timeline Maker

> **Start Here for Full Context (for Claude / Reviewers):** Read [`CONTEXT_FOR_CLAUDE_V7_TO_V8_AND_TIMELINE_MAKER.md`](./CONTEXT_FOR_CLAUDE_V7_TO_V8_AND_TIMELINE_MAKER.md) first.

## Key Files & Benchmarks (V7 to V8)
- `CONTEXT_FOR_CLAUDE_V7_TO_V8_AND_TIMELINE_MAKER.md` — Full story of the user's pivot prompt, Timeline Maker build, V7 -> V8 changes, live V8 results, and remaining gaps for V8.1.
- `final-reports/v8_progress_benchmark.md` — Side-by-side live metric comparison (`v8_run_501`..`503` vs V7 `v7_run_404`) + live `search_web` 5-Gate & free-default reality audits.
- `final-reports/v8_vs_v7_blind_comparison.md` — 10 unlabelled randomized Candidate A vs Candidate B pairs (stripped of version/ID labels) for blind quality scoring (`runs/v8_run_503/blind_key.json` holds the answer key).
- `final-reports/v8_thesis_inventory.md` & `.csv` — Living V8 thesis inventory (`RANKED`, `STAIR-STEP`, `PARKED`, `KILLED`).
- `audits/v8_step0_report.md` & `audits/v8_migration_log.md` — V8 Step 0 forensic check (`65%` stranded V7 money quotes) + migration history.
- `PRODUCT_RADAR_V1_TO_V7_ARCHITECTURE.md` — Historical v1–v7 architecture guide.

## Repository Layout
- `tools/` (`v4/`, `v5/`, `v6/`, `v7/`, `v8/`): Orchestrators, multi-mode miners (`M1`, `M3`, `M4`, `M5`, `M7`, `M8`), open SVD clustering, T1–T12 + 5-Gate Freemium Critic, blind Red Team, judge, Harness² `ANSWER_FREE_SELECT`.
- `v4/` .. `v8/`, `config/`, `audits/`, `runs/`, `final-reports/`: Immutable versioned states, ledgers, snapshots, audits, and lockfiles (`LOCKS_OK`).
- `timeline-maker/`:
  - `timeline-maker/celera-web-studio/` (`account-web/` + `supabase/`): Live `account.celera.cc/timeline` browser MP4 studio (local JSON parsing, WebCodecs `mp4-muxer`, Razorpay free-trial + Pro gate, and `/ops-studio-7x9k` real-vs-test analytics).
  - `timeline-maker/timeline-reel-2026/`: HyperFrames + Esri dark-map 32s `1080x1920` reference reel pipeline & SFX.
  - `timeline-maker/celera-timeline-ad/`: Silent captioned promo reel + global multi-continent demo script.
- `.agents/` & `plugin-product-radar/`: Upgraded V8.0.0 workspace skill (`startup-opportunity-research`), global Antigravity plugin (`product-radar`), and agent definitions.
- `vendor-refs/`: Reference repos (`harness2`, `last30days-skill`, `Agent-Reach`, `autoresearch`, `autocontext`, `pm-skills`, `marketingskills`).
