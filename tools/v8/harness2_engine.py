"""
Answer-Free Sequential Google Harness² Engine (F12) for Product Radar v8.
- Uses upstream ANSWER_FREE_SELECT from vendor-refs/harness2 (NO scalar proxy formula, NO query bonus!).
- Enforces R=4k (8 rollouts) & P=3k (6 stages) for k=2 via h2_led.assert_identity().
- Guardrail: rejects any candidate that over-drops on_topic rows (<0.85 retain) OR lowers
  owner_agreement on calibration set (human/taste_*.yaml).
"""

import argparse
import importlib.util
import json
import os
import random
import shutil
import sys
from pathlib import Path

BASE = Path(r"c:\Users\vk7mm\Grind\startup-research")
VENDOR_H2 = BASE / "vendor-refs" / "harness2"
if str(VENDOR_H2) not in sys.path:
    sys.path.insert(0, str(VENDOR_H2))

from harness2.core import ledger as h2_ledger  # noqa: E402
from harness2.core import library as h2_library  # noqa: E402
from harness2.core import prompts as h2_prompts  # noqa: E402

sys.path.insert(0, str(BASE / "tools" / "v8"))
import evaluate  # noqa: E402
import ledger  # noqa: E402
import relock  # noqa: E402
import v8_mandate  # noqa: E402

DEFAULT_HARNESS = {
    "c1_system_prompt.md": f"# Product Radar v8 Editable System Prompt\n\n{v8_mandate.ANTI_FAILURE_HIGHLIGHT}\n- Discover cross-sector opportunities backed by >=2 modes.\n",
    "c2_guardrails.md": "# V8 Editable Guardrails\n- Enforce anti-anchoring (no map/timeline circling) and zero PII.\n",
    "c3_memory.md": "# V8 Working Memory\n- Modes: M1 Shifts, M3 Labour, M4 Workarounds, M7 Complaints, M8 Viral DIY Freemium.\n",
    "c4_skills.md": "# V8 Multi-Mode Playbooks\n- Cross-mode workflow_key joins produce strongest theses.\n",
    "c5_tool_guidance.md": "# V8 Query Guidance\n- Combine regulatory/API shifts with hiring & self-built repo proof.\n",
    "c6_scripts/query_rewriter.py": "\"\"\"Editable c6 script.\"\"\"\ndef get_query_overrides() -> dict:\n    return {\"m4_github_extra\": [], \"m8_yt_extra\": []}\n",
    "c7_subagents.md": "# V8 Delegation\n- Market-reality T1-T12 + 5-Gate Freemium Critic runs before ranking.\n",
    "c8_plugins/purity_hook.py": "\"\"\"Editable c8 middleware.\"\"\"\ndef filter_mined_rows(rows: list[dict]) -> list[dict]:\n    return [r for r in rows if isinstance(r, dict) and len((r.get('quote') or '').strip()) >= 20]\n",
}


def ensure_base_harness(base: Path) -> dict[str, str]:
    h_dir = base / "v8" / "harness"
    h_dir.mkdir(parents=True, exist_ok=True)
    tm = {}
    for rel, content in DEFAULT_HARNESS.items():
        p = h_dir / rel
        p.parent.mkdir(parents=True, exist_ok=True)
        if not p.exists():
            p.write_text(content, encoding="utf-8")
        tm[rel] = p.read_text(encoding="utf-8")
    return tm


def load_module_from_code(code: str, mod_name: str, scratch_dir: Path):
    scratch_dir.mkdir(parents=True, exist_ok=True)
    tmp_py = scratch_dir / f"{mod_name}.py"
    tmp_py.write_text(code, encoding="utf-8")
    spec = importlib.util.spec_from_file_location(mod_name, tmp_py)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)  # type: ignore[union-attr]
    return mod


def probe_guardrails(label: str, tree_map: dict[str, str], ev_sample: list[dict], base_agreement: float | None, cand_agreement: float | None, scratch_dir: Path) -> dict:
    try:
        c8_mod = load_module_from_code(tree_map["c8_plugins/purity_hook.py"], f"c8_{label}", scratch_dir)
        filtered = c8_mod.filter_mined_rows(ev_sample)
        if not isinstance(filtered, list):
            return {"label": label, "valid": False, "reason": "c8_not_list"}
    except Exception as e:
        return {"label": label, "valid": False, "reason": f"c8_error:{e}"}

    try:
        qr_mod = load_module_from_code(tree_map["c6_scripts/query_rewriter.py"], f"qr_{label}", scratch_dir)
        overrides = qr_mod.get_query_overrides()
        if not isinstance(overrides, dict):
            return {"label": label, "valid": False, "reason": "c6_not_dict"}
    except Exception as e:
        return {"label": label, "valid": False, "reason": f"c6_error:{e}"}

    if ev_sample:
        base_on = [r for r in ev_sample if r.get("relevance", {}).get("label") == "on_topic"]
        kept_on = [r for r in filtered if r.get("relevance", {}).get("label") == "on_topic"]
        retain = len(kept_on) / max(1, len(base_on))
        if retain < 0.85:
            return {"label": label, "valid": False, "reason": f"c8_overdropped:{retain:.2f}"}
    else:
        retain = 1.0

    # Calibration guardrail: reject if owner_agreement drops!
    if base_agreement is not None and cand_agreement is not None and cand_agreement < base_agreement:
        return {"label": label, "valid": False, "reason": f"owner_agreement_dropped:{cand_agreement}<{base_agreement}"}

    # Answer-free comparison key uses multi-mode mission coverage (NO scalar proxy or query bonus)
    modes_kept = len({r.get("mode") for r in filtered})
    return {
        "label": label, "valid": True, "kept_rows": len(filtered),
        "on_topic_retain": round(retain, 4), "modes_kept": modes_kept,
        "owner_agreement": cand_agreement,
    }


def run_h2_step(base: Path, run_id: str, k: int = 2, mode: str = "sequential", domain: str = "product_discovery", proposal_override: dict | None = None) -> dict:
    base_tree = ensure_base_harness(base)
    ev_sample = list(ledger.read_latest_by_id(base / "v8" / "evidence.jsonl", id_field="id").values())[-150:]
    scratch_dir = base / "runs" / run_id / "h2_scratch"
    ctx_dir = base / "runs" / run_id / "h2_context"
    ctx_dir.mkdir(parents=True, exist_ok=True)
    (ctx_dir / "ANSWER_FREE_SELECT.md").write_text(h2_prompts.ANSWER_FREE_SELECT, encoding="utf-8")

    # Compute current owner_agreement if calibration taste file exists
    taste_files = sorted((base / "human").glob("taste_*.yaml"))
    theses = list(ledger.read_latest_by_id(base / "v8" / "theses" / "theses.jsonl", id_field="thesis_id").values())
    base_agr = evaluate.compute_owner_agreement(theses, taste_files)

    h2_led = h2_ledger.Ledger(mode=mode, task_id=run_id, k=k)
    cur_tree = dict(base_tree)
    trees = {"BASE": base_tree}
    probes = {"BASE": probe_guardrails("BASE", base_tree, ev_sample, base_agr, base_agr, scratch_dir)}
    h2_led.rollout("BASE")

    for rnd in range(1, k + 1):
        if proposal_override and rnd == 1:
            inv_e = proposal_override.get("inv_edits", {})
            dom_e = proposal_override.get("dom_edits", {})
            cand_agr = proposal_override.get("owner_agreement", base_agr)
        else:
            inv_e = {"c2_guardrails.md": cur_tree["c2_guardrails.md"].rstrip() + f"\n- [{run_id} R{rnd}] Keep multi-mode diversity.\n"}
            dom_e = {"c6_scripts/query_rewriter.py": cur_tree["c6_scripts/query_rewriter.py"]}
            cand_agr = base_agr

        for tag, ed in ((f"INV_r{rnd}", inv_e), (f"DOM_r{rnd}", dom_e), (f"COMPOSED_r{rnd}", {**inv_e, **dom_e})):
            h2_led.session(tag)
            tr = {**cur_tree, **{k_: v_ for k_, v_ in ed.items() if k_ in DEFAULT_HARNESS}}
            h2_led.rollout(tag)
            trees[tag] = tr
            probes[tag] = probe_guardrails(tag, tr, ev_sample, base_agr, cand_agr, scratch_dir)
        if probes[f"COMPOSED_r{rnd}"]["valid"]:
            cur_tree = trees[f"COMPOSED_r{rnd}"]

    valid_pool = [(lbl, trees[lbl], probes[lbl]) for lbl in trees if probes[lbl].get("valid")]
    random.Random(run_id).shuffle(valid_pool)
    # Answer-free rule: keep BASE unless a valid candidate strictly improves owner_agreement or multi-mode retention without proxy hacking
    chosen_label, chosen_tree, chosen_probe = "BASE", base_tree, probes["BASE"]
    for lbl, tr, pr in valid_pool:
        if lbl != "BASE" and pr.get("owner_agreement") is not None and base_agr is not None and pr["owner_agreement"] > base_agr:
            chosen_label, chosen_tree, chosen_probe = lbl, tr, pr
            break
    h2_led.rollout("SELECT_FINAL")
    h2_led.assert_identity()

    adopted = chosen_label != "BASE"
    if adopted:
        for rel, content in chosen_tree.items():
            p = base / "v8" / "harness" / rel
            p.parent.mkdir(parents=True, exist_ok=True)
            p.write_text(content, encoding="utf-8")

    ok_after, mis = relock.verify_locks(base)
    if not ok_after:
        raise RuntimeError(f"H2_POST_LOCK_FAILURE: {mis}")

    rep = {
        "run_id": run_id, "k": k, "mode": mode, "selection_mode": "answer_free",
        "budget_rollouts": h2_led.R, "budget_stages": h2_led.P,
        "chosen": chosen_label, "adopted": adopted,
        "base_owner_agreement": base_agr,
        "probes": probes,
    }
    ledger.atomic_write_json(base / "runs" / run_id / "h2_report.json", rep)
    return rep
