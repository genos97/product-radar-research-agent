---
name: v9-wave-card
description: >-
  Discover 30-100 day consumer and creator waves across patterns W1-W6, run
  live G1-G6 gates and >=3 free-default checks, and produce top 3 wave cards
  plus 7-day Celera build and test kits.
---

# V9 Skill: `v9-wave-card`

1. **Inputs:** `config/v9_settings.yaml`, `config/v9_calendar.yaml`, `v9/intake/<run_id>_weekly_intake.json`, `v9/demand_priors.json` (prior only).
2. **Patterns (`W1`–`W6`):** `W1` Your stuff -> story you'd post; `W2` Format remix; `W3` Calendar moments (30–100d out); `W4` Creator shortcuts; `W5` Status artifacts; `W6` Fiddly new platform feature.
3. **Strict Rules:**
   - Anti-anchoring: NEVER touch banned seeds (`google maps timeline`, `timeline.json`, `map reel`, `location history map`).
   - Every `rising` and `price_anchor` number MUST be `{value, unit, source_url, quote, retrieved_at}` verified in `v9/snapshots/`.
   - Run `G1 Rising` -> `G2 Friction (>=15m, >=2 tutorial URLs)` -> `G3 Free default (>=3 URLs + actual output)` -> `G4 Share loop` -> `G5 Payment trigger` -> `G6 Buildable (Celera stack <=7 days)`.
   - Zero banned template phrases; pairwise format cosine <=0.90.
4. **Output:** `v9/waves/<run_id>_waves.json`, `v9/kits/<run_id>_build_kit.json`, `v9/kits/<run_id>_test_kit.json`.
5. **Validate:** `python tools/v9/validate.py wave_card ...`, `build_kit`, and `test_kit`.
