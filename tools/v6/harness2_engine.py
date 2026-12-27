"""
Sequential Google Harness² (google-research/harness2) Engine for Product Radar v6.
- Enforces R=4k (8 rollouts) & P=3k (6 sessions) for k=2 via h2_led.assert_identity().
- Non-saturating Commercial-Spend Score targeting why v5 failed (0 RANKED):
  0.40 * commercial_money_rate + 0.25 * on_topic_rate + 0.20 * cluster_money_readiness + 0.15 * lane_balance_score
- Embeds ANTI_FAILURE_HIGHLIGHT into c1, c2, c3.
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

sys.path.insert(0, str(BASE / "tools" / "v6"))
import ledger  # noqa: E402
import relock  # noqa: E402
import scrubber  # noqa: E402
import v6_mandate  # noqa: E402

DEFAULT_HARNESS = {
    "c1_system_prompt.md": (
        f"# Product Radar v6 Editable System Prompt\n\n{v6_mandate.ANTI_FAILURE_HIGHLIGHT}\n"
        "- Focus exclusively on real buyer/operator spend & money-bleed backed by scrubbed snapshots.\n"
        "- Never rely solely on free developer bug trackers.\n"
    ),
    "c2_guardrails.md": (
        f"# V6 Editable Anti-Failure Guardrails\n\n{v6_mandate.ANTI_FAILURE_HIGHLIGHT}\n"
        "- Reject 4-5 star praise, Show HN promo, /pull/ PRs, macro M&A chatter, and plugin-feature Subscription FPs.\n"
        "- Enforce strict Lane A vs Lane B India isolation.\n"
    ),
    "c3_memory.md": (
        f"# V6 Working Memory\n\n{v6_mandate.ANTI_FAILURE_HIGHLIGHT}\n"
        "- Proven commercial spend sources: shopify_app_reviews, remoteok_jobs, google_play_in, app_store_in_rss, hn_algolia, mozilla_amo.\n"
    ),
    "c4_skills.md": (
        "# Lane Research Playbooks\n"
        "- Lane A: Mine Shopify 1-2 star billing complaints + RemoteOK $60k+ manual ops roles + HN spend comments.\n"
        "- Lane B: Mine Google Play IN + Apple App Store IN (1-2 star) + India WP support + India HN.\n"
    ),
    "c5_tool_guidance.md": (
        "# Miner Query Guidance\n"
        "- Intersect workflow nouns with explicit spend/loss anchors ('per month', 'overpaying', 'bill tripled', 'refund', 'debited').\n"
    ),
    "c6_scripts/query_rewriter.py": (
        "\"\"\"Editable c6 script: emits commercial-spend query overrides for vein_queries.json.\"\"\"\n\n"
        "def get_query_overrides() -> dict:\n"
        "    return {\"hn_comments_extra\": [], \"shopify_apps_extra\": [], \"gplay_india_extra\": []}\n"
    ),
    "c7_subagents.md": (
        "# Delegation Templates\n"
        "- Investigator: mine >=3 sources including >=2 commercial-spend sources.\n"
        "- Blind Red Team: enforce P0_BUG_TRACKER_ONLY.\n"
    ),
    "c8_plugins/purity_hook.py": (
        "\"\"\"Editable c8 middleware plugin: filters low-signal/promo rows before clustering.\"\"\"\n\n"
        "def filter_mined_rows(rows: list[dict]) -> list[dict]:\n"
        "    return [r for r in rows if isinstance(r, dict) and len((r.get('quote') or '').strip()) >= 25]\n"
    ),
}


def ensure_base_harness(base: Path) -> dict[str, str]:
    h_dir = base / "v6" / "harness"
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

    (ctx_dir / "task.md").write_text(
        f"# Harness² V6 Task ({run_id}, mode={mode})\n\n{v6_mandate.ANTI_FAILURE_HIGHLIGHT}\n"
        f"## Metrics\n```json\n{metrics_txt}\n```\n",
        encoding="utf-8",
    )
    (ctx_dir / "rollouts" / "base.md").write_text(
        f"# Rollout Trace ({run_id})\n\n## Brief\n{brief_txt}\n\n## Audits\n```json\n{aud_txt}\n```\n",
        encoding="utf-8",
    )
    write_harness_tree(ctx_dir / "harness", base_tree)
    lib_index = base / "v6" / "harness_library" / mode / h2_library.domain_dir(domain) / "INDEX.md"
    (ctx_dir / "library" / "INDEX.md").write_text(
        lib_index.read_text(encoding="utf-8") if lib_index.exists() else "# Experience Library (empty)\n",
        encoding="utf-8",
    )
    (ctx_dir / "MISSION.md").write_text(
        "# MISSION\nPropose concrete edits to `c1..c8` that raise commercial-spend money density and cluster purity.\n",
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


def probe_harness(label: str, tree_map: dict[str, str], ev_sample: list[dict], scratch_dir: Path) -> dict:
    for rel, txt in tree_map.items():
        _, dropped = scrubber.scrub_text(txt)
        if dropped:
            return {"label": label, "valid": False, "score": -100.0, "reason": f"PII_IN_HARNESS:{rel}"}

    try:
        hook_mod = load_module_from_code(tree_map["c8_plugins/purity_hook.py"], f"hook_{label}", scratch_dir)
        filtered = hook_mod.filter_mined_rows(ev_sample)
        if not isinstance(filtered, list):
            return {"label": label, "valid": False, "score": -100.0, "reason": "c8_not_list"}
    except Exception as e:
        return {"label": label, "valid": False, "score": -100.0, "reason": f"c8_error:{type(e).__name__}:{e}"}

    try:
        qr_mod = load_module_from_code(tree_map["c6_scripts/query_rewriter.py"], f"qr_{label}", scratch_dir)
        overrides = qr_mod.get_query_overrides()
        if not isinstance(overrides, dict):
            return {"label": label, "valid": False, "score": -100.0, "reason": "c6_not_dict"}
    except Exception as e:
        return {"label": label, "valid": False, "score": -100.0, "reason": f"c6_error:{type(e).__name__}:{e}"}

    if not ev_sample:
        on_topic_rate = comm_money_rate = cluster_readiness = lane_balance = 0.0
        retain_rate = 1.0
    else:
        kept_on = [r for r in filtered if r.get("relevance", {}).get("label") == "on_topic"]
        base_on = [r for r in ev_sample if r.get("relevance", {}).get("label") == "on_topic"]
        retain_rate = len(kept_on) / max(1, len(base_on))
        if retain_rate < 0.85:
            return {"label": label, "valid": False, "score": -50.0, "reason": f"c8_overdropped:{retain_rate:.2f}"}
        on_topic_rate = len(kept_on) / max(1, len(filtered))
        comm_money = [r for r in kept_on if r.get("money", {}).get("type", "none") != "none" and r.get("source_id") in v6_mandate.COMMERCIAL_MONEY_SOURCES]
        comm_money_rate = len(comm_money) / max(1, len(filtered))
        # Lane balance across A and B
        lanes_kept = {r.get("lane") for r in kept_on}
        lane_balance = 1.0 if {"A_indie_b2b", "B_india_consumer_smb"}.issubset(lanes_kept) else 0.5
        # Downstream cluster readiness: fraction of kept rows from commercial sources
        comm_src_cnt = sum(1 for r in kept_on if r.get("source_id") in v6_mandate.COMMERCIAL_MONEY_SOURCES)
        cluster_readiness = comm_src_cnt / max(1, len(kept_on))

    # Non-saturating small bonus for new query diversity (0.01 per query, uncapped up to 0.08)
    extra_q = sum(len(v) for v in overrides.values() if isinstance(v, list))
    q_bonus = min(0.08, extra_q * 0.01)

    score = round(0.40 * comm_money_rate + 0.25 * on_topic_rate + 0.20 * cluster_readiness + 0.15 * lane_balance + q_bonus, 4)
    return {
        "label": label, "valid": True, "score": score,
        "kept_rows": len(filtered), "total_rows": len(ev_sample),
        "on_topic_retain": round(retain_rate, 4), "on_topic_rate": round(on_topic_rate, 4),
        "comm_money_rate": round(comm_money_rate, 4), "cluster_readiness": round(cluster_readiness, 4),
        "lane_balance": lane_balance, "extra_queries": extra_q, "overrides": overrides,
    }


def propose_round_edits(run_id: str, rnd: int, cur_tree: dict[str, str]) -> tuple[dict[str, str], dict[str, str]]:
    if rnd == 1:
        inv = {
            "c8_plugins/purity_hook.py": (
                "\"\"\"Editable c8 middleware plugin: drops Show HN promo, 4-5 star praise, and short stubs.\"\"\"\n\n"
                "NOISE = ('show hn: i built', 'show hn: we built', 'top 10 tools', '(5 stars)', '(4 stars)', 'merchants say')\n\n"
                "def filter_mined_rows(rows: list[dict]) -> list[dict]:\n"
                "    out = []\n"
                "    for r in rows:\n"
                "        if not isinstance(r, dict):\n"
                "            continue\n"
                "        q = (r.get('quote') or '').strip()\n"
                "        if len(q) < 28 or any(n in q.lower() for n in NOISE):\n"
                "            continue\n"
                "        out.append(r)\n"
                "    return out\n"
            )
        }
        dom = {
            "c6_scripts/query_rewriter.py": (
                "\"\"\"Editable c6 script (Round 1): adds high-WTP commercial Shopify & HN spend veins.\"\"\"\n\n"
                "def get_query_overrides() -> dict:\n"
                "    return {\n"
                "        \"hn_comments_extra\": [\"\\\"per month\\\" klaviyo OR recharge OR shipstation\", \"\\\"price hike\\\" OR \\\"overpaying\\\" saas\"],\n"
                "        \"shopify_apps_extra\": [\"bold-subscriptions\", \"loop-returns\"],\n"
                "        \"gplay_india_extra\": [\"com.dreamplug.androidapp\"],\n"
                "    }\n"
            )
        }
    else:
        inv = {
            "c2_guardrails.md": cur_tree["c2_guardrails.md"].rstrip() + f"\n- [{run_id} R2] Reject bug-tracker-only candidates lacking commercial spend.\n",
        }
        dom = {
            "c6_scripts/query_rewriter.py": (
                "\"\"\"Editable c6 script (Round 2): adds Lane B India & Lane C AI cost veins.\"\"\"\n\n"
                "def get_query_overrides() -> dict:\n"
                "    return {\n"
                "        \"hn_comments_extra\": [\"\\\"per month\\\" klaviyo OR recharge OR shipstation\", \"\\\"price hike\\\" OR \\\"overpaying\\\" saas\", \"\\\"per month\\\" llm OR openai cost\"],\n"
                "        \"shopify_apps_extra\": [\"bold-subscriptions\", \"loop-returns\", \"aftership\"],\n"
                "        \"gplay_india_extra\": [\"com.dreamplug.androidapp\", \"com.vaibhavkalpe.android.khatabook\"],\n"
                "    }\n"
            )
        }
    return inv, dom


def apply_query_overrides_to_veins(base: Path, overrides: dict) -> int:
    vq_path = base / "tools" / "v6" / "settings" / "vein_queries.json"
    if not vq_path.exists() or not overrides:
        return 0
    vq = json.loads(vq_path.read_text(encoding="utf-8"))
    packs = vq.get("packs", [])
    if not packs:
        return 0
    added = 0
    target_pack = packs[-1]
    mapping = {"hn_comments_extra": "hn_comments", "shopify_apps_extra": "shopify_apps", "gplay_india_extra": "google_play_in"}
    for src_k, dst_k in mapping.items():
        lst = target_pack.setdefault(dst_k, [])
        for q in overrides.get(src_k, []) or []:
            if q and q not in lst:
                lst.append(q)
                added += 1
    if added > 0:
        ledger.atomic_write_json(vq_path, vq)
    return added


def run_h2_step(base: Path, run_id: str, k: int = 2, mode: str = "sequential", domain: str = "product_discovery", proposal_override: dict | None = None) -> dict:
    ok_locks, mismatches = relock.verify_locks(base)
    if not ok_locks:
        raise RuntimeError(f"H2_LOCK_FAILURE: {mismatches}")

    base_tree = ensure_base_harness(base)
    ctx_dir = build_context_tree(base, run_id, base_tree, mode, domain)
    scratch_dir = base / "runs" / run_id / "h2_probes"
    scratch_dir.mkdir(parents=True, exist_ok=True)
    ev_sample = list(ledger.read_latest_by_id(base / "v6" / "evidence.jsonl", id_field="id").values())

    llm_prop_path = base / "runs" / run_id / "h2_llm_proposal.json"
    ext_prop = proposal_override
    proposer_source = "external_override" if ext_prop else ("llm_agentic_proposer" if llm_prop_path.exists() else "sequential_proposer")
    if not ext_prop and llm_prop_path.exists():
        ext_prop = json.loads(llm_prop_path.read_text(encoding="utf-8"))

    # Sequential Harness² k=2 -> R=4*2=8 rollouts, P=3*2=6 sessions
    h2_led = h2_ledger.Ledger(mode="seq" if mode == "sequential" else "agg", task_id=run_id, k=k)
    probes = {"BASE": probe_harness("BASE", base_tree, ev_sample, scratch_dir)}
    trees = {"BASE": base_tree}
    cur_tree = dict(base_tree)

    for rnd in range(1, k + 1):
        h2_led.rollout(f"base_r{rnd}")
        if rnd == 1 and ext_prop:
            inv_e = ext_prop.get("inv_edits", {})
            dom_e = ext_prop.get("dom_edits", {})
        else:
            inv_e, dom_e = propose_round_edits(run_id, rnd, cur_tree)

        h2_led.session(f"INV_r{rnd}")
        inv_t = {**cur_tree, **{k_: v_ for k_, v_ in inv_e.items() if k_ in DEFAULT_HARNESS}}
        h2_led.rollout(f"INV_r{rnd}")

        h2_led.session(f"DOM_r{rnd}")
        dom_t = {**cur_tree, **{k_: v_ for k_, v_ in dom_e.items() if k_ in DEFAULT_HARNESS}}
        h2_led.rollout(f"DOM_r{rnd}")

        h2_led.session(f"COMPOSED_r{rnd}")
        comp_t = {**cur_tree, **{k_: v_ for k_, v_ in inv_e.items() if k_ in DEFAULT_HARNESS}, **{k_: v_ for k_, v_ in dom_e.items() if k_ in DEFAULT_HARNESS}}
        h2_led.rollout(f"COMPOSED_r{rnd}")

        for lbl, tr in ((f"INV_r{rnd}", inv_t), (f"DOM_r{rnd}", dom_t), (f"COMPOSED_r{rnd}", comp_t)):
            trees[lbl] = tr
            probes[lbl] = probe_harness(lbl, tr, ev_sample, scratch_dir)

        # Advance sequential baseline if COMPOSED_r{rnd} is valid
        if probes[f"COMPOSED_r{rnd}"]["valid"]:
            cur_tree = comp_t

    h2_led.assert_identity()  # Enforces R == 4k and P == 3k!

    pool = [(lbl, trees[lbl], probes[lbl]) for lbl in trees]
    random.Random(run_id).shuffle(pool)
    valid_pool = [c for c in pool if c[2].get("valid")]
    if not valid_pool:
        chosen_label, chosen_tree, chosen_probe = "BASE", base_tree, probes["BASE"]
    else:
        best_score = max(c[2]["score"] for c in valid_pool)
        if probes["BASE"]["valid"] and probes["BASE"]["score"] >= best_score:
            chosen_label, chosen_tree, chosen_probe = "BASE", base_tree, probes["BASE"]
        else:
            chosen_label, chosen_tree, chosen_probe = max(valid_pool, key=lambda c: c[2]["score"])

    adopted = chosen_label != "BASE"
    modified_components = [k_ for k_ in DEFAULT_HARNESS if chosen_tree.get(k_) != base_tree.get(k_)]
    queries_added = 0
    if adopted:
        write_harness_tree(base / "v6" / "harness", chosen_tree)
        queries_added = apply_query_overrides_to_veins(base, chosen_probe.get("overrides", {}))

        lib_dir = base / "v6" / "harness_library" / mode / h2_library.domain_dir(domain)
        task_dir = lib_dir / "harnesses" / run_id
        write_harness_tree(task_dir / "harness", chosen_tree)
        exp_payload = {
            "cue": f"Cycle {run_id} ({proposer_source}) had comm_money_rate={probes['BASE']['comm_money_rate']*100:.1f}% across {len(ev_sample)} rows.",
            "lesson": f"Adopted {chosen_label} modifying {modified_components}; added {queries_added} commercial query veins.",
            "evidence": f"Sequential k={k} score {probes['BASE']['score']} -> {chosen_probe['score']}.",
        }
        assert h2_library.has_experience(exp_payload)
        (task_dir / "EXPERIENCE.md").write_text(
            f"# Experience: {run_id}\n- **Cue:** {exp_payload['cue']}\n- **Lesson:** {exp_payload['lesson']}\n- **Evidence:** {exp_payload['evidence']}\n",
            encoding="utf-8",
        )
        idx_path = lib_dir / "INDEX.md"
        prev_idx = idx_path.read_text(encoding="utf-8") if idx_path.exists() else f"# V6 Harness² Experience Library ({mode}/{domain})\n\n"
        idx_path.write_text(prev_idx + f"- `{run_id}` ({chosen_label}): {exp_payload['lesson']} [{exp_payload['evidence']}]\n", encoding="utf-8")

    ok_after, mismatches_after = relock.verify_locks(base)
    if not ok_after:
        raise RuntimeError(f"H2_POST_LOCK_FAILURE: {mismatches_after}")

    report = {
        "run_id": run_id, "k": k, "mode": mode, "proposer_source": proposer_source,
        "budget_rollouts": h2_led.R, "budget_stages": h2_led.P,
        "expected_r_4k": h2_ledger.expected_rollouts(k), "expected_p_3k": h2_ledger.expected_sessions(k),
        "chosen": chosen_label, "adopted": adopted,
        "base_score": probes["BASE"]["score"], "chosen_score": chosen_probe["score"],
        "score_delta": round(chosen_probe["score"] - probes["BASE"]["score"], 4),
        "modified_components": modified_components, "queries_added": queries_added,
        "probes": {lbl: {k2: v2 for k2, v2 in pr.items() if k2 != "overrides"} for lbl, pr in probes.items()},
        "context_dir": str(ctx_dir),
    }
    ledger.atomic_write_json(base / "runs" / run_id / "h2_report.json", report)
    return report


def main() -> int:
    parser = argparse.ArgumentParser(description="Google Harness² Sequential Engine for V6")
    parser.add_argument("--base", type=Path, default=BASE)
    parser.add_argument("--run-id", required=True)
    parser.add_argument("--k", type=int, default=2)
    parser.add_argument("--mode", choices=["parallel", "sequential"], default="sequential")
    args = parser.parse_args()
    print(json.dumps(run_h2_step(args.base, args.run_id, k=args.k, mode=args.mode), indent=2))
    return 0


if __name__ == "__main__":
    sys.exit(main())
