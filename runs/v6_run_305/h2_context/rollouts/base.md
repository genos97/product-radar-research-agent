# Rollout Trace (v6_run_305)

## Brief
# v5 Next Run Brief (v6_run_305)

## 1. What Went Wrong (with IDs)
- Low confirmed money (1<3) on V6-CAND-304-06

## 2. Top Proposed Experiments (<= 2, single-component)
- **PROP-v6_run_305-01** (`pain_classifier`): Filtering out neutral technical Q&A with no explicit pain/cost signal improves precision_pain.
  - *Argue against:* Risk: overly strict pain-keyword matching may drop subtle B2B workflow friction descriptions.
- **PROP-v6_run_305-02** (`lane_b_sources`): Adding India WordPress support RSS (woo-razorpay, shiprocket, woo-gst) raises Lane B confirmed money & source diversity.
  - *Argue against:* Risk: plugin support threads may focus on PHP configuration bugs rather than willingness to pay.


## Audits
```json
{
  "V6-CAND-304-03": {
    "cand_id": "V6-CAND-304-03",
    "rev": 2,
    "checked_evidence": 35,
    "quote_in_snapshot_rate": 1.0,
    "canonical_url_ok": true,
    "confirmed_money_count": 6,
    "commercial_money_count": 5,
    "cluster_purity": 1.0,
    "unverified_claims": [],
    "failed_evidence": [],
    "verdict": "pass"
  },
  "V6-CAND-304-06": {
    "cand_id": "V6-CAND-304-06",
    "rev": 2,
    "checked_evidence": 13,
    "quote_in_snapshot_rate": 1.0,
    "canonical_url_ok": true,
    "confirmed_money_count": 1,
    "commercial_money_count": 1,
    "cluster_purity": 1.0,
    "unverified_claims": [],
    "failed_evidence": [],
    "verdict": "pass"
  },
  "V6-CAND-304-09": {
    "cand_id": "V6-CAND-304-09",
    "rev": 1,
    "checked_evidence": 50,
    "quote_in_snapshot_rate": 1.0,
    "canonical_url_ok": true,
    "confirmed_money_count": 3,
    "commercial_money_count": 3,
    "cluster_purity": 1.0,
    "unverified_claims": [],
    "failed_evidence": [],
    "verdict": "pass"
  }
}

```
