# Product Radar v5 — Gold Set Labeling Guide (Locked)

Version: 2.0

## 1. Signal-Level Labels (`signals_gold_v5.csv`)

### `is_real_pain` (`true` | `false`)
Mark `true` ONLY if ALL of the following hold:
1. A real user, operator, developer, or business describes an actual problem, failure, manual workaround, or cost/time loss in their own words.
2. Positive pain evidence is present (bug, error, crash, broken, stuck, manual workaround, price hike, overcharged, deducted, no refund, timeout, unusable).
3. It is NOT a GitHub PR (`/pull/`), release note, 4–5★ positive praise, Show HN / vendor launch promo, or macro VC/M&A/valuation news.

### `money_signal` (`pays_tool` | `pays_person` | `loses_money` | `would_pay` | `none`)
- `pays_tool`, `pays_person`, `loses_money`, `would_pay` require an explicit buyer-level payment, hire, financial loss, or willingness-to-pay `basis_quote` verbatim in the quote.
- NEVER count `"works fine"` / `"is fine"` as a penalty/fine.
- NEVER count macro M&A/VC/valuation numbers (`$1.8B`, `$50M`, `50M-100M`) as buyer spend.

## 2. Candidate-Level Bars (v5 §6.4)
- `RANKED`: `>= 15` independent `on_topic` signals, `>= 5` groups, `>= 3` sources, `>= 3` domain-relevant confirmed money signals, `cluster_purity >= 0.75`, audit `pass`, `0` upheld `P0`, `>= 1` falsifier tested.
