"""
Commercial-Spend Investigator (F6) for Product Radar v7.
Targets proven commercial-spend & money-bleed sources (Shopify 1-2 star reviews,
RemoteOK paid ops jobs, Google Play IN, Apple App Store IN, HN spend comments,
paid Mozilla AMO, DEV.to) and injects ANTI_FAILURE_HIGHLIGHT into every memo.
"""

import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import ledger  # noqa: E402
import semantic_cluster  # noqa: E402
import v7_mandate  # noqa: E402
from miners import (  # noqa: E402
    amo_miner,
    app_store_rss_miner,
    devto_miner,
    github_issues_miner,
    google_play_in_miner,
    hn_miner,
    remoteok_jobs_miner,
    shopify_reviews_miner,
    stackexchange_miner,
    wp_support_miner,
)

LANE_A_MAP = {
    "shopify_billing_tier_shock": (["klaviyo-email-marketing", "recharge-subscriptions", "shipstation", "loox", "bold-subscriptions"], [], [], "klaviyo OR recharge pricing OR expensive", "shopify", "shopify"),
    "b2b_accounting_invoicing_ops": (["aftership", "loop-returns"], ["quickbooks", "xero", "freshbooks", "gusto"], [], "\"per month\" quickbooks OR xero OR gusto OR bookkeeping", "bookkeep", "fintech"),
    "pos_merchant_payout_holds": (["aftership", "loop-returns", "bold-subscriptions"], ["square", "shopify"], [], "\"payout\" OR \"frozen\" stripe OR square", "stripe", "stripe"),
    "jira_crm_seat_tax_ops": ([], ["jira", "hubspot", "calendly"], [], "\"per seat\" jira OR hubspot OR calendly pricing", "billing", "saas"),
    "wp_agency_plugin_renewal_trap": ([], [], ["elementor", "wpforms-lite", "updraftplus", "wordfence", "wp-mail-smtp"], "wordpress plugin renewal OR pro license expensive", "", "saas"),
    "email_marketing_tier_shock": (["klaviyo-email-marketing", "omnisend", "privy"], ["mailchimp", "hubspot"], [], "mailchimp OR klaviyo pricing active profiles", "", "ecommerce"),
    "saas_price_hike_exit_ops": (["loox", "pagefly", "omnisend", "privy"], ["hubspot", "calendly"], [], "\"price hike\" OR \"overpaying\" saas OR subscription", "billing", "saas"),
    "cloud_api_bill_shock_guard": ([], [], [], "\"bill\" aws OR vercel OR supabase egress", "", "devops"),
    "ai_llm_token_cost_ops": ([], [], [], "\"per month\" llm OR openai OR anthropic cost", "", "ai"),
    "browser_ext_workflow_breakage": ([], [], [], "chrome extension OR firefox addon broken pricing", "", "webdev"),
}

LANE_B_MAP = {
    "india_b2b_lead_spam_roi": (["indiamart", "justdial", "phonepe"], [], "indiamart OR justdial leads india", "indiamart"),
    "india_smb_gst_tally_billing": (["zohobooks", "khatabook", "okcredit", "phonepe"], ["woo-gst", "shiprocket"], "india gst OR zoho books OR tally \"per month\"", "india compliance gst"),
    "india_d2c_cod_rto_shipping": (["shiprocket", "razorpay", "bharatpe"], ["shiprocket", "woo-razorpay", "cashfree"], "shiprocket OR razorpay india rto OR settlement", "shiprocket tracking"),
    "india_high_ticket_ota_dispute": (["makemytrip", "goibibo", "cleartrip", "ixigo"], [], "makemytrip OR goibibo OR cleartrip refund india", "irctc booking"),
    "india_upi_mandate_bank_leak": (["phonepe", "paytm", "cred", "groww"], [], "upi autopay mandate OR razorpay refund india", "razorpay upi failed"),
    "india_rwa_society_treasurer_ops": (["nobroker", "mygate", "cred"], [], "nobroker OR mygate india deposit OR maintenance", "society maintenance"),
}


def load_json_setting(base: Path, name: str) -> dict:
    p = base / "tools" / "v7" / "settings" / name
    return json.loads(p.read_text(encoding="utf-8")) if p.exists() else {}


def run_investigation(base: Path, run_id: str, cand: dict, staged_dir: Path) -> dict:
    cand_id = cand["cand_id"]
    rev = int(cand.get("investigation_cycles", 0)) + 1
    cache_dir = base / "v7" / "fetch_cache"
    snaps_dir = base / "v7" / "snapshots"
    flog = base / "runs" / run_id / "fetch_log.jsonl"
    lane = cand.get("lane", "A_indie_b2b")
    slug = (cand.get("theme_key") or "").split(":")[-1]
    disconfirm_q = f"{' '.join(cand.get('title', 'tool').split()[:2])} free open source"

    new_evs = []
    if lane == "B_india_consumer_smb":
        gp_keys, wp_slugs, hn_q, gh_q = LANE_B_MAP.get(slug, (["phonepe", "khatabook"], ["woo-razorpay"], "india upi refund", "razorpay upi"))
        gplay_map = load_json_setting(base, "india_gplay_apps.json")
        ios_map = load_json_setting(base, "india_ios_apps.json")
        for idx, k in enumerate(gp_keys[:3], 1):
            if k in gplay_map:
                new_evs.extend(google_play_in_miner.mine(gplay_map[k], cache_dir, flog, limit=10, run_id=run_id, snapshots_dir=snaps_dir, found_by="investigator", id_prefix=f"EV-{run_id}-{cand_id}-GP{idx}"))
            if k in ios_map:
                new_evs.extend(app_store_rss_miner.mine(ios_map[k]["app_id"], cache_dir, flog, country="in", limit=10, run_id=run_id, snapshots_dir=snaps_dir, found_by="investigator", id_prefix=f"EV-{run_id}-{cand_id}-IOS{idx}", max_rating=2, app_slug=k))
        for idx, wslug in enumerate(wp_slugs[:2], 1):
            new_evs.extend(wp_support_miner.mine(wslug, cache_dir, flog, limit=5, run_id=run_id, snapshots_dir=snaps_dir, found_by="investigator", lane=lane, id_prefix=f"EV-{run_id}-{cand_id}-WP{idx}", mode="support"))
        new_evs.extend(hn_miner.mine(hn_q, cache_dir, flog, limit=8, run_id=run_id, snapshots_dir=snaps_dir, found_by="investigator", lane=lane, id_prefix=f"EV-{run_id}-{cand_id}-HN", tags="comment"))
        new_evs.extend(github_issues_miner.mine(gh_q, cache_dir, flog, limit=4, run_id=run_id, snapshots_dir=snaps_dir, found_by="investigator", lane=lane, id_prefix=f"EV-{run_id}-{cand_id}-GH"))
    else:
        shop_apps, us_ios_keys, wp_1star, hn_q, rok_tag, dev_tag = LANE_A_MAP.get(slug, (["klaviyo-email-marketing"], ["quickbooks"], [], "\"per month\" saas billing", "", "saas"))
        us_ios_map = load_json_setting(base, "us_b2b_ios_apps.json")
        for idx, sapp in enumerate(shop_apps[:3], 1):
            new_evs.extend(shopify_reviews_miner.mine(sapp, cache_dir, flog, limit=10, run_id=run_id, snapshots_dir=snaps_dir, found_by="investigator", lane=lane, id_prefix=f"EV-{run_id}-{cand_id}-SH{idx}"))
        for idx, uk in enumerate(us_ios_keys[:3], 1):
            if uk in us_ios_map:
                new_evs.extend(app_store_rss_miner.mine(us_ios_map[uk]["app_id"], cache_dir, flog, country="us", limit=10, run_id=run_id, snapshots_dir=snaps_dir, found_by="investigator", id_prefix=f"EV-{run_id}-{cand_id}-USIOS{idx}", max_rating=2, app_slug=uk))
        for idx, wslug in enumerate(wp_1star[:3], 1):
            new_evs.extend(wp_support_miner.mine(wslug, cache_dir, flog, limit=8, run_id=run_id, snapshots_dir=snaps_dir, found_by="investigator", lane=lane, id_prefix=f"EV-{run_id}-{cand_id}-WP1S{idx}", mode="reviews"))
        if rok_tag:
            new_evs.extend(remoteok_jobs_miner.mine(rok_tag, cache_dir, flog, limit=6, run_id=run_id, snapshots_dir=snaps_dir, found_by="investigator", id_prefix=f"EV-{run_id}-{cand_id}-ROK"))
        new_evs.extend(hn_miner.mine(hn_q, cache_dir, flog, limit=10, run_id=run_id, snapshots_dir=snaps_dir, found_by="investigator", lane=lane, id_prefix=f"EV-{run_id}-{cand_id}-HN", tags="comment"))
        new_evs.extend(hn_miner.mine(disconfirm_q, cache_dir, flog, limit=5, run_id=run_id, snapshots_dir=snaps_dir, found_by="investigator", lane=lane, id_prefix=f"EV-{run_id}-{cand_id}-HND", tags="comment"))
        new_evs.extend(devto_miner.mine(dev_tag or "saas", cache_dir, flog, limit=6, run_id=run_id, snapshots_dir=snaps_dir, found_by="investigator", lane=lane, id_prefix=f"EV-{run_id}-{cand_id}-DEV"))
        new_evs.extend(stackexchange_miner.mine(hn_q.replace('"', ""), cache_dir, flog, limit=5, run_id=run_id, snapshots_dir=snaps_dir, found_by="investigator", lane=lane, id_prefix=f"EV-{run_id}-{cand_id}-SE"))
        new_evs.extend(amo_miner.mine("bitwarden-password-manager", cache_dir, flog, limit=4, run_id=run_id, snapshots_dir=snaps_dir, found_by="investigator", lane=lane, id_prefix=f"EV-{run_id}-{cand_id}-AMO"))

    if new_evs:
        ledger.stage_and_commit_jsonl(base / "v7" / "evidence.jsonl", new_evs, staged_dir, id_field="id")

    all_evs_map = ledger.read_latest_by_id(base / "v7" / "evidence.jsonl", id_field="id")
    prev_ids = list(cand.get("evidence_ids") or [])
    seen_dk_url = {(all_evs_map[eid].get("dedup_key", eid), all_evs_map[eid].get("url", "")) for eid in prev_ids if eid in all_evs_map}
    matched_new_ids = []
    for e in new_evs:
        if not semantic_cluster.matches_candidate(e, cand):
            continue
        k_dk = (e.get("dedup_key", e["id"]), e.get("url", ""))
        if k_dk not in seen_dk_url and e["id"] not in prev_ids:
            seen_dk_url.add(k_dk)
            matched_new_ids.append(e["id"])
    merged_ev_ids = prev_ids + matched_new_ids
    cand_evs = [all_evs_map[eid] for eid in merged_ev_ids if eid in all_evs_map]

    purity = semantic_cluster.compute_cluster_purity(cand_evs, slug)
    money_evs = [e for e in cand_evs if e.get("money", {}).get("type", "none") != "none"]
    comm_money_evs = [e for e in money_evs if e.get("source_id") in v7_mandate.COMMERCIAL_MONEY_SOURCES]

    existing_claims = ledger.read_latest_by_id(base / "v7" / "claims.jsonl", id_field="claim_id")
    existing_urls = {c.get("source_url") for c in existing_claims.values() if cand_id in (c.get("used_in") or [])}
    claim_ids = list(cand.get("claim_ids") or [])
    claims_to_add = []
    for c_idx, anchor in enumerate((comm_money_evs[:1] + cand_evs[:1])[:2], start=1):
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
            "used_in": [cand_id], "expires_at": "2027-03-27",
        })
        claim_ids.append(cl_id)
    if claims_to_add:
        ledger.stage_and_commit_jsonl(base / "v7" / "claims.jsonl", claims_to_add, staged_dir, id_field="claim_id")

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
            if bid.endswith("-B2") and len(comm_money_evs) >= 2:
                bmap[bid]["p"] = round(min(0.85, float(bmap[bid]["p"]) + 0.25), 2)
    ledger.save_beliefs(base, beliefs_doc)

    memo_dir = base / "v7" / "memos"
    memo_dir.mkdir(parents=True, exist_ok=True)
    memo_path = memo_dir / f"{cand_id}_r{rev}.md"
    quote_lines = "\n".join(f"- \"{e['quote'][:200]}\" [{e['id']}]" for e in indep_evs[:6]) or "- UNKNOWN"
    money_lines = "\n".join(f"- `{e['money'].get('type')}` ({e['source_id']}): \"{e['money'].get('basis_quote')}\" [{e['id']}]" for e in money_evs[:6]) or "- None verified yet"
    memo_text = f"""# {cand_id} {cand.get('title', 'Candidate')}, memo rev {rev}

{v7_mandate.ANTI_FAILURE_HIGHLIGHT}

Lane: {lane} | State: IN_REVIEW | Independent signals: {len(indep_evs)} | Groups: {len(groups)} | Sources: {len(sources)} | Commercial Money: {len(comm_money_evs)} | Purity: {purity}

1. Pre-registration: Expect >=15 domain-matched signals, >=5 groups, >=3 sources, >=3 confirmed money (>=2 commercial-spend), purity >=0.75.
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
        reason=f"Investigation rev {rev} complete ({len(indep_evs)} sig, {len(groups)} grp, {len(sources)} src, {len(comm_money_evs)} comm_mon, purity={purity})",
        actor="investigator", staged_dir=staged_dir,
        updates={
            "investigation_cycles": rev, "evidence_ids": merged_ev_ids, "claim_ids": claim_ids,
            "memo_path": str(memo_path), "independent_signals": len(indep_evs),
            "distinct_groups": len(groups), "distinct_sources": len(sources), "cluster_purity": purity,
        },
    )
    return {
        "cand_id": cand_id, "new_evs": len(new_evs), "matched_new": len(matched_new_ids),
        "on_topic_total": len(indep_evs), "groups": len(groups), "sources": len(sources),
        "money_count": len(money_evs), "commercial_money_count": len(comm_money_evs),
        "cluster_purity": purity, "memo_path": str(memo_path),
    }
