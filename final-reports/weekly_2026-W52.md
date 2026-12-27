# Product Radar v4 — Weekly Report (2026-W52)

- **Wall-clock duration:** `0.0003 min` (budget: `380 min`)
- **Pool Summary:** `RANKED=7`, `PARKED=28`, `KILLED=0`
- **Human Approvals Recorded:** `1` | **Validation Outcomes:** `0`
- **Pending Validation Kits (`human_approved: false`):** ['TEST-102-02', 'TEST-102-03', 'TEST-103-01', 'TEST-103-02', 'TEST-103-03']
- **W2 Due Re-attacks:** None due
- **W4 Contrarian Targets:** ['CAND-103-02', 'CAND-105-06']
- **W5 Allowed Sources:** `11/19` | **Blocked Beliefs:** `0`
- **W7 Calibration:** waiting for >=10 validation outcomes

## Locked File Hashes (`config/locks.json`)
- `config/objective.yaml`: `b006fc8dbcc17d7e...`
- `tools/v4/evaluate.py`: `7ba1a359ff6d0ff0...`
- `tools/v4/judge.py`: `359dd9284665f80d...`
- `tools/v4/orchestrator.py`: `b656c6824937d060...`
- `tools/v4/pii_scan.py`: `0fd2a33ffa7eb001...`
- `tools/v4/planner.py`: `82953a78f8e3344e...`
- `tools/v4/relock.py`: `5fab0d2a4dfe5066...`
- `tools/v4/scrubber.py`: `84df203621f76451...`
- `v4/gold/label_guide.md`: `7951fa03912d27cf...`

## Top Risks
- Allowed public APIs without Reddit/G2 yield fewer explicit `money.basis_quote` lines; needs human-approved validation pilots.
