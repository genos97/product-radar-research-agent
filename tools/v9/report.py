"""Weekly Brief & Part 8 Honest Report Writer for Product Radar v9."""

import argparse
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import funnel_learner  # noqa: E402
import validate  # noqa: E402


def write_weekly_brief(base: Path, run_id: str) -> dict:
    num = run_id.replace("v9_run_", "")
    out_p = base / "final-reports" / f"v9_weekly_brief_{num}.md"
    out_p.parent.mkdir(parents=True, exist_ok=True)

    waves_p = base / "v9" / "waves" / f"{run_id}_waves.json"
    theses_p = base / "v9" / "theses" / f"{run_id}_theses.json"
    bkit_p = base / "v9" / "kits" / f"{run_id}_build_kit.json"
    tkit_p = base / "v9" / "kits" / f"{run_id}_test_kit.json"
    rt_p = base / "v9" / "redteam" / f"{run_id}_redteam.json"
    pw_p = base / "runs" / run_id / "pairwise_summary.json"
    sh_p = base / "runs" / run_id / "source_health_report.json"

    waves = json.loads(waves_p.read_text(encoding="utf-8")).get("cards", []) if waves_p.exists() else []
    theses = json.loads(theses_p.read_text(encoding="utf-8")).get("theses", []) if theses_p.exists() else []
    bkit = json.loads(bkit_p.read_text(encoding="utf-8")) if bkit_p.exists() else {}
    tkit = json.loads(tkit_p.read_text(encoding="utf-8")) if tkit_p.exists() else {}
    rt = json.loads(rt_p.read_text(encoding="utf-8")).get("reviews", []) if rt_p.exists() else []
    pw = json.loads(pw_p.read_text(encoding="utf-8")) if pw_p.exists() else {}
    sh = json.loads(sh_p.read_text(encoding="utf-8")) if sh_p.exists() else {}
    ok8, part8 = validate.check_part8(base, run_id)
    fun = funnel_learner.analyze_funnels(base)

    lines = [
        f"# Product Radar v9 — Weekly Brief ({run_id})",
        "",
        "## 1. Track W: Top Wave Cards (Agent-Reasoned, Free-Default Checked)",
    ]
    for c in [x for x in waves if not str(x.get("status", "")).startswith("KILL")][:3]:
        lines.extend([
            f"### {c['card_id']}: {c['format']} (`{c['pattern']}` | Score `{c.get('score', {}).get('total', 'NA')}`)",
            f"- **Input they have:** {c.get('input_they_have')}",
            f"- **DIY friction:** {c.get('diy_friction', {}).get('minutes')}m across {len(c.get('diy_friction', {}).get('tutorial_urls', []))} tutorials",
            f"- **Free defaults checked (`>=3`):** " + "; ".join(f"{a['name']} ({a['url']})" for a in c.get("free_defaults", [])),
            f"- **Gap & Share loop:** {c.get('gap')} | Loop: {c.get('share_loop')}",
            f"- **Payment trigger & price anchor:** {c.get('payment_trigger')} (`{c.get('price_anchor', {}).get('value')} {c.get('price_anchor', {}).get('unit')}`)",
            "",
        ])

    if bkit or tkit:
        lines.extend([
            "## 2. Top Wave Build Kit (`<=7` Days) & Test Kit",
            f"- **Target Card:** `{bkit.get('card_id') or tkit.get('card_id')}` (`{bkit.get('days_needed', 'NA')}` days)",
            f"- **Celera stack reused:** {', '.join(bkit.get('celera_components_reused', []))}",
            f"- **Test price & prelaunch honesty:** `{tkit.get('price')}` | {tkit.get('prelaunch_disclosure')}",
            "",
        ])

    lines.append("## 3. Track B: Coherent B2B Theses (Free Defaults & Explicit Spend First)")
    for t in theses[:4]:
        lines.extend([
            f"### {t['thesis_id']}: {t['title']} (`{t['state']}`)",
            f"- **Buyer & Job:** `{t['buyer_role']}` -> {t['job']}",
            f"- **Explicit spend quotes (`>=2`):** `{len(t.get('explicit_spend_quotes', []))}` | **Free defaults checked:** `{len(t.get('free_defaults_checked', []))}`",
            f"- **Cited ceiling:** `{t.get('annual_ceiling_usd', 'UNKNOWN')}`",
            "",
        ])

    lines.extend([
        "## 4. Red Team, Real Pairwise Swap & Source Health",
        f"- **Red-Team live counter-evidence reviews:** `{len(rt)}`",
        f"- **Real Pairwise Swap Consistency (`AB` vs `BA`):** `{pw.get('order_swap_consistency', 'NA')}` (`{pw.get('consistent', 0)}/{pw.get('total_pairs', 0)}`, disagreements=`{pw.get('disagreements', 0)}`)",
        f"- **Source counts:** `{sh.get('counts', {})}` | **Flagged disabled:** `{sh.get('flagged_disabled', [])}`",
        "",
        "## 5. Part 8 Honest Acceptance Status & Owner Spot-Check URLs",
        f"- **Automated Tests 1 to 3:** `{'PASS' if ok8 else 'FAIL'}` (`errors={part8.get('errors')}`)",
        "- **Owner Spot-Check URLs (open 2 links to verify free defaults):**",
    ])
    for sc in part8.get("owner_spot_check_urls", []):
        lines.append(f"  - `{sc['card_id']}` **{sc['name']}**: {sc['url']} -> claims: *{sc['claimed_output']}*")
    lines.extend([
        f"- **Owner Test 4 (Taste calibration files):** `{part8.get('owner_test_4_taste_files', 0)}` (need 2 weekly cycles)",
        f"- **Owner Tests 5 & 6 (Measured test funnels):** `{fun['completed_tests']}` ({fun['proposal']})",
    ])

    out_p.write_text("\n".join(lines) + "\n", encoding="utf-8")
    return {"report_path": str(out_p), "part8_ok": ok8}


def main() -> int:
    ap = argparse.ArgumentParser(description="Product Radar v9 Weekly Brief Writer")
    ap.add_argument("--base", type=Path, default=Path("."))
    ap.add_argument("--run-id", required=True)
    args = ap.parse_args()
    print(json.dumps(write_weekly_brief(args.base, args.run_id), indent=2))
    return 0


if __name__ == "__main__":
    sys.exit(main())
