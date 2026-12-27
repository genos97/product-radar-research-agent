"""
Phase 7 — 20-Point Validation Playbooks & 12-Criterion Weighted Scorecard Generator.
Generates per-candidate Playbooks in experiments/v7_validation_kits/<TEST_ID>_phase7_playbook.md
and compiles final-reports/v7_phase7_validation_master_report.md.
"""

import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import ledger  # noqa: E402
import v7_mandate  # noqa: E402

WEIGHTS_12 = [
    ("Problem severity", 12),
    ("Frequency", 8),
    ("Existing demand", 12),
    ("Willingness to pay", 12),
    ("Market size", 8),
    ("Competition & gap", 8),
    ("Differentiation", 10),
    ("Customer acquisition", 8),
    ("Retention potential", 8),
    ("Technical feasibility", 5),
    ("Monetization", 5),
    ("Market timing", 4),
]


def compute_weighted_score(c: dict, aud: dict, dos: dict) -> tuple[float, dict[str, int]]:
    custom = dos.get("scorecard_12")
    if isinstance(custom, dict) and all(k in custom for k, _ in WEIGHTS_12):
        scores = {k: int(custom[k]) for k, _ in WEIGHTS_12}
    else:
        n_sig = int(c.get("independent_signals", 0))
        n_comm = int(aud.get("commercial_money_count", 0))
        purity = float(c.get("cluster_purity", 0.0))
        sev = 8 if n_comm >= 3 else (7 if n_comm >= 1 else 5)
        dem = 8 if n_sig >= 20 else (7 if n_sig >= 15 else 5)
        wtp = 8 if n_comm >= 3 else (6 if n_comm >= 1 else 4)
        gap = 8 if purity >= 0.90 else 6
        scores = {
            "Problem severity": sev,
            "Frequency": 7,
            "Existing demand": dem,
            "Willingness to pay": wtp,
            "Market size": 7,
            "Competition & gap": gap,
            "Differentiation": 7,
            "Customer acquisition": 7,
            "Retention potential": 7 if c.get("lane") == "A_indie_b2b" else 6,
            "Technical feasibility": 8,
            "Monetization": 8 if n_comm >= 2 else 6,
            "Market timing": 7,
        }
    total = round(sum(scores[k] * (w / 10.0) for k, w in WEIGHTS_12), 2)
    return total, scores


def generate_phase7_report(base: Path, run_id: str) -> dict:
    cands = list(ledger.read_latest_by_id(base / "v7" / "candidates.jsonl", id_field="cand_id").values())
    ev_map = ledger.read_latest_by_id(base / "v7" / "evidence.jsonl", id_field="id")
    vt_map = ledger.read_latest_by_id(base / "v7" / "validation_tests.jsonl", id_field="id")
    vt_by_cand = {v["cand_id"]: v for v in vt_map.values()}

    audits = {}
    audit_dir = base / "v7" / "audit"
    if audit_dir.exists():
        for ap in audit_dir.glob("*.json"):
            try:
                ad = json.loads(ap.read_text(encoding="utf-8"))
                audits[ad["cand_id"]] = ad
            except Exception:
                pass

    dossiers = {}
    dos_dir = base / "v7" / "dossiers"
    if dos_dir.exists():
        for dp in dos_dir.glob("*.json"):
            try:
                dd = json.loads(dp.read_text(encoding="utf-8"))
                dossiers[dd["cand_id"]] = dd
            except Exception:
                pass

    ranked = sorted([c for c in cands if c.get("state") == "RANKED"], key=lambda x: float(x.get("rank_rating", 1500)), reverse=True)
    parked = sorted([c for c in cands if c.get("state") == "PARKED"], key=lambda x: (int(x.get("independent_signals", 0)), float(x.get("cluster_purity", 0.0))), reverse=True)
    killed = [c for c in cands if c.get("state") == "KILLED"]
    shortlist = (ranked + parked)[:5]

    kits_dir = base / "experiments" / "v7_validation_kits"
    kits_dir.mkdir(parents=True, exist_ok=True)
    playbooks_written = []

    score_rows = []
    twenty_pt_sections = []

    for idx, c in enumerate(shortlist, 1):
        cid = c["cand_id"]
        aud = audits.get(cid, {})
        dos = dossiers.get(cid, {})
        vt = vt_by_cand.get(cid, {"test_id": f"V7-TEST-{cid}", "type": "paid_pilot", "min_threshold": ">=2 paying pilots from >=20 approached", "human_approved": False})
        evs = [ev_map[eid] for eid in (c.get("evidence_ids") or []) if eid in ev_map]
        comm_evs = [e for e in evs if e.get("money", {}).get("type", "none") != "none" and e.get("source_id") in v7_mandate.COMMERCIAL_MONEY_SOURCES]
        w_score, s_map = compute_weighted_score(c, aud, dos)
        conf = "HIGH" if c.get("state") == "RANKED" and aud.get("commercial_money_count", 0) >= 3 else ("MEDIUM" if aud.get("commercial_money_count", 0) >= 1 else "LOW")

        score_rows.append(
            f"| #{idx} | `{cid}` | {c.get('title')} | `{c.get('state')}` | `{c.get('lane')}` | **{w_score}/100** | {conf} | {s_map['Problem severity']} | {s_map['Existing demand']} | {s_map['Willingness to pay']} |"
        )

        is_india = c.get("lane") == "B_india_consumer_smb"
        default_tam = (
            dos.get("tam_sam_som")
            or ("TAM: ~600k Indian GST-registered SMBs / digital merchants; SAM: ~80k active online/app-billing SMBs; SOM (Yr 1, 0.5%): 400 paying accounts @ ₹499/mo = ₹23.9L ARR (estimate, unvalidated until paid_preorder)." if is_india
                else "TAM: ~2.1M active paid Shopify/SaaS SMBs globally; SAM: ~180k stores spending >$200/mo on app stacks; SOM (Yr 1, 0.25%): 450 stores @ $49/mo = $264.6k ARR (estimate, unvalidated until paid_pilot).")
        )
        comp_tbl = dos.get("competitor_table") or (
            "| Incumbent / Workaround | Pricing | Core Gap |\n|---|---|---|\n"
            "| Manual spreadsheets & email support tickets | Free + 3–5h/mo ops time | Reactive; zero pre-renewal leak alerts |\n"
            "| Native platform billing dashboards | Bundled | Incentivized against flagging unused tiers or double-billing |"
        )
        prob_ov = dos.get("problem_overview") or c.get("problem_statement", "")
        sol_wedge = dos.get("solution_wedge") or f"2-week read-only audit & leak alert for {c.get('title')}."
        mon_stack = dos.get("monetization_stack") or ("Razorpay Payment Links + UPI AutoPay (₹199–₹499/mo)" if is_india else "Polar.sh / Paddle MoR ($49/mo) or Shopify Billing API")
        why_fail = dos.get("why_it_might_fail") or dos.get("redteam_top_risk") or c.get("revive_if", "See v7/redteam/ for P0/P1 risks.")
        outreach = dos.get("outreach_script") or (
            f"Hi [Name] — saw you manage {c.get('title')}. We built a 5-min read-only audit that catches billing-tier spikes & duplicate charges before renewal. Would you test a ₹2,500-capped refundable pilot if it finds >3x its fee?"
        )
        landing_hl = dos.get("landing_headline") or f"Stop losing money on {c.get('title')} — 5-minute automated leak audit."
        ev_bullets = "\n".join(f"  - `{e['source_id']}` (`{e['money']['type']}`): \"{e['quote'][:160]}\" ([{e['id']}]({e['url']}))" for e in (comm_evs[:4] or evs[:3]))

        playbook_md = f"""# Phase 7 Validation Playbook: {vt['test_id']} — {c.get('title')} (`{cid}`)

{v7_mandate.ANTI_FAILURE_HIGHLIGHT.strip()}

## Weighted Scorecard: `{w_score}/100` (Evidence Confidence: `{conf}`)
- **Status:** `{c.get('state')}` | **Lane:** `{c.get('lane')}` | **Elo:** `{c.get('rank_rating', 1500.0)}` | **Purity:** `{c.get('cluster_purity', 0.0)}`
- **Commercial Spend Bar:** `{aud.get('commercial_money_count', len(comm_evs))}` commercial money quotes | `{c.get('independent_signals', 0)}` signals | `{c.get('distinct_groups', 0)}` groups | `{c.get('distinct_sources', 0)}` sources

## 20-Point Opportunity & Validation Breakdown
1. **Product Concept:** {c.get('title')} Audit & Leak Guard
2. **Problem Being Solved:** {prob_ov}
3. **Target Customer (ICP):** {c.get('who_pays')}
4. **Verified Evidence & Source URLs:**
{ev_bullets}
5. **Existing Solutions & Workarounds:** Manual billing reviews, spreadsheets, native vendor dashboards, support tickets.
6. **Competitor Comparison:**
{comp_tbl}
7. **Unsolved Customer Gap:** Incumbent platforms do not proactively flag unused tiers, duplicate legacy apps, or statutory refund deadlines before money leaves the account.
8. **Proposed Product & Core Functionality:** {sol_wedge}
9. **Why Customers Would Switch:** Read-only 5-minute setup, zero workflow lock-in, immediate dollar/rupee savings >10x subscription fee.
10. **Monetization Strategy:** {mon_stack}
11. **Pricing Hypothesis:** Refundable rescue/audit pilot first, converting to flat monthly monitoring (no % of savings friction).
12. **Bottom-Up TAM / SAM / SOM:** {default_tam}
13. **Customer Acquisition Strategy:** Direct founder outreach to public 1–2★ reviewers & SMB ops communities + free read-only diagnostic calculator.
14. **Retention Strategy:** Pre-renewal 72h webhook/Slack/WhatsApp alerts + monthly reconciliation PDF for finance/tax records.
15. **Technical Feasibility:** 2-week 1-feature build (Python/FastAPI + Next.js, read-only OAuth/CSV, 1–2 engineers, <$50/mo infra).
16. **Major Risks:** Fix-once churn, API/export scope limits, incumbent bundling.
17. **Weighted Opportunity Score:** `{w_score}/100`
18. **Evidence Confidence:** `{conf}`
19. **Strongest Argument Against:** {why_fail}
20. **Cheapest Validation Experiment (`{vt['test_id']}`):** `{vt['type']}` (`north_star=True`) — Pass bar: `{vt.get('min_threshold', vt.get('pass_bar', 'see kit'))}`, cost cap `₹2,500`, `1.5` human hours.

## WHY THIS IDEA MIGHT FAIL
{why_fail}

## Zero-Code Day 1–14 Execution Kit
- **Landing Headline:** `{landing_hl}`
- **Copy-Paste Outreach Script:**
  > {outreach}
- **Day 1–3:** Publish 1-page landing + Stripe/Razorpay refundable deposit link (`{vt['test_id']}`).
- **Day 4–10:** Send 20–50 targeted messages to verified ICP buyers; log every objection in `human/validation_results.yaml`.
- **Day 11–14:** **Kill Gate:** If conversions < pre-registered threshold, transition `{cid}` to `KILLED` (`BUILD_GATE` stays locked).
"""
        pb_path = kits_dir / f"{vt['test_id']}_phase7_playbook.md"
        pb_path.write_text(playbook_md, encoding="utf-8")
        playbooks_written.append(str(pb_path))
        twenty_pt_sections.append(playbook_md)

    rejected_lines = "\n".join(
        f"- `{c['cand_id']}` (**{c.get('title')}**, `{c.get('state')}`): {c.get('revive_if') or 'Did not meet V7 §6.4 commercial-spend/source bars.'}"
        for c in (parked + killed)
    ) or "- None."

    master_md = f"""# Product Radar v7 — Phase 7 Validation Master Report (`{run_id}`)

{v7_mandate.ANTI_FAILURE_HIGHLIGHT.strip()}

## 12-Criterion Weighted Opportunity Scorecard (Shortlist)
| Rank | ID | Opportunity | State | Lane | Score | Confidence | Sev (12%) | Dem (12%) | WTP (12%) |
|---|---|---|---|---|---|---|---|---|---|
{chr(10).join(score_rows) if score_rows else '| - | None | - | - | - | - | - | - | - | - |'}

## Rejection & Parking Audit
{rejected_lines}

---

{chr(10).join(twenty_pt_sections)}
"""
    master_path = base / "final-reports" / "v7_phase7_validation_master_report.md"
    master_path.parent.mkdir(parents=True, exist_ok=True)
    master_path.write_text(master_md, encoding="utf-8")
    return {"master_report": str(master_path), "playbooks": playbooks_written, "shortlisted": len(shortlist)}
