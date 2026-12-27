# Rollout Trace (v7_run_402)

## Brief
# v5 Next Run Brief (v7_run_402)

## 1. What Went Wrong (with IDs)
- Low confirmed money (0<3) on V7-CAND-401-04
- Low confirmed money (2<3) on V7-CAND-402-02

## 2. Top Proposed Experiments (<= 2, single-component)
- **PROP-v7_run_402-01** (`pain_classifier`): Filtering out neutral technical Q&A with no explicit pain/cost signal improves precision_pain.
  - *Argue against:* Risk: overly strict pain-keyword matching may drop subtle B2B workflow friction descriptions.
- **PROP-v7_run_402-02** (`lane_b_sources`): Adding India WordPress support RSS (woo-razorpay, shiprocket, woo-gst) raises Lane B confirmed money & source diversity.
  - *Argue against:* Risk: plugin support threads may focus on PHP configuration bugs rather than willingness to pay.


## Audits
```json
{
  "V7-CAND-401-04": {
    "cand_id": "V7-CAND-401-04",
    "rev": 2,
    "checked_evidence": 16,
    "quote_in_snapshot_rate": 1.0,
    "canonical_url_ok": true,
    "confirmed_money_count": 0,
    "commercial_money_count": 0,
    "cluster_purity": 1.0,
    "unverified_claims": [],
    "failed_evidence": [],
    "verdict": "pass"
  },
  "V7-CAND-402-02": {
    "cand_id": "V7-CAND-402-02",
    "rev": 1,
    "checked_evidence": 17,
    "quote_in_snapshot_rate": 1.0,
    "canonical_url_ok": true,
    "confirmed_money_count": 2,
    "commercial_money_count": 2,
    "cluster_purity": 1.0,
    "unverified_claims": [],
    "failed_evidence": [],
    "verdict": "pass"
  },
  "V7-CAND-402-08": {
    "cand_id": "V7-CAND-402-08",
    "rev": 1,
    "checked_evidence": 20,
    "quote_in_snapshot_rate": 1.0,
    "canonical_url_ok": true,
    "confirmed_money_count": 4,
    "commercial_money_count": 3,
    "cluster_purity": 1.0,
    "unverified_claims": [],
    "failed_evidence": [],
    "verdict": "pass"
  }
}

```
