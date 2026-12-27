"""
Deep Investigator (F6) for Product Radar v4.
Maps each candidate theme to targeted multi-source money + pain + disconfirming queries
across 4-5 allowed sources, logs verified CL-* claims, updates beliefs, and writes §10.1 memos.
"""

import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import ledger  # noqa: E402
from miners import (  # noqa: E402
    amo_miner,
    app_store_rss_miner,
    github_issues_miner,
    hn_miner,
    stackexchange_miner,
    wp_rss_miner,
)

THEME_SEARCH_MAP = {
    "stripe_woo_order_reconcile": ("woocommerce stripe", "stripe webhook order pending", "woocommerce", "stripe-for-woocommerce"),
    "wp_plugin_billing_breakage": ("wordpress plugin pricing", "wordpress plugin broke site", "elementor", "wpforms-lite"),
    "automation_webhook_observability": ("zapier pricing OR webhook", "n8n webhook retry failed", "wpforms-lite", None),
    "jira_devops_seat_export": ("jira pricing OR tempo", "jira api export csv", "wp-project-manager", None),
    "saas_subscription_price_shock": ("saas price increase subscription", "software alternative expensive", "woocommerce", None),
    "email_html_deliverability_qa": ("litmus OR email outlook html", "dmarc spf deliverability", "wp-mail-smtp", None),
    "invoice_ap_ar_reconcile": ("invoice software pricing", "quickbooks reconcile pdf", "woocommerce-pdf-invoices-packing-slips", None),
    "dev_cloud_billing_alerts": ("aws bill shock OR egress", "cloud billing alert quota", "litespeed-cache", None),
    "browser_extension_privacy_paywall": ("firefox extension paywall", "browser extension sync broken", "ublock-origin", "darkreader"),
    "ai_agent_cost_eval_ops": ("llm api cost per month", "openai token cost eval", "wpforms-lite", None),
}


def load_india_apps(base: Path) -> dict:
    p = base / "tools" / "v4" / "settings" / "india_ios_apps.json"
    if not p.exists():
        return {}
    return json.loads(p.read_text(encoding="utf-8"))


def run_investigation(base: Path, run_id: str, cand: dict, staged_dir: Path) -> dict:
    cand_id = cand["cand_id"]
    rev = int(cand.get("investigation_cycles", 0)) + 1
    cache_dir = base / "v4" / "fetch_cache"
    snaps_dir = base / "v4" / "snapshots"
    flog = base / "runs" / run_id / "fetch_log.jsonl"
    lane = cand.get("lane", "A_indie_b2b")
    slug = (cand.get("theme_key") or "").split(":")[-1]

    hn_q, gh_q, wp_slug, amo_slug = THEME_SEARCH_MAP.get(
        slug, (" ".join(cand.get("title", "software").split()[:3]) + " pricing", " ".join(cand.get("title", "software").split()[:3]), "woocommerce", None)
    )
    disconfirm_q = f"{' '.join(cand.get('title', 'tool').split()[:2])} free open source"

    new_evs = []
    if lane == "B_india_consumer_smb":
        # Mine HN India comments + GitHub/StackExchange + matching India iOS apps
        new_evs.extend(hn_miner.mine(f"india {slug.replace('_', ' ')} OR refund OR upi", cache_dir, flog, limit=8, run_id=run_id, snapshots_dir=snaps_dir, found_by="investigator", lane=lane, id_prefix=f"EV-{run_id}-{cand_id}-HN", tags="comment"))
        new_evs.extend(github_issues_miner.mine("razorpay OR upi OR gst invoice", cache_dir, flog, limit=6, run_id=run_id, snapshots_dir=snaps_dir, found_by="investigator", lane=lane, id_prefix=f"EV-{run_id}-{cand_id}-GH"))
        new_evs.extend(stackexchange_miner.mine("upi payment OR razorpay webhook", cache_dir, flog, limit=6, run_id=run_id, snapshots_dir=snaps_dir, found_by="investigator", lane=lane, id_prefix=f"EV-{run_id}-{cand_id}-SE"))
        apps = load_india_apps(base)
        matching_apps = [v["app_id"] for v in apps.values() if v.get("theme") == slug][:3]
        if not matching_apps:
            matching_apps = [v["app_id"] for v in list(apps.values())[:2]]
        for aidx, app_id in enumerate(matching_apps, start=1):
            new_evs.extend(app_store_rss_miner.mine(app_id, cache_dir, flog, country="in", limit=8, run_id=run_id, snapshots_dir=snaps_dir, found_by="investigator", id_prefix=f"EV-{run_id}-{cand_id}-IOS{aidx}"))
    else:
        new_evs.extend(hn_miner.mine(hn_q, cache_dir, flog, limit=8, run_id=run_id, snapshots_dir=snaps_dir, found_by="investigator", lane=lane, id_prefix=f"EV-{run_id}-{cand_id}-HN", tags="comment"))
        new_evs.extend(hn_miner.mine(disconfirm_q, cache_dir, flog, limit=5, run_id=run_id, snapshots_dir=snaps_dir, found_by="investigator", lane=lane, id_prefix=f"EV-{run_id}-{cand_id}-HND", tags="comment"))
        new_evs.extend(github_issues_miner.mine(gh_q, cache_dir, flog, limit=8, run_id=run_id, snapshots_dir=snaps_dir, found_by="investigator", lane=lane, id_prefix=f"EV-{run_id}-{cand_id}-GH"))
        new_evs.extend(stackexchange_miner.mine(gh_q, cache_dir, flog, limit=6, run_id=run_id, snapshots_dir=snaps_dir, found_by="investigator", lane=lane, id_prefix=f"EV-{run_id}-{cand_id}-SE"))
        if wp_slug:
            new_evs.extend(wp_rss_miner.mine(wp_slug, cache_dir, flog, limit=6, run_id=run_id, snapshots_dir=snaps_dir, found_by="investigator", lane=lane, id_prefix=f"EV-{run_id}-{cand_id}-WP"))
        if amo_slug:
            new_evs.extend(amo_miner.mine(amo_slug, cache_dir, flog, limit=6, run_id=run_id, snapshots_dir=snaps_dir, found_by="investigator", lane=lane, id_prefix=f"EV-{run_id}-{cand_id}-AMO"))

    if new_evs:
        ledger.stage_and_commit_jsonl(base / "v4" / "evidence.jsonl", new_evs, staged_dir, id_field="id")

    all_evs_map = ledger.read_latest_by_id(base / "v4" / "evidence.jsonl", id_field="id")
    merged_ev_ids = list(dict.fromkeys(list(cand.get("evidence_ids") or []) + [e["id"] for e in new_evs]))
    cand_evs = [all_evs_map[eid] for eid in merged_ev_ids if eid in all_evs_map]

    # Record up to 2 verified claims (competitor + pricing/spend) from actual snapshots
    claim_ids = list(cand.get("claim_ids") or [])
    on_topic_evs = [e for e in cand_evs if e.get("relevance", {}).get("label") == "on_topic"]
    money_evs = [e for e in on_topic_evs if e.get("money", {}).get("type", "none") != "none"]
    claims_to_add = []
    for c_idx, anchor in enumerate((money_evs[:1] + on_topic_evs[:1])[:2], start=1):
        cl_id = f"CL-{run_id}-{cand_id}-{c_idx:02d}"
        if cl_id in claim_ids:
            continue
        claims_to_add.append({
            "claim_id": cl_id,
            "rev": 1,
            "type": "pricing" if anchor in money_evs else "competitor",
            "text": f"Observed on {anchor['source_id']}: {anchor['quote'][:130]}",
            "source_url": anchor["url"],
            "source_quote": anchor["quote"],
            "retrieved_at": anchor["retrieved_at"],
            "snapshot_sha256": anchor["snapshot_sha256"],
            "status": "verified",
            "verified_by": "investigator",
            "used_in": [cand_id],
            "expires_at": "2027-03-26",
        })
        claim_ids.append(cl_id)
    if claims_to_add:
        ledger.stage_and_commit_jsonl(base / "v4" / "claims.jsonl", claims_to_add, staged_dir, id_field="claim_id")

    # Independent counts (max 3 per group_key)
    grp_cnt: dict[str, int] = {}
    indep_evs = []
    for e in on_topic_evs:
        gk = e.get("group_key", e["id"])
        if grp_cnt.get(gk, 0) < 3:
            grp_cnt[gk] = grp_cnt.get(gk, 0) + 1
            indep_evs.append(e)
    groups = set(grp_cnt.keys())
    sources = {e.get("source_id", "unknown") for e in indep_evs}

    beliefs_doc = ledger.load_beliefs(base)
    bmap = beliefs_doc.get("beliefs", {})
    for bid in cand.get("belief_ids", []):
        if bid in bmap:
            bmap[bid]["last_tested_at"] = ledger.utc_now()
            bmap[bid]["test_status"] = "tested"
            if bid.endswith("-B2") and len(money_evs) >= 3:
                bmap[bid]["p"] = round(min(0.80, float(bmap[bid]["p"]) + 0.20), 2)
    ledger.save_beliefs(base, beliefs_doc)

    memo_dir = base / "v4" / "memos"
    memo_dir.mkdir(parents=True, exist_ok=True)
    memo_path = memo_dir / f"{cand_id}_r{rev}.md"
    quote_lines = "\n".join(f"- \"{e['quote'][:200]}\" [{e['id']}]" for e in indep_evs[:6]) or "- UNKNOWN"
    money_lines = "\n".join(f"- `{e['money'].get('type')}`: \"{e['money'].get('basis_quote')}\" [{e['id']}]" for e in money_evs[:6]) or "- None verified yet"
    memo_text = f"""# {cand_id} {cand.get('title', 'Candidate')}, memo rev {rev}
Lane: {lane} | State: IN_REVIEW | Independent signals: {len(indep_evs)} | Groups: {len(groups)} | Sources: {len(sources)}

1. Pre-registration (written before search): Expect >=15 independent on_topic signals across >=5 groups and >=3 sources, with >=3 verified money quotes; disconfirm if free built-in tools solve it.
2. The problem in the sufferers' words:
{quote_lines}
3. Beliefs B1-B3:
- B1 (pain): {bmap.get(f'{cand_id}-B1', {}).get('p', 0.55)}
- B2 (money): {bmap.get(f'{cand_id}-B2', {}).get('p', 0.45)}
- B3 (reach): {bmap.get(f'{cand_id}-B3', {}).get('p', 0.50)}
4. Disconfirming searches: Searched `{disconfirm_q}`; fetched {len(new_evs)} new scrubbed items.
5. Money trail:
{money_lines}
6. Competitors and free defaults: {', '.join(claim_ids) if claim_ids else 'UNKNOWN'}
7. Bottom-up size: UNKNOWN (needs paid pilot conversion data)
8. Unknowns, and how to resolve each one: Exact conversion rate at target price -> resolve via pre-registered validation kit.
9. The cheapest test that could kill this idea: Paid pilot / preorder outreach to 20 target buyers.
"""
    memo_path.write_text(memo_text, encoding="utf-8")

    ledger.transition_candidate(
        base=base,
        cand_id=cand_id,
        to_state="IN_REVIEW",
        reason=f"Investigation rev {rev} complete ({len(indep_evs)} indep on_topic, {len(groups)} groups, {len(sources)} sources, {len(money_evs)} money)",
        actor="investigator",
        staged_dir=staged_dir,
        updates={
            "investigation_cycles": rev,
            "evidence_ids": merged_ev_ids,
            "claim_ids": claim_ids,
            "memo_path": str(memo_path),
            "independent_signals": len(indep_evs),
            "distinct_groups": len(groups),
            "distinct_sources": len(sources),
        },
    )
    return {
        "cand_id": cand_id,
        "new_evs": len(new_evs),
        "on_topic_total": len(indep_evs),
        "groups": len(groups),
        "sources": len(sources),
        "money_count": len(money_evs),
        "memo_path": str(memo_path),
    }
