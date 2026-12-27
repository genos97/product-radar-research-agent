"""Postmortem & Process Engineer (F12) for Product Radar v5."""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import ledger  # noqa: E402


def run_f12(base: Path, run_id: str, staged_dir: Path) -> dict:
    run_dir = base / "runs" / run_id
    jrep = json.loads((run_dir / "judge_report.json").read_text(encoding="utf-8")) if (run_dir / "judge_report.json").exists() else {}
    auds = json.loads((run_dir / "f8_audits.json").read_text(encoding="utf-8")) if (run_dir / "f8_audits.json").exists() else {}

    failures = []
    for cid, ar in auds.items():
        if ar.get("verdict") != "pass":
            failures.append(f"Audit `{ar.get('verdict')}` on {cid}: purity={ar.get('cluster_purity')}, money={ar.get('confirmed_money_count')}")
        if ar.get("confirmed_money_count", 0) < 3:
            failures.append(f"Low confirmed money ({ar.get('confirmed_money_count', 0)}<3) on {cid}")

    if jrep.get("order_swap_consistency", 1.0) < 0.8:
        failures.append(f"Judge swap consistency {jrep.get('order_swap_consistency')} < 0.8")

    proposals = [
        {
            "id": f"PROP-{run_id}-01",
            "component": "pain_classifier",
            "hypothesis": "Filtering out neutral technical Q&A with no explicit pain/cost signal improves precision_pain.",
            "argue_against": "Risk: overly strict pain-keyword matching may drop subtle B2B workflow friction descriptions.",
        },
        {
            "id": f"PROP-{run_id}-02",
            "component": "lane_b_sources",
            "hypothesis": "Adding India WordPress support RSS (woo-razorpay, shiprocket, woo-gst) raises Lane B confirmed money & source diversity.",
            "argue_against": "Risk: plugin support threads may focus on PHP configuration bugs rather than willingness to pay.",
        },
    ]

    brief_lines = [
        f"# v5 Next Run Brief ({run_id})",
        "",
        "## 1. What Went Wrong (with IDs)",
        *(f"- {f}" for f in (failures or ["All audited candidates passed v5 purity and money bars."])),
        "",
        "## 2. Top Proposed Experiments (<= 2, single-component)",
    ]
    for p in proposals:
        brief_lines.append(f"- **{p['id']}** (`{p['component']}`): {p['hypothesis']}")
        brief_lines.append(f"  - *Argue against:* {p['argue_against']}")
    brief_path = run_dir / "next_run_brief.md"
    brief_path.write_text("\n".join(brief_lines) + "\n", encoding="utf-8")
    return {"brief_path": str(brief_path), "failures_logged": len(failures), "proposals": len(proposals)}
