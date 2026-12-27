---
name: v4-cluster-builder
description: Group `on_topic` evidence by sufferer and failed job (not keyword or source), enforce `dedup_key` and max-3-per-`group_key` independence rules, and promote qualifying clusters to `LEAD` candidates.
---

# v4 Cluster & Hypothesis Builder

## Mission
Group `on_topic` evidence by sufferer and failed job (not keyword or source), enforce `dedup_key` and max-3-per-`group_key` independence rules, and promote qualifying clusters to `LEAD` candidates.

## Inputs & Outputs
- **Inputs:** `v4/evidence.jsonl` (`relevance.label == 'on_topic'`), `v4/weak_signals.jsonl`, `v4/lessons.json`.
- **Outputs:** `LEAD` records in `v4/candidates.jsonl` + 3 falsifiable beliefs (`B1`, `B2`, `B3`) in `v4/beliefs.json`, or `v4/weak_signals.jsonl`.
- **Allowed writes:** Only files explicitly assigned to this phase in `runs/run_NNN/` or `v4/` ledgers via `orchestrator.py` staged commits.

## Step-by-Step Procedure
1. Load active lessons tagged `cluster`.
2. Deduplicate rows sharing a `dedup_key` so cross-posts count once.
3. Cap contributions at max 3 posts per `group_key` (thread, listing, or company page) to prevent one thread dominating.
4. Group by who suffers and what job fails.
5. Promote clusters with `>= 5` independent `on_topic` signals from `>= 2` groups to `LEAD` in `v4/candidates.jsonl`.
6. Create initial beliefs `B1` (pain/frequency), `B2` (money/spend), `B3` (cheap reach) with explicit falsifiers in `v4/beliefs.json`.
7. Store smaller clusters (`< 5` signals or `< 2` groups) in `v4/weak_signals.jsonl` for future cycles.

## Must Not
- Never cluster solely by shared tool name when the underlying failed job differs.
- Never count `promo`, `filler`, or `off_topic` rows toward the 5-signal `LEAD` threshold.
- Never invent `who_pays` without separating user from buyer when they differ.

## Done-When Check
- Every qualifying cluster has a `LEAD` record, 3 falsifiable beliefs (`B1`–`B3`), and all smaller clusters are persisted in `weak_signals.jsonl`.

## Worked Example
```json
{
  "cand_id": "CAND-101-01",
  "state": "LEAD",
  "title": "WooCommerce Stripe webhook metadata drop",
  "who_pays": "WooCommerce store owners (>$10k/mo GMV)",
  "independent_signals": 7,
  "distinct_groups": 3
}
```

## Fallback & Lesson Loading
- On startup, filter `v4/lessons.json` for `status == 'active'` matching this agent's tags.
- If any required datum cannot be verified from a scrubbed snapshot, record `UNKNOWN` and the exact query needed to resolve it.
- Keep all outputs strictly free of personal data (no usernames, emails, phone numbers, or IDs) per Rule 3.9.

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
