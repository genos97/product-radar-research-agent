# Product Radar v5 — Cycle 205 Report

1. **Decisions (state changes & reasons):**
- No candidates judged.

2. **Reversals & Quality:**
- Order-swap consistency: `NA` | Priority lane slot: `C_exploration`

3. **Lane spend vs target (minutes):**
- Planned total: `179.99m` | Lane budgets: `{"A_indie_b2b": 72.0, "B_india_consumer_smb": 72.0, "C_exploration": 36.0}`

4. **Rolling metrics (EVAL_VERSION 3.0):**
- Validated outcomes (north star): `0` (awaiting human test runs)
- Signals evaluated: `521` | Real-pain rate: `0.3109` | Money rate: `0.0154`
- Praise caught: `0` | Fine FP caught: `22` | Median Purity: `1.0`
- PII findings: `0`

5. **Experiments:** `2` recorded in `v5/experiments.json`.

6. **Harness² Recursive Self-Improvement (`google-research/harness2`):**
- Mode: `parallel` (`k=1`) | Proposer: `llm_agentic_proposer`
- Chosen: `COMPOSED` (adopted=`True`, score `0.3019` -> `0.3213`, delta `0.0194`)
- Modified components: `['c2_guardrails.md', 'c3_memory.md', 'c4_skills.md', 'c5_tool_guidance.md', 'c6_scripts/query_rewriter.py', 'c8_plugins/purity_hook.py']` | Query veins added: `12`
