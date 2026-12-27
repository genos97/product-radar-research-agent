"""
Postmortem & Process Engineer (F12) for Product Radar v4 (§8.3).
Audits run failures, proposes <=2 single-component experiments, writes an
explicit argue_against critique of the top proposal, and emits next_run_brief.md.
"""

import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import ledger  # noqa: E402


def run_f12(base: Path, run_id: str, staged_dir: Path) -> dict:
    run_dir = base / "runs" / run_id
    jrep_path = run_dir / "judge_report.json"
    aud_path = run_dir / "f8_audits.json"
    jrep = json.loads(jrep_path.read_text(encoding="utf-8")) if jrep_path.exists() else {}
    auds = json.loads(aud_path.read_text(encoding="utf-8")) if aud_path.exists() else {}

    failures = []
    for cid, ar in auds.items():
        if ar.get("verdict") != "pass":
            failures.append(f"Audit `{ar.get('verdict')}` on {cid}: unverified={ar.get('unverified_claims', [])}")
        if ar.get("confirmed_money_count", 0) < 3:
            failures.append(f"Low confirmed money ({ar.get('confirmed_money_count', 0)}<3) on {cid} [source/miner depth]")

    if jrep.get("order_swap_consistency", 1.0) < 0.8:
        failures.append(f"Judge swap consistency {jrep.get('order_swap_consistency')} < 0.8 [reasoning]")

    beliefs_map = ledger.load_beliefs(base).get("beliefs", {})
    blocked_beliefs = [bid for bid, b in beliefs_map.items() if b.get("test_status") == "blocked_missing_data"]

    proposals = [
        {
            "id": f"PROP-{run_id}-01",
            "component": "miner_query_family",
            "hypothesis": "Adding money-explicit query suffixes ('pricing', 'paid', 'cost') increases confirmed_money_count >= 3.",
            "argue_against": "Strongest reason it fails: pricing threads often attract vendor self-promotion rather than genuine buyer pain, lowering on_topic precision.",
        },
        {
            "id": f"PROP-{run_id}-02",
            "component": "investigator_sources",
            "hypothesis": "Querying StackExchange + WordPress RSS on every B2B candidate guarantees >= 3 distinct sources.",
            "argue_against": "Strongest reason it fails: non-developer B2B niches may have zero StackOverflow coverage, wasting rate-limit budget.",
        },
    ][:2]

    brief_lines = [
        f"# Next Run Brief ({run_id})",
        "",
        "## 1. What Went Wrong (with IDs)",
        *(f"- {f}" for f in (failures or ["No audit or swap-consistency failures in this cycle."])),
        "",
        "## 2. Blocked Beliefs (`blocked_missing_data`)",
        *(f"- {b}" for b in (blocked_beliefs or ["None currently blocked."])),
        "",
        "## 3. Top Proposed Experiments (<= 2, single-component)",
    ]
    for p in proposals:
        brief_lines.append(f"- **{p['id']}** (`{p['component']}`): {p['hypothesis']}")
        brief_lines.append(f"  - *Argue against:* {p['argue_against']}")
    brief_lines.extend([
        "",
        "## 4. What I'm Least Sure About",
        "- Whether current allowed APIs yield enough explicit pricing/spend quotes (`basis_quote`) without Reddit/G2.",
        "",
    ])
    brief_path = run_dir / "next_run_brief.md"
    brief_path.write_text("\n".join(brief_lines), encoding="utf-8")
    return {"brief_path": str(brief_path), "failures_logged": len(failures), "proposals": len(proposals)}
