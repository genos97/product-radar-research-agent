---
name: v9-weekly-run
description: >-
  Orchestrate the complete weekly deep Product Radar v9 cycle: compliant
  intake, Track W waves + kits, Track B theses + Red Team, independent AB/BA
  judging, weekly brief, and Part 8 verification.
---

# V9 Skill: `v9-weekly-run`

1. Run `python tools/v9/intake.py --mode weekly --run-id <run_id>`.
2. Run Track W agent (`v9-wave-card` + `v9-free-default-check`) -> validate `wave_card`, `build_kit`, `test_kit`.
3. Run Track B agent (`v9-extract` + `v9-free-default-check` + `v9-thesis` + `v9-redteam`) -> validate `thesis` & `redteam`.
4. Run TWO independent `pro` pairwise judge tasks (`v9-pairwise-compare` AB & BA) -> validate `pairwise_compare`.
5. Run `python tools/v9/report.py --run-id <run_id>`, `python tools/v9/validate.py --lint-code`, and `python tools/v9/validate.py --check-part8 --run-id <run_id>`.
