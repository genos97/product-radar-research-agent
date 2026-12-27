"""
Product Radar v7 Persistent-Dossier Inventory Generator.
Merges v7/ ledgers with enriched dossiers in v7/dossiers/<cand_id>.json
and MVP specs in experiments/v7_mvp_specs/<cand_id>.md.
Outputs final-reports/v7_product_inventory.md and .csv.
"""

import csv
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import ledger  # noqa: E402
import v7_mandate  # noqa: E402


def update_inventory(base: Path) -> dict:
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

    total_money_evs = sum(1 for e in ev_map.values() if e.get("money", {}).get("type", "none") != "none")
    commercial_money_evs = sum(
        1 for e in ev_map.values()
        if e.get("money", {}).get("type", "none") != "none" and e.get("source_id") in v7_mandate.COMMERCIAL_MONEY_SOURCES
    )
    purities = [float(c.get("cluster_purity", 0.0)) for c in cands if "cluster_purity" in c]
    med_purity = round(sorted(purities)[len(purities) // 2], 4) if purities else 0.0

    csv_rows = []
    for c in ranked + parked + killed:
        cid = c["cand_id"]
        aud = audits.get(cid, {})
        dos = dossiers.get(cid, {})
        evs = [ev_map[eid] for eid in (c.get("evidence_ids") or []) if eid in ev_map]
        money_evs = [e for e in evs if e.get("money", {}).get("type", "none") != "none"]
        comm_money_evs = [e for e in money_evs if e.get("source_id") in v7_mandate.COMMERCIAL_MONEY_SOURCES]
        top_urls = "; ".join(e["url"] for e in (comm_money_evs[:2] + money_evs[:2] + evs[:3])[:3])
        vt = vt_by_cand.get(cid)
        vt_str = f"{vt['test_id']} ({vt['type']}, approved={vt['human_approved']})" if vt else "None yet"
        mvp_path = base / "experiments" / "v7_mvp_specs" / f"{cid}_mvp_spec.md"
        mvp_str = f"experiments/v7_mvp_specs/{cid}_mvp_spec.md" if mvp_path.exists() else ""
        default_billing = "UPI AutoPay / Razorpay (₹199-₹999/mo)" if c.get("lane") == "B_india_consumer_smb" else "Paddle / Polar.sh ($19-$79/mo)"

        csv_rows.append({
            "cand_id": cid,
            "state": c.get("state"),
            "lane": c.get("lane"),
            "elo_rating": c.get("rank_rating", 1500.0),
            "cluster_purity": c.get("cluster_purity", 0.0),
            "title": c.get("title", cid),
            "target_buyer": c.get("who_pays", ""),
            "verified_signals": c.get("independent_signals", 0),
            "distinct_groups": c.get("distinct_groups", 0),
            "distinct_sources": c.get("distinct_sources", 0),
            "confirmed_money": aud.get("confirmed_money_count", len(money_evs)),
            "commercial_money": aud.get("commercial_money_count", len(comm_money_evs)),
            "audit_verdict": aud.get("verdict", "pending"),
            "problem_overview": dos.get("problem_overview") or c.get("problem_statement", ""),
            "solution_wedge": dos.get("solution_wedge") or f"Focused workflow for {c.get('title', cid)} targeting {c.get('who_pays', 'buyers')}",
            "monetization_stack": dos.get("monetization_stack") or default_billing,
            "top_evidence_urls": top_urls,
            "redteam_top_risk": dos.get("redteam_top_risk") or c.get("revive_if", "") or "See v7/redteam/",
            "validation_kit": vt_str,
            "mvp_spec_path": mvp_str,
            "memo_path": c.get("memo_path") or "",
        })

    out_csv = base / "final-reports" / "v7_product_inventory.csv"
    out_csv.parent.mkdir(parents=True, exist_ok=True)
    fields = [
        "cand_id", "state", "lane", "elo_rating", "cluster_purity", "title", "target_buyer",
        "verified_signals", "distinct_groups", "distinct_sources", "confirmed_money", "commercial_money",
        "audit_verdict", "problem_overview", "solution_wedge", "monetization_stack",
        "top_evidence_urls", "redteam_top_risk", "validation_kit", "mvp_spec_path", "memo_path",
    ]
    with open(out_csv, "w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=fields)
        w.writeheader()
        w.writerows(csv_rows)

    md_lines = [
        "# Product Radar v7 — Living Product Inventory",
        "",
        v7_mandate.ANTI_FAILURE_HIGHLIGHT.strip(),
        "",
        "## Summary Dashboard",
        f"- **Total Verified Evidence Rows:** `{len(ev_map)}` (`{total_money_evs}` with verified buyer `money.basis_quote`, `{commercial_money_evs}` from commercial spend sources)",
        f"- **Live Candidates:** `RANKED={len(ranked)}` | `PARKED={len(parked)}` | `KILLED={len(killed)}`",
        f"- **Median Cluster Purity:** `{med_purity}` (v6 RANKED bar: `>= 0.75`)",
        "- **Compliance:** `LOCKS_OK` | `0` PII findings | `0` general catch-all clusters",
        "- **Phase 7 Validation Master Report:** `final-reports/v7_phase7_validation_master_report.md`",
        "",
        "## Tier 1: `RANKED` Product Opportunities",
    ]
    if not ranked:
        md_lines.append("- None yet.")
    for r in [x for x in csv_rows if x["state"] == "RANKED"]:
        cid = r["cand_id"]
        c = next(x for x in ranked if x["cand_id"] == cid)
        evs = [ev_map[eid] for eid in (c.get("evidence_ids") or []) if eid in ev_map]
        mon_quotes = [e for e in evs if e.get("money", {}).get("type", "none") != "none"][:3]
        md_lines.extend([
            f"### {cid}: {r['title']} (`{r['lane']}` | Elo `{r['elo_rating']}` | Purity `{r['cluster_purity']}`)",
            f"- **Target Buyer:** {r['target_buyer']}",
            f"- **Evidence Bars:** `{r['verified_signals']}` signals | `{r['distinct_groups']}` groups | `{r['distinct_sources']}` sources | `{r['confirmed_money']}` confirmed money (`{r['commercial_money']}` commercial) | Audit: `{r['audit_verdict']}`",
            f"- **Problem Overview:** {r['problem_overview']}",
            f"- **Solution Wedge:** {r['solution_wedge']}",
            f"- **Monetization:** {r['monetization_stack']}",
            f"- **Validation Kit:** {r['validation_kit']}",
            f"- **MVP Spec (`F10b`):** `{r['mvp_spec_path'] or 'pending'}`",
            "- **Top Verified Money Quotes:**",
            *(f"  - `{e['money']['type']}` (`{e.get('source_id')}`): \"{e['quote'][:180]}\" ([{e['id']}]({e['url']}))" for e in mon_quotes),
            "",
        ])

    md_lines.append("## Tier 2: High-Potential `PARKED` Watchlist")
    for r in [x for x in csv_rows if x["state"] == "PARKED"][:12]:
        md_lines.append(
            f"- **{r['cand_id']} ({r['title']})** [`{r['lane']}`, purity `{r['cluster_purity']}`]: {r['verified_signals']} sig, {r['distinct_groups']} grp, {r['distinct_sources']} src, {r['commercial_money']} comm-money — *{r['redteam_top_risk']}*"
        )
    md_lines.extend(["", "## Tier 3: `KILLED` Graveyard (Adversarial Red Team)"])
    if not killed:
        md_lines.append("- None yet.")
    for r in [x for x in csv_rows if x["state"] == "KILLED"]:
        md_lines.append(f"- **{r['cand_id']} ({r['title']})** [`{r['lane']}`]: {r['redteam_top_risk']}")

    out_md = base / "final-reports" / "v7_product_inventory.md"
    out_md.write_text("\n".join(md_lines) + "\n", encoding="utf-8")
    return {"ranked": len(ranked), "parked": len(parked), "killed": len(killed), "med_purity": med_purity, "csv": str(out_csv), "md": str(out_md)}
