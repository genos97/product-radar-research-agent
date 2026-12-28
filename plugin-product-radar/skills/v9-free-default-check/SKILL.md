---
name: v9-free-default-check
description: >-
  Live-inspect at least 3 free alternatives (CapCut, Canva, native platform
  features, and top free web apps) by opening their URLs and recording what
  each actually produces before promoting any wave card or B2B thesis.
---

# V9 Skill: `v9-free-default-check`

1. **Inputs:** Candidate format/job + live `search_web` / `fetch.py` / `obscura`.
2. **Rules:**
   - Check >=3 real alternatives: CapCut & Canva template galleries, native platform features, and top free tools/sites.
   - Actually inspect each URL (save scrubbed text via `fetch.save_verified_text_snapshot`) and record *what it actually produces*.
   - Kill if a free option delivers the *same shareable/business outcome* in under 2 minutes at similar effort and success rate.
3. **Output:** `{"alternatives": [{"name", "url", "price", "what_it_actually_produces", "same_outcome_under_2min", "gap", "inspected_live": true}]}`.
4. **Validate:** `python tools/v9/validate.py free_default_check <output_json> --run-id <run_id>`.
