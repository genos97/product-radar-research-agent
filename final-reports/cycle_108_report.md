# Product Radar v4 — Cycle 108 Report

1. **Decisions (state changes & reasons):**
- `CAND-103-02` -> **RANKED** (Passed all §6.4 bars (signals, groups, sources, money, audit, falsifier))
- `CAND-103-03` -> **PARKED** (Missing: confirmed_money:1<3)
- `CAND-107-16` -> **RANKED** (Passed all §6.4 bars (signals, groups, sources, money, audit, falsifier))

2. **Reversals & what was missed:**
- Order-swap consistency: `1.0` | Cold-start mode: `False`.

3. **Lane spend vs target (minutes):**
- Planned total: `180.0m` | Lane budgets: `{"A_indie_b2b": 72.0, "B_india_consumer_smb": 72.0, "C_exploration": 36.0}` | Backlog throttled: `False`.

4. **Rolling metrics (north star first):**
- Validated outcomes (north star): `0` (awaiting human-approved validation tests)
- Signals evaluated: `739` | Real-pain rate: `0.9973` | Money-signal rate: `0.1083`
- PII findings: `0` | Evaluator version: `2.0`

5. **Experiments:**
- Total recorded experiments: `6`

6. **What needs the human:**
- Review pending validation kits in `v4/validation_tests.jsonl` and approve in `human/approvals.yaml` if ready to test.

7. **What I'm least sure about:**
- Whether current allowed public APIs provide sufficient explicit `money.basis_quote` evidence without Reddit/G2.
