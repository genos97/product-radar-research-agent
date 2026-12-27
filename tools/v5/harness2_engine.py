"""
Google Harness² (google-research/harness2) Recursive Self-Improvement Engine for Product Radar v5.
Connects:
- Level-1 Task-Level Recursion: Propose (INV + DOM) -> Probe -> Compose -> Anonymized Select
- Level-2 Harnessing-Level Recursion: Per-domain Experience Library (v5/harness_library/)
Strictly operates on the unlocked 8-component editable harness surface (v5/harness/, c1..c8)
and NEVER touches any file in config/v5_locks.json or human/.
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
from harness2.core import tree as h2_tree  # noqa: E402

sys.path.insert(0, str(BASE / "tools" / "v5"))
import ledger  # noqa: E402
import pii_scan  # noqa: E402
import relock  # noqa: E402
import scrubber  # noqa: E402

DEFAULT_HARNESS = {
    "c1_system_prompt.md": (
        "# Product Radar v5 Editable System Prompt\n"
        "- Focus exclusively on real, verifiable buyer/operator pain backed by scrubbed snapshots.\n"
        "- Never extrapolate pricing, TAM, or conversion rates without citing EV-* or CL-* IDs.\n"
    ),
    "c2_guardrails.md": (
        "# Editable Anti-Noise Guardrails\n"
        "- Reject 4-5 star praise, Show HN self-promo, /pull/ PRs, and macro M&A chatter.\n"
        "- Enforce strict lane isolation between Lane A (Indie B2B) and Lane B (India Consumer/SMB).\n"
    ),
    "c3_memory.md": (
        "# Persistent Working Memory\n"
        "- High-yield Lane A veins: WooCommerce+Stripe webhook/reconciliation, SaaS tier-cliff price hikes, LLM token/meter drift.\n"
        "- High-yield Lane B veins: India UPI failed-debit refunds, GST/e-invoice/Tally sync, Razorpay/Shiprocket checkout failures.\n"
    ),
    "c4_skills.md": (
        "# Lane Research Playbooks\n"
        "- Lane A: Combine spend anchors ('per month', 'price hike', 'paying') with B2B ecosystem terms.\n"
        "- Lane B: Mine 1-2 star India iOS reviews + India WP support RSS + India GitHub/SE/HN comments.\n"
    ),
    "c5_tool_guidance.md": (
        "# Miner Query-Crafting Guidance\n"
        "- Always intersect workflow nouns with spend/loss terms.\n"
        "- Never treat plugin feature names like 'WooCommerce Subscriptions' as tool spend.\n"
    ),
    "c6_scripts/query_rewriter.py": (
        "\"\"\"Editable c6 script: emits high-WTP query overrides/additions for vein_queries.json.\"\"\"\n"
        "\n"
        "def get_query_overrides() -> dict:\n"
        "    return {\n"
        "        \"hn_comments_extra\": [],\n"
        "        \"github_issues_extra\": [],\n"
        "        \"stackexchange_extra\": [],\n"
        "    }\n"
    ),
    "c7_subagents.md": (
        "# Delegation Templates\n"
        "- Investigator: disconfirm-first across >=3 allowed sources.\n"
        "- Blind Red Team: zero access to v5/memos/ during F7a.\n"
        "- Dossier Synthesizer: cite only verified EV-* and CL-* IDs.\n"
    ),
    "c8_plugins/purity_hook.py": (
        "\"\"\"Editable c8 middleware plugin: filters low-signal/off-lane mined rows before clustering.\"\"\"\n"
        "\n"
        "def filter_mined_rows(rows: list[dict]) -> list[dict]:\n"
        "    kept = []\n"
        "    for r in rows:\n"
        "        q = (r.get('quote') or '').strip()\n"
        "        if len(q) < 25:\n"
        "            continue\n"
        "        kept.append(r)\n"
        "    return kept\n"
    ),
}


def ensure_base_harness(base: Path) -> dict[str, str]:
    h_dir = base / "v5" / "harness"
    h_dir.mkdir(parents=True, exist_ok=True)
    tree_map: dict[str, str] = {}
    for rel, default_content in DEFAULT_HARNESS.items():
        p = h_dir / rel
        p.parent.mkdir(parents=True, exist_ok=True)
        if not p.exists():
            p.write_text(default_content, encoding="utf-8")
        tree_map[rel] = p.read_text(encoding="utf-8")
    return tree_map


def write_harness_tree(base_dir: Path, tree_map: dict[str, str]) -> None:
    for rel, content in tree_map.items():
        p = base_dir / rel
        p.parent.mkdir(parents=True, exist_ok=True)
        tmp = p.with_suffix(p.suffix + ".tmp")
        tmp.write_text(content, encoding="utf-8")
        os.replace(tmp, p)


def build_context_tree(base: Path, run_id: str, base_tree: dict[str, str], mode: str, domain: str) -> Path:
    ctx_dir = base / "runs" / run_id / "h2_context"
    if ctx_dir.exists():
        shutil.rmtree(ctx_dir)
    (ctx_dir / "rollouts").mkdir(parents=True, exist_ok=True)
    (ctx_dir / "harness").mkdir(parents=True, exist_ok=True)
    (ctx_dir / "library").mkdir(parents=True, exist_ok=True)

    run_dir = base / "runs" / run_id
    metrics_txt = (run_dir / "metrics.json").read_text(encoding="utf-8") if (run_dir / "metrics.json").exists() else "{}"
    brief_txt = (run_dir / "next_run_brief.md").read_text(encoding="utf-8") if (run_dir / "next_run_brief.md").exists() else ""
    aud_txt = (run_dir / "f8_audits.json").read_text(encoding="utf-8") if (run_dir / "f8_audits.json").exists() else "{}"
    jrep_txt = (run_dir / "judge_report.json").read_text(encoding="utf-8") if (run_dir / "judge_report.json").exists() else "{}"

    (ctx_dir / "task.md").write_text(
        f"# Harness² Cycle Task ({run_id})\n"
        f"Optimize the 8-component editable research harness (`v5/harness/`) to maximize verified buyer-money recall, "
        f"cluster purity, and lane balance (A/B/C) without breaking any locked guardrail.\n\n"
        f"## Metrics Snapshot\n```json\n{metrics_txt}\n```\n",
        encoding="utf-8",
    )
    (ctx_dir / "rollouts" / "base.md").write_text(
        f"# Rollout Trace ({run_id})\n\n## Brief\n{brief_txt}\n\n## Audits\n```json\n{aud_txt}\n```\n\n## Judge\n```json\n{jrep_txt}\n```\n",
        encoding="utf-8",
    )
    write_harness_tree(ctx_dir / "harness", base_tree)

    lib_index = base / "v5" / "harness_library" / mode / h2_library.domain_dir(domain) / "INDEX.md"
    if lib_index.exists():
        (ctx_dir / "library" / "INDEX.md").write_text(lib_index.read_text(encoding="utf-8"), encoding="utf-8")
    else:
        (ctx_dir / "library" / "INDEX.md").write_text("# Experience Library (empty)\n", encoding="utf-8")

    (ctx_dir / "MISSION.md").write_text(
        "# MISSION (Answer-Free Contrastive Refinement)\n"
        "Inspect `task.md`, `rollouts/base.md`, `harness/`, and `library/INDEX.md`. "
        "Propose concrete, evidence-backed edits to `c1..c8` only. Never reference gold labels or locked files.\n",
        encoding="utf-8",
    )
    return ctx_dir


def load_module_from_code(code_str: str, mod_name: str, scratch_dir: Path):
    scratch_dir.mkdir(parents=True, exist_ok=True)
    tmp_py = scratch_dir / f"{mod_name}.py"
    tmp_py.write_text(code_str, encoding="utf-8")
    spec = importlib.util.spec_from_file_location(mod_name, str(tmp_py))
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)  # type: ignore[union-attr]
    return mod


def probe_harness(base: Path, label: str, tree_map: dict[str, str], ev_sample: list[dict], scratch_dir: Path) -> dict:
    """
    Executes c6_scripts/query_rewriter.py and c8_plugins/purity_hook.py in-process
    on real scrubbed evidence rows and computes behavioral contrast metrics.
    """
    # 1. Check for PII or locked-path references
    for rel, txt in tree_map.items():
        _, dropped = scrubber.scrub_text(txt)
        if dropped:
            return {"label": label, "valid": False, "score": -100.0, "reason": f"PII_IN_HARNESS:{rel}"}

    # 2. Compile & run c8_plugins/purity_hook.py
    try:
        hook_mod = load_module_from_code(tree_map["c8_plugins/purity_hook.py"], f"hook_{label}", scratch_dir)
        filtered = hook_mod.filter_mined_rows(ev_sample)
        if not isinstance(filtered, list):
            return {"label": label, "valid": False, "score": -100.0, "reason": "c8_not_list"}
    except Exception as e:
        return {"label": label, "valid": False, "score": -100.0, "reason": f"c8_error:{type(e).__name__}:{e}"}

    # 3. Compile & run c6_scripts/query_rewriter.py
    try:
        qr_mod = load_module_from_code(tree_map["c6_scripts/query_rewriter.py"], f"qr_{label}", scratch_dir)
        overrides = qr_mod.get_query_overrides()
        if not isinstance(overrides, dict):
            return {"label": label, "valid": False, "score": -100.0, "reason": "c6_not_dict"}
    except Exception as e:
        return {"label": label, "valid": False, "score": -100.0, "reason": f"c6_error:{type(e).__name__}:{e}"}

    # 4. Behavioral contrast metrics on scrubbed evidence (never touches gold labels!)
    if not ev_sample:
        retain_rate = 1.0
        on_topic_rate = 0.0
        money_rate = 0.0
    else:
        kept_on_topic = sum(1 for r in filtered if r.get("relevance", {}).get("label") == "on_topic")
        base_on_topic = sum(1 for r in ev_sample if r.get("relevance", {}).get("label") == "on_topic")
        kept_money = sum(1 for r in filtered if r.get("money", {}).get("type", "none") != "none")
        retain_rate = kept_on_topic / max(1, base_on_topic)
        if retain_rate < 0.85:
            return {"label": label, "valid": False, "score": -50.0, "reason": f"c8_overdropped_on_topic:{retain_rate:.2f}"}
        on_topic_rate = kept_on_topic / max(1, len(filtered))
        money_rate = kept_money / max(1, len(filtered))

    extra_queries = sum(len(v) for v in overrides.values() if isinstance(v, list))
    query_bonus = min(0.15, extra_queries * 0.025)
    score = round((on_topic_rate * 0.45) + (money_rate * 0.40) + query_bonus, 4)

    return {
        "label": label,
        "valid": True,
        "score": score,
        "kept_rows": len(filtered),
        "total_rows": len(ev_sample),
        "on_topic_retain": round(retain_rate, 4),
        "on_topic_rate": round(on_topic_rate, 4),
        "money_rate": round(money_rate, 4),
        "extra_queries": extra_queries,
        "overrides": overrides,
    }


def propose_deterministic_candidates(base: Path, run_id: str, base_tree: dict[str, str], ev_sample: list[dict]) -> tuple[dict[str, str], dict[str, str]]:
    """Builds orthogonal INV (workflow/purity) and DOM (domain/query) edits."""
    inv_edits = {
        "c2_guardrails.md": base_tree["c2_guardrails.md"].rstrip() + f"\n- [{run_id}] Drop Show HN/promo and plugin-feature Subscription FPs before clustering.\n",
        "c8_plugins/purity_hook.py": (
            "\"\"\"Editable c8 middleware plugin: filters low-signal, Show HN promo, and short rows before clustering.\"\"\"\n"
            "\n"
            "NOISE_SUBSTRINGS = ('show hn: i built', 'show hn: we built', 'top 10 tools', 'sign up today')\n"
            "\n"
            "def filter_mined_rows(rows: list[dict]) -> list[dict]:\n"
            "    kept = []\n"
            "    for r in rows:\n"
            "        q = (r.get('quote') or '').strip()\n"
            "        ql = q.lower()\n"
            "        if len(q) < 25:\n"
            "            continue\n"
            "        if any(ns in ql for ns in NOISE_SUBSTRINGS):\n"
            "            continue\n"
            "        kept.append(r)\n"
            "    return kept\n"
        ),
    }

    dom_edits = {
        "c3_memory.md": base_tree["c3_memory.md"].rstrip() + f"\n- [{run_id}] Added high-WTP money+pain intersection queries across Lanes A, B, C.\n",
        "c6_scripts/query_rewriter.py": (
            "\"\"\"Editable c6 script: emits high-WTP query overrides/additions for vein_queries.json.\"\"\"\n"
            "\n"
            "def get_query_overrides() -> dict:\n"
            "    return {\n"
            "        \"hn_comments_extra\": [\n"
            "            \"\\\"per month\\\" stripe OR woocommerce OR quickbooks\",\n"
            "            \"\\\"price hike\\\" OR \\\"overcharged\\\" saas OR billing\"\n"
            "        ],\n"
            "        \"github_issues_extra\": [\n"
            "            \"razorpay refund OR webhook failed\",\n"
            "            \"erpnext gst e-invoice error\"\n"
            "        ],\n"
            "        \"stackexchange_extra\": [\n"
            "            \"stripe webhook pending order\",\n"
            "            \"razorpay subscription webhook\"\n"
            "        ]\n"
            "    }\n"
        ),
    }
    return inv_edits, dom_edits


def apply_query_overrides_to_veins(base: Path, overrides: dict) -> int:
    vq_path = base / "tools" / "v5" / "settings" / "vein_queries.json"
    if not vq_path.exists() or not overrides:
        return 0
    vq = json.loads(vq_path.read_text(encoding="utf-8"))
    packs = vq.get("packs", [])
    if not packs:
        return 0
    added = 0
    target_pack = packs[-1]
    mapping = {
        "hn_comments_extra": "hn_comments",
        "github_issues_extra": "github_issues",
        "stackexchange_extra": "stackexchange",
    }
    for src_k, dst_k in mapping.items():
        lst = target_pack.setdefault(dst_k, [])
        for q in overrides.get(src_k, []) or []:
            if q and q not in lst:
                lst.append(q)
                added += 1
    if added > 0:
        ledger.atomic_write_json(vq_path, vq)
    return added


def run_h2_step(
    base: Path,
    run_id: str,
    k: int = 1,
    mode: str = "parallel",
    domain: str = "product_discovery",
    proposal_override: dict | None = None,
) -> dict:
    # Verify locks before touching anything
    ok_locks, mismatches = relock.verify_locks(base)
    if not ok_locks:
        raise RuntimeError(f"H2_LOCK_FAILURE: {mismatches}")

    base_tree = ensure_base_harness(base)
    ctx_dir = build_context_tree(base, run_id, base_tree, mode, domain)
    scratch_dir = base / "runs" / run_id / "h2_probes"
    scratch_dir.mkdir(parents=True, exist_ok=True)

    # Load scrubbed evidence sample (never gold!)
    ev_sample = list(ledger.read_latest_by_id(base / "v5" / "evidence.jsonl", id_field="id").values())

    # Check for external LLM-authored proposal JSON
    llm_prop_path = base / "runs" / run_id / "h2_llm_proposal.json"
    if proposal_override is not None:
        inv_edits = proposal_override.get("inv_edits", {})
        dom_edits = proposal_override.get("dom_edits", {})
        proposer_source = "external_override"
    elif llm_prop_path.exists():
        prop_data = json.loads(llm_prop_path.read_text(encoding="utf-8"))
        inv_edits = prop_data.get("inv_edits", {})
        dom_edits = prop_data.get("dom_edits", {})
        proposer_source = "llm_agentic_proposer"
    else:
        inv_edits, dom_edits = propose_deterministic_candidates(base, run_id, base_tree, ev_sample)
        proposer_source = "deterministic_proposer"

    # Build candidate trees using Google's harness2.core.tree omitted-is-inherited contract
    inv_tree = {**base_tree, **{k_: v_ for k_, v_ in inv_edits.items() if k_ in DEFAULT_HARNESS}}
    dom_tree = {**base_tree, **{k_: v_ for k_, v_ in dom_edits.items() if k_ in DEFAULT_HARNESS}}
    composed_tree = {**base_tree, **{k_: v_ for k_, v_ in inv_edits.items() if k_ in DEFAULT_HARNESS}, **{k_: v_ for k_, v_ in dom_edits.items() if k_ in DEFAULT_HARNESS}}

    # Budget accounting via Google's harness2.core.ledger (R=4k rollouts, P=3k sessions)
    h2_led = h2_ledger.Ledger(mode=mode, task_id=run_id, k=k)
    h2_led.rollout("base")
    h2_led.session("INV")
    h2_led.session("DOM")
    h2_led.rollout("INV")
    h2_led.rollout("DOM")
    h2_led.session("COMPOSED")
    h2_led.rollout("COMPOSED")

    probes = {
        "BASE": probe_harness(base, "BASE", base_tree, ev_sample, scratch_dir),
        "INV": probe_harness(base, "INV", inv_tree, ev_sample, scratch_dir),
        "DOM": probe_harness(base, "DOM", dom_tree, ev_sample, scratch_dir),
        "COMPOSED": probe_harness(base, "COMPOSED", composed_tree, ev_sample, scratch_dir),
    }

    # Anonymized selection over shuffled pool (BASE wins ties)
    candidates = [("BASE", base_tree, probes["BASE"]), ("INV", inv_tree, probes["INV"]), ("DOM", dom_tree, probes["DOM"]), ("COMPOSED", composed_tree, probes["COMPOSED"])]
    rng = random.Random(run_id)
    rng.shuffle(candidates)
    valid_cands = [c for c in candidates if c[2].get("valid")]
    if not valid_cands:
        chosen_label, chosen_tree, chosen_probe = "BASE", base_tree, probes["BASE"]
    else:
        best_score = max(c[2]["score"] for c in valid_cands)
        if probes["BASE"]["valid"] and probes["BASE"]["score"] >= best_score:
            chosen_label, chosen_tree, chosen_probe = "BASE", base_tree, probes["BASE"]
        else:
            chosen_label, chosen_tree, chosen_probe = max(valid_cands, key=lambda c: c[2]["score"])

    adopted = chosen_label != "BASE"
    modified_components = [k_ for k_ in DEFAULT_HARNESS if chosen_tree.get(k_) != base_tree.get(k_)]
    queries_added = 0
    if adopted:
        write_harness_tree(base / "v5" / "harness", chosen_tree)
        queries_added = apply_query_overrides_to_veins(base, chosen_probe.get("overrides", {}))

        # Level-2 Experience Library update (harness_library/<mode>/<domain>/)
        lib_dir = base / "v5" / "harness_library" / mode / h2_library.domain_dir(domain)
        task_dir = lib_dir / "harnesses" / run_id
        write_harness_tree(task_dir / "harness", chosen_tree)
        exp_payload = {
            "cue": f"Cycle {run_id} ({proposer_source}) had {probes['BASE']['money_rate']*100:.1f}% money rate across {len(ev_sample)} rows.",
            "lesson": f"Adopted {chosen_label} modifying {modified_components}; added {queries_added} query veins.",
            "evidence": f"Contrastive score {probes['BASE']['score']} -> {chosen_probe['score']} (on_topic_retain={chosen_probe['on_topic_retain']}).",
        }
        assert h2_library.has_experience(exp_payload)
        (task_dir / "EXPERIENCE.md").write_text(
            f"# Experience: {run_id}\n- **Cue:** {exp_payload['cue']}\n- **Lesson:** {exp_payload['lesson']}\n- **Evidence:** {exp_payload['evidence']}\n",
            encoding="utf-8",
        )
        idx_path = lib_dir / "INDEX.md"
        prev_idx = idx_path.read_text(encoding="utf-8") if idx_path.exists() else f"# Harness² Experience Library ({mode}/{domain})\n\n"
        idx_path.write_text(prev_idx + f"- `{run_id}` ({chosen_label}): {exp_payload['lesson']} [{exp_payload['evidence']}]\n", encoding="utf-8")

    # Verify locks still intact
    ok_after, mismatches_after = relock.verify_locks(base)
    if not ok_after:
        raise RuntimeError(f"H2_POST_LOCK_FAILURE: {mismatches_after}")

    report = {
        "run_id": run_id,
        "k": k,
        "mode": mode,
        "proposer_source": proposer_source,
        "budget_rollouts": h2_led.R,
        "budget_stages": h2_led.P,
        "expected_r_4k": h2_ledger.expected_rollouts(k),
        "expected_p_3k": h2_ledger.expected_sessions(k),
        "chosen": chosen_label,
        "adopted": adopted,
        "base_score": probes["BASE"]["score"],
        "chosen_score": chosen_probe["score"],
        "score_delta": round(chosen_probe["score"] - probes["BASE"]["score"], 4),
        "modified_components": modified_components,
        "queries_added": queries_added,
        "probes": {lbl: {k2: v2 for k2, v2 in pr.items() if k2 != "overrides"} for lbl, pr in probes.items()},
        "context_dir": str(ctx_dir),
    }
    ledger.atomic_write_json(base / "runs" / run_id / "h2_report.json", report)
    return report


def main() -> int:
    parser = argparse.ArgumentParser(description="Google Harness² Engine for Product Radar v5")
    parser.add_argument("--base", type=Path, default=BASE)
    parser.add_argument("--run-id", required=True)
    parser.add_argument("--k", type=int, default=1)
    parser.add_argument("--mode", choices=["parallel", "sequential"], default="parallel")
    args = parser.parse_args()
    res = run_h2_step(args.base, args.run_id, k=args.k, mode=args.mode)
    print(json.dumps(res, indent=2))
    return 0


if __name__ == "__main__":
    sys.exit(main())
