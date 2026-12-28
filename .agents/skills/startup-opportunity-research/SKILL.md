---
name: startup-opportunity-research
description: >-
  Agent-reasoned Product Radar v9 with Track W wave hunting (W1-W6), Track B
  B2B free-defaults and explicit spend first, compliant intake, live free-default
  checks, real AB/BA pairwise judging, and strict Python snapshot validators.
---

# Product Radar v9 — Agent-Reasoned Opportunity & Wave Discovery

Version: `9.0.0`

In v9, **the Antigravity agent thinks** (using live `search_web`, `fetch.py` snapshots, and structured skills), while **Python (`tools/v9/`) only fetches compliant feeds, scrubs PII, stores snapshots, tracks source health, and validates outputs**.

## Core Commands
- Compliant intake: `python tools/v9/intake.py --mode weekly --run-id v9_run_NNN`
- Validate step output: `python tools/v9/validate.py <step> <output_path> --run-id v9_run_NNN`
- Static code lint: `python tools/v9/validate.py --lint-code`
- Part 8 acceptance: `python tools/v9/validate.py --check-part8 --run-id v9_run_NNN`
- Weekly brief: `python tools/v9/report.py --run-id v9_run_NNN`
