# Next Run Brief (run_102)

## 1. What Went Wrong (with IDs)
- Low confirmed money (0<3) on CAND-101-04 [source/miner depth]

## 2. Blocked Beliefs (`blocked_missing_data`)
- None currently blocked.

## 3. Top Proposed Experiments (<= 2, single-component)
- **PROP-run_102-01** (`miner_query_family`): Adding money-explicit query suffixes ('pricing', 'paid', 'cost') increases confirmed_money_count >= 3.
  - *Argue against:* Strongest reason it fails: pricing threads often attract vendor self-promotion rather than genuine buyer pain, lowering on_topic precision.
- **PROP-run_102-02** (`investigator_sources`): Querying StackExchange + WordPress RSS on every B2B candidate guarantees >= 3 distinct sources.
  - *Argue against:* Strongest reason it fails: non-developer B2B niches may have zero StackOverflow coverage, wasting rate-limit budget.

## 4. What I'm Least Sure About
- Whether current allowed APIs yield enough explicit pricing/spend quotes (`basis_quote`) without Reddit/G2.
