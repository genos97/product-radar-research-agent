"""
Product Radar v8 Living Thesis Inventory Generator.
Merges v8/theses/theses.jsonl + v8/theses/*_audit.json + v8/archive/map_elites.json.
"""

import csv
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import ledger  # noqa: E402
import v8_mandate  # noqa: E402


def update_inventory(base: Path) -> dict:
    theses = list(ledger.read_latest_by_id(base / "v8" / "theses" / "theses.jsonl", id_field="thesis_id").values())
    ev_map = ledger.read_latest_by_id(base / "v8" / "evidence.jsonl", id_field="id")
    clusters = list(ledger.read_latest_by_id(base / "v8" / "clusters" / "clusters.jsonl", id_field="cluster_id").values())

    audits = {}
    for ap in (base / "v8" / "theses").glob("*_audit.json"):
        try:
            d = json.loads(ap.read_text(encoding="utf-8"))
            audits[d["thesis_id"]] = d
        except Exception:
            pass

    ranked = sorted([t for t in theses if t.get("state") == "RANKED"], key=lambda x: float(x.get("elo_rating", 1200)), reverse=True)
    stair = sorted([t for t in theses if t.get("state") == "STAIR-STEP"], key=lambda x: float(x.get("elo_rating", 1200)), reverse=True)
    parked = [t for t in theses if t.get("state") == "PARKED"]
    killed = [t for t in theses if t.get("state") == "KILLED"]

    rows = []
    for t in ranked + stair + parked + killed:
        tid = t["thesis_id"]
        ea = audits.get(tid, {})
        mr = t.get("market_reality", {})
        rows.append({
            "thesis_id": tid, "state": t.get("state"), "ceiling_class": t.get("ceiling_class", "unknown"),
            "buyer_type": t.get("buyer_type"), "business_model": t.get("business_model"),
            "elo_rating": t.get("elo_rating", 1200.0), "multiplicative_score": t.get("multiplicative_score", 0.0),
            "modes": "+".join(t.get("modes") or []), "n_signals": len(t.get("evidence_ids") or []),
            "novelty_score": t.get("novelty_score", 0.0),
            "title": t.get("title"), "wedge": ea.get("wedge") or t.get("wedge"),
            "tripped_tests": ";".join(t.get("tripped_tests") or []),
            "decision_reason": ea.get("audit_note") or t.get("decision_reason", ""),
        })

    out_csv = base / "final-reports" / "v8_thesis_inventory.csv"
    out_csv.parent.mkdir(parents=True, exist_ok=True)
    fields = ["thesis_id", "state", "ceiling_class", "buyer_type", "business_model", "elo_rating", "multiplicative_score", "modes", "n_signals", "novelty_score", "title", "wedge", "tripped_tests", "decision_reason"]
    with open(out_csv, "w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=fields)
        w.writeheader()
        w.writerows(rows)

    md = [
        "# Product Radar v8 — Living Opportunity Thesis Inventory",
        "",
        v8_mandate.ANTI_FAILURE_HIGHLIGHT.strip(),
        "",
        "## Summary Dashboard",
        f"- **Verified Evidence Rows:** `{len(ev_map)}` | **Open Clusters:** `{len(clusters)}` (`{sum(1 for c in clusters if c.get('is_novel_outside_16'))}` novel outside old 16 verticals)",
        f"- **Theses:** `RANKED={len(ranked)}` | `STAIR-STEP={len(stair)}` | `PARKED={len(parked)}` | `KILLED={len(killed)}`",
        "",
        "## Tier 1: `RANKED` Theses (Big & Winnable)",
    ]
    if not ranked:
        md.append("- None yet.")
    for t in ranked:
        tid = t["thesis_id"]
        ea = audits.get(tid, {})
        md.extend([
            f"### {tid}: {t['title']} (`{t.get('ceiling_class')}` | Elo `{t.get('elo_rating')}` | Score `{t.get('multiplicative_score')}`)",
            f"- **Modes:** `{'+'.join(t.get('modes') or [])}` | **Signals:** `{len(t.get('evidence_ids') or [])}` | **Why Not a Niche:** {t.get('decision_reason')}",
            f"- **Wedge:** {ea.get('wedge') or t.get('wedge')}",
            f"- **Channel:** {ea.get('channel') or t.get('channel')}",
            "",
        ])

    md.append("## Tier 2: `STAIR-STEP` Theses (Real Beachheads & Freemium Micro-Tools)")
    if not stair:
        md.append("- None yet.")
    for t in stair[:12]:
        md.append(f"- **{t['thesis_id']} ({t['title']})** [`{t.get('ceiling_class')}`, `{t.get('business_model')}`, modes=`{'+'.join(t.get('modes') or [])}`, Elo `{t.get('elo_rating')}`]: {t.get('decision_reason')}")

    md.append("\n## Tier 3: `PARKED` & `KILLED`")
    for t in parked[:8] + killed[:8]:
        md.append(f"- `{t.get('state')}` **{t['thesis_id']} ({t['title']})**: {t.get('decision_reason')}")

    out_md = base / "final-reports" / "v8_thesis_inventory.md"
    out_md.write_text("\n".join(md) + "\n", encoding="utf-8")
    return {"ranked": len(ranked), "stair_step": len(stair), "parked": len(parked), "killed": len(killed), "csv": str(out_csv), "md": str(out_md)}
