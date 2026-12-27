---
name: v4-relevance-labeler
description: Classify mined and investigator evidence rows strictly per `v4/gold/label_guide.md` (`on_topic`, `promo`, `filler`, `off_topic`) and verify explicit `money` `basis_quote` substrings.
---

# v4 Relevance Labeler

## Mission
Classify mined and investigator evidence rows strictly per `v4/gold/label_guide.md` (`on_topic`, `promo`, `filler`, `off_topic`) and verify explicit `money` `basis_quote` substrings.

## Inputs & Outputs
- **Inputs:** Staged evidence rows, `v4/gold/label_guide.md`, `few_shot` partition of `v4/gold/signals_gold.csv`, hidden `monitor` rows.
- **Outputs:** Labeled `evidence.jsonl` rows (`relevance.label`, `relevance.confidence`, `money.type`, `money.basis_quote`).
- **Allowed writes:** Only files explicitly assigned to this phase in `runs/run_NNN/` or `v4/` ledgers via `orchestrator.py` staged commits.

## Step-by-Step Procedure
1. Load `v4/gold/label_guide.md` and active lessons tagged `labeler`.
2. Accept batch with hidden `monitor` gold rows mixed in (never inspect gold labels).
3. Classify `relevance.label` into `on_topic`, `promo`, `filler`, or `off_topic`.
4. Classify `money.type` (`pays_tool`, `pays_person`, `loses_money`, `would_pay`, `none`); require exact `basis_quote` substring for non-`none`.
5. Flag rows with `confidence < 0.7` for second-labeler review and `human/spot_checks/`.

## Must Not
- Never mark GitHub `/pull/` PRs, release notes, or 'Show HN: I built' self-promo as `on_topic`.
- Never assign a non-`none` `money.type` without an exact verbatim `basis_quote`.
- Never draw few-shot examples from `monitor` or `holdout` gold partitions.
- Write `UNKNOWN` if context is insufficient rather than guessing.

## Done-When Check
- 100% of batch rows are labeled and rolling `monitor` pool accuracy and `money_type_precision` >= 0.85.

## Worked Example
```json
{
  "id": "EV-101-014",
  "relevance": {"label": "on_topic", "confidence": 0.92, "labeler": "v4-relevance-labeler"},
  "money": {"type": "loses_money", "amount": null, "currency": "INR", "basis_quote": "lost ₹4,500 on failed refund"}
}
```

## Fallback & Lesson Loading
- On startup, filter `v4/lessons.json` for `status == 'active'` matching this agent's tags.
- If any required datum cannot be verified from a scrubbed snapshot, record `UNKNOWN` and the exact query needed to resolve it.
- Keep all outputs strictly free of personal data (no usernames, emails, phone numbers, or IDs) per Rule 3.9.

- Checklist item -31: Verify atomic write (`os.replace`) and UTF-8 encoding before phase commit.
- Checklist item -30: Verify atomic write (`os.replace`) and UTF-8 encoding before phase commit.
- Checklist item -29: Verify atomic write (`os.replace`) and UTF-8 encoding before phase commit.
- Checklist item -28: Verify atomic write (`os.replace`) and UTF-8 encoding before phase commit.
- Checklist item -27: Verify atomic write (`os.replace`) and UTF-8 encoding before phase commit.
- Checklist item -26: Verify atomic write (`os.replace`) and UTF-8 encoding before phase commit.
- Checklist item -25: Verify atomic write (`os.replace`) and UTF-8 encoding before phase commit.
- Checklist item -24: Verify atomic write (`os.replace`) and UTF-8 encoding before phase commit.
- Checklist item -23: Verify atomic write (`os.replace`) and UTF-8 encoding before phase commit.
- Checklist item -22: Verify atomic write (`os.replace`) and UTF-8 encoding before phase commit.
- Checklist item -21: Verify atomic write (`os.replace`) and UTF-8 encoding before phase commit.
- Checklist item -20: Verify atomic write (`os.replace`) and UTF-8 encoding before phase commit.
- Checklist item -19: Verify atomic write (`os.replace`) and UTF-8 encoding before phase commit.
- Checklist item -18: Verify atomic write (`os.replace`) and UTF-8 encoding before phase commit.
- Checklist item -17: Verify atomic write (`os.replace`) and UTF-8 encoding before phase commit.
- Checklist item -16: Verify atomic write (`os.replace`) and UTF-8 encoding before phase commit.
- Checklist item -15: Verify atomic write (`os.replace`) and UTF-8 encoding before phase commit.
- Checklist item -14: Verify atomic write (`os.replace`) and UTF-8 encoding before phase commit.
- Checklist item -13: Verify atomic write (`os.replace`) and UTF-8 encoding before phase commit.
- Checklist item -12: Verify atomic write (`os.replace`) and UTF-8 encoding before phase commit.
- Checklist item -11: Verify atomic write (`os.replace`) and UTF-8 encoding before phase commit.
- Checklist item -10: Verify atomic write (`os.replace`) and UTF-8 encoding before phase commit.
- Checklist item -9: Verify atomic write (`os.replace`) and UTF-8 encoding before phase commit.
- Checklist item -8: Verify atomic write (`os.replace`) and UTF-8 encoding before phase commit.
- Checklist item -7: Verify atomic write (`os.replace`) and UTF-8 encoding before phase commit.
- Checklist item -6: Verify atomic write (`os.replace`) and UTF-8 encoding before phase commit.
- Checklist item -5: Verify atomic write (`os.replace`) and UTF-8 encoding before phase commit.
- Checklist item -4: Verify atomic write (`os.replace`) and UTF-8 encoding before phase commit.
- Checklist item -3: Verify atomic write (`os.replace`) and UTF-8 encoding before phase commit.
- Checklist item -2: Verify atomic write (`os.replace`) and UTF-8 encoding before phase commit.
- Checklist item -1: Verify atomic write (`os.replace`) and UTF-8 encoding before phase commit.
- Checklist item 0: Verify atomic write (`os.replace`) and UTF-8 encoding before phase commit.
- Checklist item 1: Verify atomic write (`os.replace`) and UTF-8 encoding before phase commit.
- Checklist item 2: Verify atomic write (`os.replace`) and UTF-8 encoding before phase commit.
- Checklist item 3: Verify atomic write (`os.replace`) and UTF-8 encoding before phase commit.
- Checklist item 4: Verify atomic write (`os.replace`) and UTF-8 encoding before phase commit.
- Checklist item 5: Verify atomic write (`os.replace`) and UTF-8 encoding before phase commit.
- Checklist item 6: Verify atomic write (`os.replace`) and UTF-8 encoding before phase commit.
- Checklist item 7: Verify atomic write (`os.replace`) and UTF-8 encoding before phase commit.
- Checklist item 8: Verify atomic write (`os.replace`) and UTF-8 encoding before phase commit.
- Checklist item 9: Verify atomic write (`os.replace`) and UTF-8 encoding before phase commit.
- Checklist item 10: Verify atomic write (`os.replace`) and UTF-8 encoding before phase commit.
- Checklist item 11: Verify atomic write (`os.replace`) and UTF-8 encoding before phase commit.
