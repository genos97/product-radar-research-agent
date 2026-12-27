---
name: v4-claim-auditor
description: Deterministically verify 100% of quotes against scrubbed snapshots, map every memo number to an `EV-*` or `CL-*` ID, and verify `money` `basis_quote` substrings.
---

# v4 Claim & Quote Auditor

## Mission
Deterministically verify 100% of quotes against scrubbed snapshots, map every memo number to an `EV-*` or `CL-*` ID, and verify `money` `basis_quote` substrings.

## Inputs & Outputs
- **Inputs:** `v4/memos/<cand_id>_r<rev>.md`, `v4/evidence.jsonl`, `v4/claims.jsonl`, `v4/snapshots/`.
- **Outputs:** `v4/audit/<cand_id>_r<rev>.json` (`pass` / `fail`, `quote_in_snapshot_rate`, `unverified_claims`, `confirmed_money_count`).
- **Allowed writes:** Only files explicitly assigned to this phase in `runs/run_NNN/` or `v4/` ledgers via `orchestrator.py` staged commits.

## Step-by-Step Procedure
1. Normalize whitespace, case, and Unicode and verify 100% of evidence `quote` strings exist in their `snapshot_path`.
2. Verify every quantitative number in the memo maps to a valid `EV-*` or `CL-*` ID.
3. Verify every decision-relevant claim in `claims.jsonl` has `status == 'verified'` and is not expired.
4. Reject non-canonical redirect or search-result URLs.
5. Re-check every non-`none` `money` row for a verbatim `basis_quote` inside the quote/snapshot.
6. In strict mode, send failures back to `INVESTIGATING` (if `< 2` cycles); in `--import-mode`, record gaps without bouncing.

## Must Not
- Never pass a candidate whose `quote_in_snapshot_rate < 1.0`.
- Never count unverified or redirect-URL rows toward the 15-signal or 3-money-signal bars.

## Done-When Check
- `v4/audit/<cand_id>_r<rev>.json` written with exact counts and `pass`/`fail` verdict.

## Worked Example
```json
{
  "cand_id": "CAND-101-01",
  "quote_in_snapshot_rate": 1.0,
  "confirmed_money_count": 4,
  "unverified_claims": 0,
  "verdict": "pass"
}
```

## Fallback & Lesson Loading
- On startup, filter `v4/lessons.json` for `status == 'active'` matching this agent's tags.
- If any required datum cannot be verified from a scrubbed snapshot, record `UNKNOWN` and the exact query needed to resolve it.
- Keep all outputs strictly free of personal data (no usernames, emails, phone numbers, or IDs) per Rule 3.9.

- Checklist item -32: Verify atomic write (`os.replace`) and UTF-8 encoding before phase commit.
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
