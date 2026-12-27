# Product Radar v4 — Cycle 103 Report

1. **Decisions (state changes & reasons):**
- `CAND-103-06` -> **PARKED** (Missing: independent_signals:12<15, distinct_sources:2<3, confirmed_money:0<3)
- `CAND-103-07` -> **PARKED** (Missing: independent_signals:11<15, distinct_sources:2<3, confirmed_money:0<3)
- `CAND-103-09` -> **PARKED** (Missing: independent_signals:13<15, confirmed_money:0<3)

2. **Reversals & what was missed:**
- Order-swap consistency: `1.0` | Cold-start mode: `True`.

3. **Lane spend vs target (minutes):**
- Planned total: `180.0m` | Lane budgets: `{"A_indie_b2b": 72.0, "B_india_consumer_smb": 72.0, "C_exploration": 36.0}` | Backlog throttled: `False`.

4. **Rolling metrics (north star first):**
- Validated outcomes (north star): `0` (awaiting human-approved validation tests)
- Signals evaluated: `262` | Real-pain rate: `1.0` | Money-signal rate: `0.0`
- PII findings: `0` | Evaluator version: `2.0`

5. **Experiments:**
- Total recorded experiments: `3`

6. **What needs the human:**
- Review pending validation kits in `v4/validation_tests.jsonl` and approve in `human/approvals.yaml` if ready to test.

7. **What I'm least sure about:**
- Whether current allowed public APIs provide sufficient explicit `money.basis_quote` evidence without Reddit/G2.
