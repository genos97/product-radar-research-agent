# Rejected Opportunities Log (`startup-research/opportunities/rejected/rejected_opportunities.md`)

Opportunities rejected during Phase 3 screening (against `rejection-criteria.md`):

1. **`PRB-087` Payroll Tax Notice Delays (ADP/Paychex/Gusto):** *Rejected* — Core root cause lies inside payroll provider tax-filing engines and IRS/state agency queues; third-party software lacks authority to clear notices directly.
2. **`PRB-088` Background Check Turnaround Delays (HireRight/Sterling/Checkr):** *Rejected* — Court record delays are physical/county-courthouse bottlenecks, not solvable by a third-party SaaS UI.
3. **`PRB-098` Runaway Serverless Bills (AWS Lambda/CloudWatch):** *Rejected* — AWS Budgets/Concurrency limits and CloudWatch pricing changes are controlled by hyperscalers; hard kill-switches risk taking down production sites.
4. **`PRB-099` LLM Token Cost Spikes:** *Rejected* — Rapidly commoditizing via LiteLLM, Helicone, Portkey, and native provider spend caps.
5. **`PRB-100` Silent Webhook Failures:** *Rejected* — Hookdeck, Svix, and Inngest already own this exact developer category with generous free tiers.
6. **`PRB-038` Indian D2C COD RTO & Fake Courier Attempts:** *Rejected* — GoKwik, Shiprocket Sense, and Razorpay Magic Checkout dominate Shopify checkout RTO blocking; third-party software cannot force courier delivery boys to ring doorbells.
7. **`PRB-051` Port Drayage Chassis Splits & Demurrage:** *Rejected* — Requires fragmented terminal/IEP portal scraping (DCLI, TRAC, Flexi-Van) with high breakage and long B2B sales cycles.
8. **`PRB-080` Immigration Case Management:** *Rejected* — Heavy legal-form liability (USCIS form updates) and high switching inertia from Docketwise/LollyLaw/INSZoom.
9. **`PRB-094` Cross-Border RSU Double Taxation:** *Rejected* — Once-a-year tax-season usage + high dual-country tax liability risk pushing users back to CPAs.
10. **`PRB-002` Retroactive Dental/PT Appeals:** *Rejected* — Requires payer-specific clinical attachment EDI/portal integrations better captured via upfront verification (`PRB-001`).
11. **`PRB-083` Form I-9 3-Day Compliance:** *Rejected* — Narrow compliance slice already bundled into Gusto, Rippling, and dedicated HRIS onboarding suites.
12. **`PRB-112` Excel BOM vs QuickBooks WIP:** *Rejected* — Katana MRP, MRPeasy, and Odoo compete heavily here with high floor-adoption resistance.
13. **`PRB-119` Agency Client Approval Bottlenecks:** *Rejected* — Crowded with Markup.io, Pastel, Frame.io, and Asana/ClickUp; weak switching urgency.
14. **All Consumer Refund/Complaint Wrappers (e.g., UPI/Airline/Courier refund chasing):** *Rejected* — Zero contractual leverage over third-party platforms and near-zero recurring WTP.

## Phase 5B Rejections (Killed by Independent Skeptical Critic)
15. **`OPP-2` Dental Insurance Benefit & Frequency-Cap Verifier:** *Rejected* — 4/10 engineering feasibility; payer portals use MFA/CAPTCHAs breaking RPA; Sikka API ($350/mo + $45/loc) + HIPAA BAAs compress margins; Open Dental & Vyne ClearCoverage already cover frequency checks.
16. **`OPP-3` 3PL Fulfillment Invoice & DIM-Weight Auditor:** *Rejected* — ShipBob's Packaging Error Credit Policy explicitly excludes suboptimal box selection and merchant SKU-master errors; built-in 6-month churn cliff once SKU dimensions are cleaned up makes $1.5k–$3k CAC unrecoverable.
17. **`OPP-4` Indian GSTR-2B vs. Tally Purchase Register Engine:** *Rejected* — TallyPrime Release 6/6.1+ natively shipped IMS sync, `F8` Potential Matches (fuzzy formatting), and `Alt+W` one-key overwrite; Suvit already caps CA firm pricing at ₹7k–₹10k/yr.
18. **`OPP-5` Swiggy/Zomato Payout & Refund-Debit Auditor:** *Rejected* — Bulk CSV refund disputes win only 15–20% without timestamped CCTV/packing photos; Petpooja (₹137 Cr Series C) bundles reconciliation; email-forward onboarding breaks easily.
19. **`OPP-7` Zero-Login WhatsApp/SMS Client Document & Expiry Chaser:** *Rejected* — US 10DLC vetting + GLBA compliance force tokenized web upload links (already crowded with Financial Cents, Uncat, TaxDome); Indian CAs already use free WhatsApp Web + Drive.
