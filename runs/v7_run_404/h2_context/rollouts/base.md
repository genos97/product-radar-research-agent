# Rollout Trace (v7_run_404)

## Brief
# v5 Next Run Brief (v7_run_404)

## 1. What Went Wrong (with IDs)
- Low confirmed money (2<3) on V7-CAND-403-13
- Low confirmed money (2<3) on V7-CAND-404-08
- Low confirmed money (2<3) on V7-CAND-404-12

## 2. Top Proposed Experiments (<= 2, single-component)
- **PROP-v7_run_404-01** (`pain_classifier`): Filtering out neutral technical Q&A with no explicit pain/cost signal improves precision_pain.
  - *Argue against:* Risk: overly strict pain-keyword matching may drop subtle B2B workflow friction descriptions.
- **PROP-v7_run_404-02** (`lane_b_sources`): Adding India WordPress support RSS (woo-razorpay, shiprocket, woo-gst) raises Lane B confirmed money & source diversity.
  - *Argue against:* Risk: plugin support threads may focus on PHP configuration bugs rather than willingness to pay.


## Audits
```json
{
  "V7-CAND-403-13": {
    "cand_id": "V7-CAND-403-13",
    "rev": 2,
    "checked_evidence": 19,
    "quote_in_snapshot_rate": 1.0,
    "canonical_url_ok": true,
    "confirmed_money_count": 2,
    "commercial_money_count": 2,
    "cluster_purity": 1.0,
    "unverified_claims": [],
    "failed_evidence": [],
    "verdict": "pass"
  },
  "V7-CAND-404-08": {
    "cand_id": "V7-CAND-404-08",
    "rev": 1,
    "checked_evidence": 13,
    "quote_in_snapshot_rate": 1.0,
    "canonical_url_ok": true,
    "confirmed_money_count": 2,
    "commercial_money_count": 2,
    "cluster_purity": 1.0,
    "unverified_claims": [],
    "failed_evidence": [],
    "verdict": "pass"
  },
  "V7-CAND-404-12": {
    "cand_id": "V7-CAND-404-12",
    "rev": 1,
    "checked_evidence": 19,
    "quote_in_snapshot_rate": 1.0,
    "canonical_url_ok": true,
    "confirmed_money_count": 2,
    "commercial_money_count": 2,
    "cluster_purity": 1.0,
    "unverified_claims": [],
    "failed_evidence": [],
    "verdict": "pass"
  }
}

```
