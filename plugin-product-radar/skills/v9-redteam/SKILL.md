---
name: v9-redteam
description: >-
  Adversarial Red Team using live web search to find >=2 counter-evidence URLs
  per surviving wave card or B2B thesis and issue concrete KILL, NARROW, or
  PASS verdicts.
---

# V9 Skill: `v9-redteam`

1. **Inputs:** Validated `v9/waves/<run_id>_waves.json` and `v9/theses/<run_id>_theses.json`.
2. **Rules:**
   - Run live `search_web` queries trying to disprove each survivor (free incumbents, platform native roadmap, legal/likeness/privacy traps, low WTP).
   - Store scrubbed counter-evidence pages via `fetch.save_verified_text_snapshot` and cite `>=2` `counter_evidence_urls` per item.
3. **Output:** `v9/redteam/<run_id>_redteam.json` (`{"reviews": [{"item_id", "verdict", "upheld_p0", "counter_evidence_urls", "strongest_kill_argument"}]}`).
4. **Validate:** `python tools/v9/validate.py redteam <output_json> --run-id <run_id>`.
