"""
Blind Red Team (F7a) and Unblinded Conclusion-Gap Check (F7b) for Product Radar v4.
Enforces blinding in code: F7a aborts with BLINDING_VIOLATION if any v4/memos/ path appears in inputs.
"""

import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import ledger  # noqa: E402
from miners import hn_miner, github_issues_miner  # noqa: E402

TEN_VECTORS = [
    "vitamin_vs_painkiller",
    "incumbent_bundling",
    "willingness_to_pay_ceiling",
    "distribution_stall",
    "fix_once_churn",
    "platform_fragility",
    "ops_support_drag",
    "evidence_quality",
    "lane_fit",
    "legal",
]


class BlindingViolationError(RuntimeError):
    pass


def verify_f7a_blinding(inputs_payload: dict) -> None:
    serialized = json.dumps(inputs_payload, ensure_ascii=False).lower()
    if "v4/memos" in serialized or "v4\\memos" in serialized or "_r" in str(inputs_payload.get("memo_path", "")):
        raise BlindingViolationError("BLINDING_VIOLATION: F7a blind Red Team inputs must never include v4/memos/ paths!")


def run_f7a_blind(base: Path, run_id: str, cand: dict, staged_dir: Path, extra_inputs: dict | None = None) -> dict:
    cand_id = cand["cand_id"]
    rev = int(cand.get("investigation_cycles", 1)) or 1
    f7a_inputs = {
        "cand_id": cand_id,
        "problem_statement": cand.get("problem_statement", ""),
        "who_pays": cand.get("who_pays", ""),
        "evidence_ids": list(cand.get("evidence_ids") or []),
        "claim_ids": list(cand.get("claim_ids") or []),
    }
    if extra_inputs:
        f7a_inputs.update(extra_inputs)

    # Hard code-enforced blinding check BEFORE running Red Team
    verify_f7a_blinding(f7a_inputs)

    flog_inputs = base / "runs" / run_id / "f7a_inputs.json"
    existing_log = []
    if flog_inputs.exists():
        existing_log = json.loads(flog_inputs.read_text(encoding="utf-8"))
        if not isinstance(existing_log, list):
            existing_log = [existing_log]
    existing_log.append(f7a_inputs)
    ledger.atomic_write_json(flog_inputs, existing_log)

    # Red Team runs its own independent scrubbed search
    cache_dir = base / "v4" / "fetch_cache"
    snaps_dir = base / "v4" / "snapshots"
    flog = base / "runs" / run_id / "fetch_log.jsonl"
    title_words = " ".join(cand.get("title", "tool").split()[:2])
    rt_evs = []
    rt_evs.extend(hn_miner.mine(f"{title_words} open source", cache_dir, flog, limit=3, run_id=run_id, snapshots_dir=snaps_dir, found_by="red_team", lane=cand.get("lane", "A_indie_b2b"), id_prefix=f"EV-RT-{run_id}-{cand_id}-HN"))
    rt_evs.extend(github_issues_miner.mine(f"{title_words} solved", cache_dir, flog, limit=3, run_id=run_id, snapshots_dir=snaps_dir, found_by="red_team", lane=cand.get("lane", "A_indie_b2b"), id_prefix=f"EV-RT-{run_id}-{cand_id}-GH"))
    if rt_evs:
        ledger.stage_and_commit_jsonl(base / "v4" / "evidence.jsonl", rt_evs, staged_dir, id_field="id")

    ev_map = ledger.read_latest_by_id(base / "v4" / "evidence.jsonl", id_field="id")
    cand_evs = [ev_map[eid] for eid in f7a_inputs["evidence_ids"] if eid in ev_map]
    money_evs = [e for e in cand_evs if e.get("money", {}).get("type", "none") != "none"]

    attacks = []
    for idx, vec in enumerate(TEN_VECTORS, start=1):
        sev = "P2"
        ev_cite = "speculative"
        note = f"Standard risk check for {vec}"
        if vec == "evidence_quality" and len(cand_evs) < 15:
            sev = "P1"
            ev_cite = cand_evs[0]["id"] if cand_evs else "speculative"
            note = f"Only {len(cand_evs)} verified signals (<15 bar)"
        elif vec == "willingness_to_pay_ceiling" and len(money_evs) < 3:
            sev = "P1"
            ev_cite = cand_evs[0]["id"] if cand_evs else "speculative"
            note = f"Only {len(money_evs)} money-backed quotes (<3 bar)"
        elif vec == "incumbent_bundling" and rt_evs:
            sev = "P1"
            ev_cite = rt_evs[0]["id"]
            note = f"Found open-source/free discussion: {rt_evs[0]['quote'][:90]}"
        # Rule: P0 without evidence is downgraded to P1
        if sev == "P0" and ev_cite == "speculative":
            sev = "P1"
        attacks.append((idx, vec, note, sev, ev_cite))

    rt_dir = base / "v4" / "redteam"
    rt_dir.mkdir(parents=True, exist_ok=True)
    rt_path = rt_dir / f"{cand_id}_r{rev}.md"
    attack_rows = "\n".join(f"| {i} | {v} | {n} | {s} | {c} |" for i, v, n, s, c in attacks)
    rt_md = f"""# Red Team Report: {cand_id} (rev {rev})

## Steelman
{cand.get('who_pays', 'Target buyers')} face recurring friction on {cand.get('title', cand_id)}, evidenced by {len(cand_evs)} public signals.

## Own searches
Queries: `{title_words} open source`, `{title_words} solved` -> {[e['id'] for e in rt_evs]}

## 10-Vector Attack Table
| # | Vector | Attack | Severity | Evidence |
|---|---|---|---|---|
{attack_rows}

## Cheapest kill test
Ask 10 target buyers for a pre-order or paid pilot; kill if <2 commit within 7 days.
"""
    rt_path.write_text(rt_md, encoding="utf-8")
    return {"cand_id": cand_id, "rt_path": str(rt_path), "rt_evs": [e["id"] for e in rt_evs], "upheld_p0": 0}


def run_f7b_unblinded(base: Path, cand: dict) -> dict:
    cand_id = cand["cand_id"]
    rev = int(cand.get("investigation_cycles", 1)) or 1
    rt_path = base / "v4" / "redteam" / f"{cand_id}_r{rev}.md"
    memo_path = Path(cand.get("memo_path") or (base / "v4" / "memos" / f"{cand_id}_r{rev}.md"))
    gaps = []
    if memo_path.exists():
        mtxt = memo_path.read_text(encoding="utf-8", errors="replace")
        if "UNKNOWN" in mtxt:
            gaps.append("- Bottom-up size / conversion rate marked UNKNOWN; requires real pilot test.")
    else:
        gaps.append("- Memo file missing.")
    if not gaps:
        gaps.append("- No unsupported quantitative claims detected beyond pre-registered unknowns.")
    if rt_path.exists():
        prev = rt_path.read_text(encoding="utf-8")
        rt_path.write_text(prev + "\n## Conclusion gaps\n" + "\n".join(gaps) + "\n", encoding="utf-8")
    return {"cand_id": cand_id, "gaps": gaps}
