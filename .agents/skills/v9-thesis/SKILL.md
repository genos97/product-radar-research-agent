---
name: v9-thesis
description: >-
  Build coherent Track B B2B theses in strict order: single-buyer single-job
  candidates, live free-default elimination first, >=2 explicit spend quotes,
  cited bottom-up size, and synthesis only on survivors.
---

# V9 Skill: `v9-thesis`

1. **Order of Operations (Enforced):**
   1. Coherent candidate problems (one `buyer_role`, one `job`, drop unrelated domain rows).
   2. Free-default elimination FIRST (`>=3` native/free URLs & actual outputs).
   3. Explicit spend (`>=2` verified `basis_quote` where *this buyer* pays/loses money; workarounds never count as money).
   4. Bottom-up size (`buyer_count * price_anchor` from cited snapshots, or `"UNKNOWN"` which blocks `RANKED`).
   5. Synthesis only on survivors.
2. **Output:** `v9/theses/<run_id>_theses.json`.
3. **Validate:** `python tools/v9/validate.py thesis <output_json> --run-id <run_id>`.
