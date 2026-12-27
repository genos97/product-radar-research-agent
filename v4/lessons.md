# Product Radar v4 — Active & Proposed Lessons

## LES-EXP-STEP8-BAD-HOLDOUT [retired] (tags: miner, filter)
- **Failure:** Drop every row containing '$'
- **Detection:** Rejected: dropped 3.3% of on_topic rows (>2.0% limit)
- **Fix:** Drop rows with $
- **Proven by:** EXP-STEP8-BAD-HOLDOUT

## LES-EXP-STEP8-GOOD-FIX [active] (tags: miner, filter)
- **Failure:** Noise pattern addressed by EXP-STEP8-GOOD-FIX
- **Detection:** Adopted: precision=1.000 >=0.90, false_drop=0.0% <=2.0%
- **Fix:** Drop /pull/ PRs and Show HN self-promo
- **Proven by:** EXP-STEP8-GOOD-FIX

## LES-EXP-STEP8-BAD-FIX [retired] (tags: miner, filter)
- **Failure:** Drop every row containing '$' on frozen fixture
- **Detection:** Rejected: dropped 100.0% of on_topic rows (>2.0% limit)
- **Fix:** Drop rows with $
- **Proven by:** EXP-STEP8-BAD-FIX

## LES-EXP-105-01 [retired] (tags: miner, filter)
- **Failure:** Noise pattern addressed by EXP-105-01
- **Detection:** Inconclusive: only 0 rows removed (<20 minimum)
- **Fix:** Drop macro M&A/valuation news chatter
- **Proven by:** EXP-105-01

## LES-EXP-106-01 [retired] (tags: miner, filter)
- **Failure:** Noise pattern addressed by EXP-106-01
- **Detection:** Inconclusive: only 0 rows removed (<20 minimum)
- **Fix:** Drop ultra-short <25 char non-actionable reviews
- **Proven by:** EXP-106-01

## LES-EXP-107-01 [retired] (tags: miner, filter)
- **Failure:** Noise pattern addressed by EXP-107-01
- **Detection:** Inconclusive: only 0 rows removed (<20 minimum)
- **Fix:** Drop vendor listicles and Show HN launch spam
- **Proven by:** EXP-107-01
