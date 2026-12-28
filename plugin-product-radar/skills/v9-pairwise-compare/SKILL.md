---
name: v9-pairwise-compare
description: >-
  Run two independent order-swapped (AB and BA) pairwise evaluations with
  written evidence-cited reasoning and route any disagreements to
  human/review_queue.
---

# V9 Skill: `v9-pairwise-compare`

1. **Rules:**
   - Pass AB and Pass BA MUST run as two separate independent subagent tasks.
   - Every comparison must include a written evidence-cited `reason` (`>=20` chars); numeric tuple sorting is forbidden.
   - Validator computes real `order_swap_consistency` and writes disagreements to `human/review_queue/<run_id>_disagreements.json`.
2. **Output:** `{"comparisons": [{"item_a", "item_b", "winner_id", "reason"}]}`.
3. **Validate:** `python tools/v9/validate.py pairwise_compare <ab_json> --extra-path <ba_json> --run-id <run_id>`.
