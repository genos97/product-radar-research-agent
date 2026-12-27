# Product Radar v4 — Gold Set Labeling Guide (Locked)

Version: 1.0

## 1. Signal-Level Labels (`signals_gold.csv`)

### `is_real_pain` (`true` | `false`)
Mark `true` ONLY if ALL of the following hold:
1. A real user, operator, developer, or business describes an actual problem, failure, manual workaround, or cost/time loss in their own words.
2. It is NOT a pull request (`/pull/`), release note, changelog, marketing/vendor blog, SEO listicle, or job posting with no workflow pain.
3. The quote is coherent and specific enough to identify what broke or took manual effort.

Mark `false` for:
- GitHub PRs (`/pull/`), merge commits, dependency bumps, or automated bot messages.
- Vendor self-promotion, "Top 10 tools" blogs, or press releases.
- Vague one-word complaints ("sucks", "broken") with no identifiable workflow or symptom.

### `money_signal` (`pays_tool` | `pays_person` | `loses_money` | `would_pay` | `none`)
- `pays_tool`: Quote explicitly names a paid software/subscription/fee they pay for (e.g., "$49/mo", "₹2,000/yr", "we pay Jira").
- `pays_person`: Quote explicitly states they hire/pay a person, agency, CA, VA, or freelancer for the task.
- `loses_money`: Quote explicitly states direct financial loss, fine, penalty, refund loss, or lost revenue.
- `would_pay`: Quote explicitly states willingness to pay ("I'd pay $X", "happy to pay for").
- `none`: No explicit money/spend/loss evidence in the quote. Never infer money signal without an explicit `basis_quote` substring.

### `lane` (`A_indie_b2b` | `B_india_consumer_smb` | `C_exploration`)
- `A_indie_b2b`: Small businesses, prosumers, developers, SaaS/plugin ecosystems (Atlassian, WordPress, Shopify, AMO, GitHub, HN).
- `B_india_consumer_smb`: Indian consumers, families, kirana/local merchants, UPI/GST/Indian apps, Indian consumer complaints.
- `C_exploration`: Anything outside A and B.

## 2. Candidate-Level Labels (`candidates_gold.csv`)
- `PASS`: Supported by >=15 independent real-pain signals, >=5 distinct groups/threads, >=3 distinct sources, clear paid/loss signal, and no fatal blocker (no regulated licence required, <=8 weeks MVP for 1-3 devs).
- `REJECT`: Fails any of the above gates (e.g., thin evidence, single-source, solved by incumbent, or zero willingness-to-pay).
