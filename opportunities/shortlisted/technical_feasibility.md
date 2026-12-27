# Technical Feasibility Evaluation — 7 Shortlisted Opportunities (`technical_feasibility.md`)

Evaluated for a **1–3 engineer team** (no application code written).

| Rank | Opportunity | Feasibility (/10) | Smallest MVP | Key Technical Bottleneck | Est. Variable COGS |
|---|---|---:|---|---|---|
| 1 | **OPP-6: CI/CD Flaky Test Quarantine & Log Triage** | **9/10** | 3–4 wks | JUnit XML missing in some repos; flake vs real regression | ~$0.01–$0.05 / 1k runs |
| 2 | **OPP-1: Custom B2B Security Questionnaire Autofiller** | **8/10** | 3–4 wks | `.xlsx` formatting fidelity; arbitrary portal DOM fragility | ~$0.15–$0.60 / questionnaire |
| 3 | **OPP-3: 3PL Invoice & DIM-Weight Auditor** | **8/10** | 4–5 wks | Heterogeneous CSV/PDF schemas; pack-out box ground truth | ~$0.01–$0.05 / 1k lines |
| 4 | **OPP-4: GSTR-2B vs Tally ITC Engine** | **7/10** | 4–6 wks | Tally behind local NAT; GSTN OTP expiry & 14th–20th throttling | <₹10 / client / mo |
| 5 | **OPP-5: Swiggy/Zomato Payout Auditor** | **7/10** | 4–5 wks | No public aggregator APIs (must use email-forward/upload) | ~₹1–₹5 / outlet / mo |
| 6 | **OPP-7: WhatsApp/SMS Doc & Expiry Chaser** | **6/10** | 5–6 wks | US 10DLC vetting ($21–$71/tenant); Meta Utility template rules | ~$0.05–$0.30 / client / mo (WA) |
| 7 | **OPP-2: Dental Insurance Benefit Verifier** | **4/10** | 8–12 wks | Closed Dentrix DBs; Sikka $350/mo+$45/loc; unstructured 271 `MSG`; HIPAA BAAs | ~$40–$60 / clinic / mo |

*(Full per-opportunity architecture notes from Technical Architect `bc480bf0-5a95-4db9-a00b-63589db7cde2`.)*
