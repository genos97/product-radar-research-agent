---
name: product-radar
description: >-
  Agent-reasoned Product Radar v9 with Track W wave hunting (W1-W6), Track B
  B2B free-defaults and explicit spend first, compliant intake, live free-default
  checks, real AB/BA pairwise judging, and strict Python snapshot validators.
---

# Product Radar v9 — Agent-Reasoned Opportunity & Wave Discovery

Version: `9.0.0`

In v9, **the Antigravity agent thinks** (using live `search_web`, `fetch.py` snapshots, and structured skills), while **Python (`tools/v9/`) only fetches compliant feeds, scrubs PII, stores snapshots, tracks source health, and validates outputs**.

## Skills
- `v9-extract` — Coherent single-buyer, single-job signal extraction
- `v9-free-default-check` — Live inspection of >=3 free defaults & actual outputs
- `v9-wave-card` — Track W (W1–W6) 30–100 day wave cards + G1–G6 + 7-day build/test kits
- `v9-thesis` — Track B B2B thesis (free defaults -> explicit spend -> cited size -> synthesis)
- `v9-redteam` — Adversarial live-search counter-evidence critic
- `v9-pairwise-compare` — Independent AB & BA reasoning with human review queue
- `v9-weekly-run` — End-to-end weekly deep cycle checklist

## Core Commands
- Compliant intake: `python tools/v9/intake.py --mode weekly --run-id v9_run_NNN`
- Validate step output: `python tools/v9/validate.py <step> <output_path> --run-id v9_run_NNN`
- Static code lint: `python tools/v9/validate.py --lint-code`
- Part 8 acceptance: `python tools/v9/validate.py --check-part8 --run-id v9_run_NNN`
- Weekly brief: `python tools/v9/report.py --run-id v9_run_NNN`
