---
name: v9-extract
description: >-
  Extract coherent single-buyer, single-job signals from scrubbed intake snapshots
  with verified quotes, explicit money_type classification, and strict separation
  between need workarounds and real buyer spend.
---

# V9 Skill: `v9-extract`

1. **Inputs:** `v9/intake/<run_id>_weekly_intake.json` and `v9/snapshots/`.
2. **Rules:**
   - Assign `buyer_role` and `job` by reading the actual text (never keyword regexes).
   - Every `quote` must appear verbatim in a `v9/snapshots/` file indexed in `v9/snapshots/url_index.json` (save live-searched pages via `fetch.save_verified_text_snapshot`).
   - `money_type` is `pays_tool`, `pays_person`, or `loses_money` ONLY when *this buyer* pays or loses money, with `basis_quote`. Self-built scripts/workarounds are `is_workaround: true` (`need_signal`), NOT money.
3. **Output:** `{"signals": [{"id", "source_url", "snapshot_sha256", "buyer_role", "job", "quote", "money_type", "basis_quote", "need_signal", "is_workaround"}]}`.
4. **Validate:** `python tools/v9/validate.py extract <output_json> --run-id <run_id>` (fix & retry up to 3x).
