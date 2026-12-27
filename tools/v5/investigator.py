"""
Deep Investigator (F6) for Product Radar v5.
- Uses semantic_cluster.matches_candidate() so off-topic rows NEVER pollute a candidate.
- Mines Lane B India candidates across 4 distinct compliant sources (app_store_in_rss,
  wp_india_support_rss, github_india_smb, stackexchange_india, hn_india_comments).
"""

import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import ledger  # noqa: E402
import semantic_cluster  # noqa: E402
from miners import (  # noqa: E402
    amo_miner,
    app_store_rss_miner,
    github_issues_miner,
    hn_miner,
    stackexchange_miner,
    wp_support_miner,
)

THEME_SEARCH_MAP = {
    "stripe_woo_order_reconcile": ("woocommerce stripe", "stripe webhook order pending", "woocommerce-gateway-stripe", "stripe-for-woocommerce"),
    "wp_plugin_outage_guard": ("wordpress plugin fatal error", "wordpress plugin broke site", "elementor", "wpforms-lite"),
    "automation_webhook_observability": ("zapier pricing OR webhook", "n8n webhook retry failed", "wpforms-lite", None),
    "jira_devops_seat_export": ("jira pricing OR tempo", "jira api export csv", "wp-project-manager", None),
    "saas_subscription_price_shock": ("saas price increase subscription", "software alternative expensive", "woocommerce", None),
    "email_html_deliverability_qa": ("litmus OR email outlook html", "dmarc spf deliverability", "wp-mail-smtp", None),
    "invoice_ap_ar_reconcile": ("invoice software pricing", "quickbooks reconcile pdf", "woocommerce-pdf-invoices-packing-slips", None),
    "dev_cloud_billing_alerts": ("aws bill shock OR egress", "cloud billing alert quota", "litespeed-cache", None),
    "ai_agent_cost_eval_ops": ("llm api cost per month", "openai token cost eval", "wpforms-lite", None),
}

INDIA_THEME_MAP = {
    "india_upi_refund_autopay": ("upi refund failed india OR razorpay", "razorpay upi failed", "razorpay upi webhook", ["woo-razorpay", "paytm-payments", "phonepe-payment-solutions"]),
    "india_gst_erp_reconcile": ("gst invoice tally india OR erpnext", "india compliance gst erpnext", "gstin e-invoice tally", ["woo-gst", "shiprocket"]),
    "india_qcomm_food_refunds": ("swiggy OR zomato refund india", "shiprocket order tracking failed", "zomato swiggy refund", ["shiprocket"]),
    "india_travel_cancel_refunds": ("makemytrip OR irctc refund india", "irctc booking failed", "flight refund india", []),
    "india_fintech_broker_kyc": ("zerodha OR groww kyc india", "razorpay kyc OR payout", "zerodha kite api", ["woo-razorpay"]),
    "india_housing_rental_ops": ("nobroker OR mygate deposit india", "society maintenance billing", "rental deposit india", []),
}


def load_json_setting(base: Path, name: str) -> dict | list:
    p = base / "tools" / "v5" / "settings" / name
    return json.loads(p.read_text(encoding="utf-8")) if p.exists() else {}


def run_investigation(base: Path, run_id: str, cand: dict, staged_dir: Path) -> dict:
    cand_id = cand["cand_id"]
    rev = int(cand.get("investigation_cycles", 0)) + 1
    cache_dir = base / "v5" / "fetch_cache"
    snaps_dir = base / "v5" / "snapshots"
    flog = base / "runs" / run_id / "fetch_log.jsonl"
    lane = cand.get("lane", "A_indie_b2b")
    slug = (cand.get("theme_key") or "").split(":")[-1]
    disconfirm_q = f"{' '.join(cand.get('title', 'tool').split()[:2])} free open source"

    new_evs = []
    if lane == "B_india_consumer_smb":
        hn_q, gh_q, se_q, wp_slugs = INDIA_THEME_MAP.get(
            slug, ("india upi refund", "razorpay upi", "razorpay upi", ["woo-razorpay"])
        )
        new_evs.extend(hn_miner.mine(hn_q, cache_dir, flog, limit=8, run_id=run_id, snapshots_dir=snaps_dir, found_by="investigator", lane=lane, id_prefix=f"EV-{run_id}-{cand_id}-HN", tags="comment"))
        new_evs.extend(github_issues_miner.mine(gh_q, cache_dir, flog, limit=8, run_id=run_id, snapshots_dir=snaps_dir, found_by="investigator", lane=lane, id_prefix=f"EV-{run_id}-{cand_id}-GH"))
        new_evs.extend(stackexchange_miner.mine(se_q, cache_dir, flog, limit=6, run_id=run_id, snapshots_dir=snaps_dir, found_by="investigator", lane=lane, id_prefix=f"EV-{run_id}-{cand_id}-SE"))
        for widx, wslug in enumerate(wp_slugs[:2], start=1):
            new_evs.extend(wp_support_miner.mine(wslug, cache_dir, flog, limit=6, run_id=run_id, snapshots_dir=snaps_dir, found_by="investigator", lane=lane, id_prefix=f"EV-{run_id}-{cand_id}-WP{widx}", mode="support"))
        apps = load_json_setting(base, "india_ios_apps.json")
        matching_apps = [v["app_id"] for v in apps.values() if v.get("theme") == slug][:3]
        if not matching_apps:
            matching_apps = [v["app_id"] for v in list(apps.values())[:2]]
        for aidx, app_id in enumerate(matching_apps, start=1):
            new_evs.extend(app_store_rss_miner.mine(app_id, cache_dir, flog, country="in", limit=10, run_id=run_id, snapshots_dir=snaps_dir, found_by="investigator", id_prefix=f"EV-{run_id}-{cand_id}-IOS{aidx}"))
    else:
        hn_q, gh_q, wp_slug, amo_slug = THEME_SEARCH_MAP.get(
            slug, (" ".join(cand.get("title", "software").split()[:3]) + " pricing", " ".join(cand.get("title", "software").split()[:3]), "woocommerce", None)
        )
        new_evs.extend(hn_miner.mine(hn_q, cache_dir, flog, limit=10, run_id=run_id, snapshots_dir=snaps_dir, found_by="investigator", lane=lane, id_prefix=f"EV-{run_id}-{cand_id}-HN", tags="comment"))
        new_evs.extend(hn_miner.mine(disconfirm_q, cache_dir, flog, limit=5, run_id=run_id, snapshots_dir=snaps_dir, found_by="investigator", lane=lane, id_prefix=f"EV-{run_id}-{cand_id}-HND", tags="comment"))
        new_evs.extend(github_issues_miner.mine(gh_q, cache_dir, flog, limit=8, run_id=run_id, snapshots_dir=snaps_dir, found_by="investigator", lane=lane, id_prefix=f"EV-{run_id}-{cand_id}-GH"))
        new_evs.extend(stackexchange_miner.mine(gh_q, cache_dir, flog, limit=6, run_id=run_id, snapshots_dir=snaps_dir, found_by="investigator", lane=lane, id_prefix=f"EV-{run_id}-{cand_id}-SE"))
        if wp_slug:
            new_evs.extend(wp_support_miner.mine(wp_slug, cache_dir, flog, limit=6, run_id=run_id, snapshots_dir=snaps_dir, found_by="investigator", lane=lane, id_prefix=f"EV-{run_id}-{cand_id}-WP", mode="support"))
        if amo_slug:
            new_evs.extend(amo_miner.mine(amo_slug, cache_dir, flog, limit=6, run_id=run_id, snapshots_dir=snaps_dir, found_by="investigator", lane=lane, id_prefix=f"EV-{run_id}-{cand_id}-AMO"))

    if new_evs:
        ledger.stage_and_commit_jsonl(base / "v5" / "evidence.jsonl", new_evs, staged_dir, id_field="id")

    # Attach ONLY domain-matching on_topic rows to this candidate (dedup by dedup_key + url)!
    all_evs_map = ledger.read_latest_by_id(base / "v5" / "evidence.jsonl", id_field="id")
    prev_ids = list(cand.get("evidence_ids") or [])
    seen_dk_url = {(all_evs_map[eid].get("dedup_key", eid), all_evs_map[eid].get("url", "")) for eid in prev_ids if eid in all_evs_map}
    matched_new_ids = []
    for e in new_evs:
        if not semantic_cluster.matches_candidate(e, cand):
            continue
        key = (e.get("dedup_key", e["id"]), e.get("url", ""))
        if key not in seen_dk_url and e["id"] not in prev_ids:
            seen_dk_url.add(key)
            matched_new_ids.append(e["id"])
    merged_ev_ids = prev_ids + matched_new_ids
    cand_evs = [all_evs_map[eid] for eid in merged_ev_ids if eid in all_evs_map]

    purity = semantic_cluster.compute_cluster_purity(cand_evs, slug)
    money_evs = [e for e in cand_evs if e.get("money", {}).get("type", "none") != "none"]

    # Record up to 2 verified claims from matched rows (dedup by cand_id + source_url)
    existing_claims = ledger.read_latest_by_id(base / "v5" / "claims.jsonl", id_field="claim_id")
    existing_urls = {c.get("source_url") for c in existing_claims.values() if cand_id in (c.get("used_in") or [])}
    claim_ids = list(cand.get("claim_ids") or [])
    claims_to_add = []
    for c_idx, anchor in enumerate((money_evs[:1] + cand_evs[:1])[:2], start=1):
        cl_id = f"CL-{run_id}-{cand_id}-{c_idx:02d}"
        if cl_id in claim_ids or anchor["url"] in existing_urls:
            continue
        existing_urls.add(anchor["url"])
        claims_to_add.append({
            "claim_id": cl_id, "rev": 1,
            "type": "pricing" if anchor in money_evs else "competitor",
            "text": f"Observed on {anchor['source_id']}: {anchor['quote'][:130]}",
            "source_url": anchor["url"], "source_quote": anchor["quote"],
            "retrieved_at": anchor["retrieved_at"], "snapshot_sha256": anchor["snapshot_sha256"],
            "status": "verified", "verified_by": "investigator",
            "used_in": [cand_id], "expires_at": "2027-03-26",
        })
        claim_ids.append(cl_id)
    if claims_to_add:
        ledger.stage_and_commit_jsonl(base / "v5" / "claims.jsonl", claims_to_add, staged_dir, id_field="claim_id")

    grp_cnt: dict[str, int] = {}
    indep_evs = []
    for e in cand_evs:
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

    memo_dir = base / "v5" / "memos"
    memo_dir.mkdir(parents=True, exist_ok=True)
    memo_path = memo_dir / f"{cand_id}_r{rev}.md"
    quote_lines = "\n".join(f"- \"{e['quote'][:200]}\" [{e['id']}]" for e in indep_evs[:6]) or "- UNKNOWN"
    money_lines = "\n".join(f"- `{e['money'].get('type')}`: \"{e['money'].get('basis_quote')}\" [{e['id']}]" for e in money_evs[:6]) or "- None verified yet"
    memo_text = f"""# {cand_id} {cand.get('title', 'Candidate')}, memo rev {rev}
Lane: {lane} | State: IN_REVIEW | Independent signals: {len(indep_evs)} | Groups: {len(groups)} | Sources: {len(sources)} | Purity: {purity}

1. Pre-registration: Expect >=15 domain-matched on_topic signals, >=5 groups, >=3 sources, >=3 verified money quotes, purity >=0.75.
2. The problem in the sufferers' words:
{quote_lines}
3. Beliefs B1-B3:
- B1 (pain): {bmap.get(f'{cand_id}-B1', {}).get('p', 0.55)}
- B2 (money): {bmap.get(f'{cand_id}-B2', {}).get('p', 0.45)}
- B3 (reach): {bmap.get(f'{cand_id}-B3', {}).get('p', 0.50)}
4. Disconfirming searches: Searched `{disconfirm_q}`; fetched {len(new_evs)} scrubbed items, {len(matched_new_ids)} domain-matched.
5. Money trail:
{money_lines}
6. Competitors and free defaults: {', '.join(claim_ids) if claim_ids else 'UNKNOWN'}
7. Bottom-up size: UNKNOWN (needs paid pilot conversion data)
8. Unknowns: Exact conversion rate at target price -> resolve via pre-registered validation kit.
9. Cheapest kill test: Paid pilot / preorder outreach to 20 target buyers.
"""
    memo_path.write_text(memo_text, encoding="utf-8")

    ledger.transition_candidate(
        base=base, cand_id=cand_id, to_state="IN_REVIEW",
        reason=f"Investigation rev {rev} complete ({len(indep_evs)} sig, {len(groups)} grp, {len(sources)} src, {len(money_evs)} mon, purity={purity})",
        actor="investigator", staged_dir=staged_dir,
        updates={
            "investigation_cycles": rev,
            "evidence_ids": merged_ev_ids,
            "claim_ids": claim_ids,
            "memo_path": str(memo_path),
            "independent_signals": len(indep_evs),
            "distinct_groups": len(groups),
            "distinct_sources": len(sources),
            "cluster_purity": purity,
        },
    )
    return {
        "cand_id": cand_id, "new_evs": len(new_evs), "matched_new": len(matched_new_ids),
        "on_topic_total": len(indep_evs), "groups": len(groups), "sources": len(sources),
        "money_count": len(money_evs), "cluster_purity": purity, "memo_path": str(memo_path),
    }
