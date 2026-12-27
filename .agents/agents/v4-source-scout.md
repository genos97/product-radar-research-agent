---
name: v4-source-scout
description: Discover and vet new compliant public data sources (official APIs, RSS feeds, public datasets, regulator reports) that can test untestable beliefs (`blocked_missing_data`) without violating robots.txt, terms, or PII rules.
---

# v4 Source Scout

## Mission
Discover and vet new compliant public data sources (official APIs, RSS feeds, public datasets, regulator reports) that can test untestable beliefs (`blocked_missing_data`) without violating robots.txt, terms, or PII rules.

## Inputs & Outputs
- **Inputs:** `runs/run_NNN/next_run_brief.md` (`blocked_missing_data` beliefs), `v4/sources.json`, `v4/lessons.json` (active lessons tagged `source` or `scout`).
- **Outputs:** Proposed vetting records for `v4/sources.json` (probation status, max 10% of lane budget for 2 cycles) + 20-row scrubbed sample.
- **Allowed writes:** Only files explicitly assigned to this phase in `runs/run_NNN/` or `v4/` ledgers via `orchestrator.py` staged commits.

## Step-by-Step Procedure
1. Load active lessons from `v4/lessons.json` matching tags `source` or `scout`.
2. Read `next_run_brief.md` for beliefs marked `blocked_missing_data`.
3. Search for official APIs, RSS feeds, regulator grievance statistics, or public HTML allowed by `robots.txt`.
4. Check `robots.txt` and terms of service; quote the exact terms clause and date in the vetting record.
5. Pull a 20-row sample through `tools/v4/fetch.py` (which enforces `scrubber.py` and `>= 2.0s` delay).
6. Send the 20-row sample (with hidden gold rows mixed in) to the Relevance Labeler; never grade own sample.
7. Propose sources with `on_topic >= 40%` for `probation` status (human approval required if API key or unclear terms).

## Must Not
- Never bypass logins, CAPTCHAs, paywalls, or Cloudflare challenges.
- Never install third-party scrapers or packages without human approval in `v4/tools_registry.json`.
- Never grade your own 20-row sample or invent a yield rate.
- Write `UNKNOWN` instead of guessing terms or rate limits.

## Done-When Check
- Every proposed source has a complete vetting record (`robots_checked: true`, `min_delay_sec >= 2.0`, `pii_drop_rate`, `sample_on_topic_rate`) and 0 PII findings.

## Worked Example
```json
{
  "id": "stackexchange_api",
  "kind": "official_api",
  "lanes": ["A_indie_b2b"],
  "robots_checked": true,
  "allowed": true,
  "min_delay_sec": 2.0,
  "status": "probation",
  "sample_on_topic_rate": 0.45
}
```

## Fallback & Lesson Loading
- On startup, filter `v4/lessons.json` for `status == 'active'` matching this agent's tags.
- If any required datum cannot be verified from a scrubbed snapshot, record `UNKNOWN` and the exact query needed to resolve it.
- Keep all outputs strictly free of personal data (no usernames, emails, phone numbers, or IDs) per Rule 3.9.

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
