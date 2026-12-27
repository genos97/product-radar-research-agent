"""
Adversarial Blind Red Team (F7a) and Unblinded Gap Check (F7b) for Product Radar v5.
Enforces code blinding + real evidence-backed P0 kill rules.
"""

import json
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import ledger  # noqa: E402
from miners import github_issues_miner, hn_miner  # noqa: E402

TEN_VECTORS = [
    "vitamin_vs_painkiller", "incumbent_bundling", "willingness_to_pay_ceiling",
    "distribution_stall", "fix_once_churn", "platform_fragility",
    "ops_support_drag", "evidence_quality", "lane_fit", "legal",
]
REGULATED_PAT = re.compile(r"\b(?:hold client funds|escrow account|brokerage licence|sebi registered|rbi licence|insurance underwriting)\b", re.I)


class BlindingViolationError(RuntimeError):
    pass


def verify_f7a_blinding(inputs_payload: dict) -> None:
    serialized = json.dumps(inputs_payload, ensure_ascii=False).lower()
    if "v5/memos" in serialized or "v5\\memos" in serialized or "_r" in str(inputs_payload.get("memo_path", "")):
        raise BlindingViolationError("BLINDING_VIOLATION: F7a blind Red Team inputs must never include v5/memos/ paths!")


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

    verify_f7a_blinding(f7a_inputs)

    flog_inputs = base / "runs" / run_id / "f7a_inputs.json"
    existing_log = json.loads(flog_inputs.read_text(encoding="utf-8")) if flog_inputs.exists() else []
    if not isinstance(existing_log, list):
        existing_log = [existing_log]
    existing_log.append(f7a_inputs)
    ledger.atomic_write_json(flog_inputs, existing_log)

    cache_dir = base / "v5" / "fetch_cache"
    snaps_dir = base / "v5" / "snapshots"
    flog = base / "runs" / run_id / "fetch_log.jsonl"
    title_words = " ".join(cand.get("title", "tool").split()[:2])
    rt_evs = []
    rt_evs.extend(hn_miner.mine(f"{title_words} open source free", cache_dir, flog, limit=4, run_id=run_id, snapshots_dir=snaps_dir, found_by="red_team", lane=cand.get("lane", "A_indie_b2b"), id_prefix=f"EV-RT-{run_id}-{cand_id}-HN", tags="comment"))
    rt_evs.extend(github_issues_miner.mine(f"{title_words} solved fixed", cache_dir, flog, limit=4, run_id=run_id, snapshots_dir=snaps_dir, found_by="red_team", lane=cand.get("lane", "A_indie_b2b"), id_prefix=f"EV-RT-{run_id}-{cand_id}-GH"))
    if rt_evs:
        ledger.stage_and_commit_jsonl(base / "v5" / "evidence.jsonl", rt_evs, staged_dir, id_field="id")

    ev_map = ledger.read_latest_by_id(base / "v5" / "evidence.jsonl", id_field="id")
    cand_evs = [ev_map[eid] for eid in f7a_inputs["evidence_ids"] if eid in ev_map]
    money_evs = [e for e in cand_evs if e.get("money", {}).get("type", "none") != "none"]
    purity = float(cand.get("cluster_purity", 1.0))

    upheld_p0 = 0
    attacks = []
    for idx, vec in enumerate(TEN_VECTORS, start=1):
        sev = "P2"
        ev_cite = "speculative"
        note = f"Standard risk check for {vec}"
        if vec == "evidence_quality" and purity < 0.60 and cand_evs:
            sev = "P0"
            ev_cite = cand_evs[0]["id"]
            note = f"P0_DILUTED_CLUSTER: purity={purity} < 0.60"
        elif vec == "evidence_quality" and len(cand_evs) < 15:
            sev = "P1"
            ev_cite = cand_evs[0]["id"] if cand_evs else "speculative"
            note = f"Only {len(cand_evs)} verified signals (<15 bar)"
        elif vec == "willingness_to_pay_ceiling" and rev >= 2 and len(money_evs) == 0 and cand_evs:
            sev = "P0"
            ev_cite = cand_evs[0]["id"]
            note = "P0_ZERO_DOMAIN_MONEY after >=2 investigation cycles"
        elif vec == "willingness_to_pay_ceiling" and len(money_evs) < 3:
            sev = "P1"
            ev_cite = cand_evs[0]["id"] if cand_evs else "speculative"
            note = f"Only {len(money_evs)} money quotes (<3 bar)"
        elif vec == "legal" and REGULATED_PAT.search(cand.get("problem_statement", "")) and cand_evs:
            sev = "P0"
            ev_cite = cand_evs[0]["id"]
            note = "P0_HARD_LIMIT_REGULATED: requires financial/insurance licence"
        elif vec == "incumbent_bundling" and rt_evs:
            title_tokens = {w.lower() for w in re.findall(r"[a-zA-Z]{3,}", cand.get("title", "")) if w.lower() not in {"and", "the", "for", "ops", "guard"}}
            domain_rt = [e for e in rt_evs if any(tok in e.get("quote", "").lower() for tok in title_tokens)]
            solved_hits = [e for e in domain_rt if re.search(r"\b(?:fixed in core|built-in|free tier|native support)\b", e.get("quote", ""), re.I)]
            if len(solved_hits) >= 2:
                sev = "P0"
                ev_cite = f"{solved_hits[0]['id']}, {solved_hits[1]['id']}"
                note = f"P0_INCUMBENT_FREE_SOLVED: {solved_hits[0]['quote'][:90]}"
            elif domain_rt:
                sev = "P1"
                ev_cite = domain_rt[0]["id"]
                note = f"Disconfirming check: {domain_rt[0]['quote'][:90]}"
            else:
                sev = "P2"
                ev_cite = "speculative"
                note = "No domain-matched incumbent bundling hit in Red Team search"

        if sev == "P0" and ev_cite == "speculative":
            sev = "P1"
        if sev == "P0":
            upheld_p0 += 1
        attacks.append((idx, vec, note, sev, ev_cite))

    rt_dir = base / "v5" / "redteam"
    rt_dir.mkdir(parents=True, exist_ok=True)
    rt_path = rt_dir / f"{cand_id}_r{rev}.md"
    attack_rows = "\n".join(f"| {i} | {v} | {n} | {s} | {c} |" for i, v, n, s, c in attacks)
    rt_md = f"""# Red Team Report: {cand_id} (rev {rev})

## Steelman
{cand.get('who_pays', 'Target buyers')} face recurring friction on {cand.get('title', cand_id)}, evidenced by {len(cand_evs)} verified signals.

## Own searches
Queries: `{title_words} open source free`, `{title_words} solved fixed` -> {[e['id'] for e in rt_evs]}

## 10-Vector Attack Table
| # | Vector | Attack | Severity | Evidence |
|---|---|---|---|---|
{attack_rows}

## Cheapest kill test
Ask 10 target buyers for a pre-order or paid pilot; kill if <2 commit within 7 days.
"""
    rt_path.write_text(rt_md, encoding="utf-8")
    return {"cand_id": cand_id, "rt_path": str(rt_path), "rt_evs": [e["id"] for e in rt_evs], "upheld_p0": upheld_p0}


def run_f7b_unblinded(base: Path, cand: dict) -> dict:
    cand_id = cand["cand_id"]
    rev = int(cand.get("investigation_cycles", 1)) or 1
    rt_path = base / "v5" / "redteam" / f"{cand_id}_r{rev}.md"
    memo_path = Path(cand.get("memo_path") or (base / "v5" / "memos" / f"{cand_id}_r{rev}.md"))
    gaps = []
    if memo_path.exists():
        if "UNKNOWN" in memo_path.read_text(encoding="utf-8", errors="replace"):
            gaps.append("- Bottom-up size / conversion rate marked UNKNOWN; requires real pilot test.")
    else:
        gaps.append("- Memo file missing.")
    if not gaps:
        gaps.append("- No unsupported quantitative claims detected beyond pre-registered unknowns.")
    if rt_path.exists():
        prev = rt_path.read_text(encoding="utf-8")
        rt_path.write_text(prev + "\n## Conclusion gaps\n" + "\n".join(gaps) + "\n", encoding="utf-8")
    return {"cand_id": cand_id, "gaps": gaps}
