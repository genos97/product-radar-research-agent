"""
Semantic Clustering & Purity Gate (F4) for Product Radar v6.
13 sharp commercial-spend verticals across Lanes A, B, and C.
Strict Lane A vs Lane B isolation, (dedup_key, url) dedup, zero *_general catch-alls.
"""

import re
import sys
from collections import Counter
from pathlib import Path
import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))
import ledger  # noqa: E402

TOKEN_PAT = re.compile(r"[a-z0-9]{2,}")

# (slug, lane, buyer, prototype_doc, must_match_regex, exclude_regex)
VERTICALS = [
    # Lane A: Indie B2B Commercial Spend & Ops
    ("shopify_billing_tier_shock", "A_indie_b2b", "Shopify & D2C merchants paying $100-$2,000/mo apps",
     "shopify klaviyo recharge shipstation billing active profiles tier price hike overpaying cancel subscription loox pagefly aftership printful smile bold loop omnisend privy tidio mailchimp charged billed plan monthly order cost app support trust",
     re.compile(r"\b(?:shopify|klaviyo|recharge|shipstation|aftership|gorgias|active profiles|tier|overpaying|loox|pagefly|printful|smile|bold|loop|omnisend|privy|tidio|mailchimp|billed|charged)\b", re.I),
     re.compile(r"\b(?:zomato|swiggy|makemytrip|khatabook|vyapar|phonepe)\b", re.I)),

    ("b2b_manual_finance_reconcile", "A_indie_b2b", "SMBs, finance ops & bookkeepers",
     "invoice bookkeeping accounts payable receivable quickbooks xero reconcile bank statement payroll hiring analyst billing ops workflow manual",
     re.compile(r"\b(?:invoice|bookkeep|accounts payable|accounts receivable|quickbooks|xero|reconcil|payroll|finance ops|revops)\b", re.I),
     re.compile(r"\b(?:bitwarden|firefox|elementor|zomato|swiggy)\b", re.I)),

    ("saas_price_hike_exit_ops", "A_indie_b2b", "SMBs & prosumers hit by SaaS price hikes",
     "saas price hike price increase per seat tier cliff renewal shock cancel subscription overcharged charged billed plan monthly trust expensive",
     re.compile(r"\b(?:price hike|price increase|per seat|tier|subscription|renewal|cancel|overcharg|billing)\b", re.I),
     re.compile(r"\b(?:bitwarden|firefox|raspberry pi|mullenweg|wp engine|zomato|swiggy)\b", re.I)),

    ("stripe_ecom_dispute_reconcile", "A_indie_b2b", "WooCommerce & SaaS merchants on Stripe",
     "stripe webhook checkout session chargeback dispute pending order payment reconcile payout",
     re.compile(r"\bstripe\b|\bwoocommerce\b.{0,80}\b(?:webhook|checkout|payment|chargeback|dispute|pending order)\b", re.I),
     re.compile(r"\b(?:bitwarden|firefox|makemytrip|zomato|swiggy|mullenweg|wp engine)\b", re.I)),

    ("qa_ops_test_seat_tax", "A_indie_b2b", "Engineering & QA teams",
     "jira atlassian tempo xray zephyr worklog timesheet seat tax qa engineer playwright export csv",
     re.compile(r"\b(?:jira|atlassian|tempo|xray|zephyr|worklog|timesheet|seat tax|qa engineer|test management)\b", re.I),
     re.compile(r"\b(?:zomato|swiggy|khatabook)\b", re.I)),

    ("email_deliverability_html_qa", "A_indie_b2b", "Email marketers & CRM agencies",
     "outlook gmail dark mode dmarc spf dkim deliverability spam folder email html litmus smtp",
     re.compile(r"\b(?:outlook|gmail|dark mode|dmarc|spf|dkim|deliverability|spam folder|email html|litmus|wp-mail-smtp)\b", re.I),
     re.compile(r"\b(?:zomato|swiggy|khatabook)\b", re.I)),

    ("cloud_api_bill_shock_guard", "A_indie_b2b", "Indie devs & small engineering teams",
     "aws vercel cloudflare supabase heroku egress bill shock quota database postgres docker",
     re.compile(r"\b(?:aws|vercel|cloudflare|supabase|heroku|egress|bill shock|quota|postgres)\b", re.I),
     re.compile(r"\b(?:zomato|swiggy|khatabook)\b", re.I)),

    # Lane B: India Consumer & SMB Money Bleed
    ("india_smb_gst_billing_sync", "B_india_consumer_smb", "Indian SMBs, kiranas & CAs",
     "gst gstr gstin tally vyapar khatabook e-invoice eway erpnext frappe india compliance tds billing ledger gplay ios_in shopkeeper merchant accounting sync",
     re.compile(r"\b(?:gst|gstr|gstin|tally|vyapar|khatabook|e-?invoice|eway|erpnext|frappe|hsn|tds|khata|udhar|business)\b", re.I),
     re.compile(r"\b(?:shopify|klaviyo|bitwarden|elementor)\b", re.I)),

    ("india_d2c_cod_shipping_rto", "B_india_consumer_smb", "Indian D2C brands & marketplace sellers",
     "shiprocket rto cod courier shipping weight discrepancy razorpay order delivery tracking",
     re.compile(r"\b(?:shiprocket|rto|cod|weight discrepancy|courier|awb|woo-razorpay|cashfree)\b", re.I),
     re.compile(r"\b(?:klaviyo|bitwarden|elementor)\b", re.I)),

    ("india_upi_autopay_leak_guard", "B_india_consumer_smb", "Indian consumers & small merchants",
     "upi autopay mandate phonepe paytm gpay cred debited bank account failed transaction refund stuck gplay ios_in payment charged money wallet customer support",
     re.compile(r"\b(?:upi|autopay|mandate|phonepe|paytm|gpay|cred|debited|bank|razorpay|cashfree|refund|money|payment|transaction|deducted|wallet|account|charged)\b", re.I),
     re.compile(r"\b(?:shopify|klaviyo|bitwarden|elementor|jira)\b", re.I)),

    ("india_rental_society_billing", "B_india_consumer_smb", "Indian tenants, landlords & RWAs",
     "nobroker mygate society maintenance bill security deposit landlord tenant brokerage subscription gplay ios_in flat apartment gate visitor paid",
     re.compile(r"\b(?:nobroker|mygate|society|maintenance|deposit|landlord|tenant|brokerage|rent)\b", re.I),
     re.compile(r"\b(?:shopify|klaviyo|jira)\b", re.I)),

    ("india_travel_qcomm_fee_loss", "B_india_consumer_smb", "Indian travelers & urban quick-commerce buyers",
     "zomato swiggy blinkit makemytrip irctc flipkart cancellation fee convenience fee missing item refund gplay ios_in food delivery hotel flight booking cancelled wrong charged",
     re.compile(r"\b(?:zomato|swiggy|blinkit|makemytrip|irctc|flipkart|cancellation|convenience fee|missing item|order|food|delivery|flight|hotel|booking|refund|cancelled)\b", re.I),
     re.compile(r"\b(?:shopify|klaviyo|jira)\b", re.I)),

    # Lane C: Exploration
    ("ai_llm_token_cost_ops", "C_exploration", "AI builders & small product teams",
     "llm openai anthropic claude token cost meter drift callback api cost prompt eval mcp server",
     re.compile(r"\b(?:llm|openai|anthropic|claude|token cost|hallucinat|prompt|eval|ollama|mcp|langchain)\b", re.I),
     re.compile(r"\b(?:bitwarden|wpforms|elementor)\b", re.I)),
]

VERTICAL_MAP = {v[0]: v for v in VERTICALS}


def tfidf_cosine(text_a: str, text_b: str) -> float:
    ta = TOKEN_PAT.findall((text_a or "").lower())
    tb = TOKEN_PAT.findall((text_b or "").lower())
    if not ta or not tb:
        return 0.0
    ca, cb = Counter(ta), Counter(tb)
    vocab = sorted(set(ca.keys()) | set(cb.keys()))
    va = np.array([ca[w] for w in vocab], dtype=float)
    vb = np.array([cb[w] for w in vocab], dtype=float)
    na, nb = np.linalg.norm(va), np.linalg.norm(vb)
    if na == 0.0 or nb == 0.0:
        return 0.0
    return float(np.dot(va, vb) / (na * nb))


def classify_vertical(ev: dict) -> tuple[str, str, str, float] | None:
    q = ev.get("quote", "")
    ctx_text = f"{ev.get('group_key', '')} {q}".strip()
    ev_lane = ev.get("lane", "A_indie_b2b")
    best = None
    best_sim = -1.0
    for slug, v_lane, buyer, proto, must_pat, excl_pat in VERTICALS:
        if ev_lane == "B_india_consumer_smb" and v_lane != "B_india_consumer_smb":
            continue
        if ev_lane != "B_india_consumer_smb" and v_lane == "B_india_consumer_smb":
            continue
        if excl_pat.search(ctx_text) or not must_pat.search(ctx_text):
            continue
        sim = tfidf_cosine(ctx_text, proto)
        if sim >= 0.06 and sim > best_sim:
            best_sim = sim
            best = (f"{v_lane}:{slug}", v_lane, buyer, round(sim, 4))
    return best


def matches_candidate(ev: dict, cand: dict) -> bool:
    if ev.get("relevance", {}).get("label") != "on_topic":
        return False
    cand_lane = cand.get("lane", "A_indie_b2b")
    ev_lane = ev.get("lane", "A_indie_b2b")
    if cand_lane == "B_india_consumer_smb" and ev_lane != "B_india_consumer_smb":
        return False
    if cand_lane != "B_india_consumer_smb" and ev_lane == "B_india_consumer_smb":
        return False
    slug = (cand.get("theme_key") or "").split(":")[-1]
    spec = VERTICAL_MAP.get(slug)
    if not spec:
        return False
    _, _, _, proto, must_pat, excl_pat = spec
    ctx_text = f"{ev.get('group_key', '')} {ev.get('quote', '')}".strip()
    if excl_pat.search(ctx_text) or not must_pat.search(ctx_text):
        return False
    return tfidf_cosine(ctx_text, proto) >= 0.06


def compute_cluster_purity(evs: list[dict], slug: str) -> float:
    spec = VERTICAL_MAP.get(slug)
    if not spec or not evs:
        return 0.0
    _, v_lane, _, proto, must_pat, excl_pat = spec
    clean_cnt = 0
    for e in evs:
        ctx_text = f"{e.get('group_key', '')} {e.get('quote', '')}".strip()
        e_lane = e.get("lane", "A_indie_b2b")
        lane_ok = (e_lane == v_lane) or (v_lane != "B_india_consumer_smb" and e_lane != "B_india_consumer_smb")
        if lane_ok and e.get("relevance", {}).get("label") == "on_topic" and must_pat.search(ctx_text) and not excl_pat.search(ctx_text) and tfidf_cosine(ctx_text, proto) >= 0.06:
            clean_cnt += 1
    return round(clean_cnt / len(evs), 4)


def run_cluster(base: Path, run_id: str, staged_dir: Path) -> dict:
    ev_path = base / "v6" / "evidence.jsonl"
    all_evs = list(ledger.read_latest_by_id(ev_path, id_field="id").values())
    on_topic = [e for e in all_evs if e.get("relevance", {}).get("label") == "on_topic"]

    clusters: dict[str, dict] = {}
    unmatched_evs = []
    seen_dk_url: set[tuple[str, str]] = set()

    for e in on_topic:
        dk_url = (e.get("dedup_key") or e["id"], e.get("url") or "")
        if dk_url in seen_dk_url:
            continue
        seen_dk_url.add(dk_url)
        match = classify_vertical(e)
        if not match:
            unmatched_evs.append(e)
            continue
        tkey, lane, buyer, _ = match
        c = clusters.setdefault(tkey, {
            "theme_key": tkey, "lane": lane, "who_pays": buyer,
            "evs": [], "group_counts": {}, "sources": set(),
        })
        gk = e.get("group_key") or e["id"]
        if c["group_counts"].get(gk, 0) >= 3:
            continue
        c["group_counts"][gk] = c["group_counts"].get(gk, 0) + 1
        c["evs"].append(e)
        c["sources"].add(e.get("source_id", "unknown"))

    existing_cands = ledger.read_latest_by_id(base / "v6" / "candidates.jsonl", id_field="cand_id")
    beliefs_doc = ledger.load_beliefs(base)
    beliefs_map = beliefs_doc.setdefault("beliefs", {})
    all_evs_map = {e["id"]: e for e in all_evs}

    leads_created = []
    weak_records = []

    for idx, (tkey, c) in enumerate(sorted(clusters.items()), start=1):
        slug = tkey.split(":")[-1]
        purity = compute_cluster_purity(c["evs"], slug)
        n_sig = len(c["evs"])
        n_grp = len(c["group_counts"])
        if n_sig >= 5 and n_grp >= 2 and purity >= 0.70:
            existing_match = next((cid for cid, cv in existing_cands.items() if cv.get("theme_key") == tkey), None)
            if existing_match:
                cand_id = existing_match
                prev = existing_cands[cand_id]
                prev_ids = list(prev.get("evidence_ids") or [])
                prev_dk = {(all_evs_map[eid].get("dedup_key", eid), all_evs_map[eid].get("url", "")) for eid in prev_ids if eid in all_evs_map}
                merged_ids = list(prev_ids)
                for e in c["evs"]:
                    k_dk = (e.get("dedup_key", e["id"]), e.get("url", ""))
                    if k_dk not in prev_dk and e["id"] not in merged_ids:
                        prev_dk.add(k_dk)
                        merged_ids.append(e["id"])
                if len(merged_ids) > len(prev_ids):
                    merged_evs = [all_evs_map[eid] for eid in merged_ids if eid in all_evs_map]
                    rec = dict(prev)
                    rec["rev"] = int(rec.get("rev", 1)) + 1
                    rec["evidence_ids"] = merged_ids
                    rec["independent_signals"] = len(merged_ids)
                    rec["distinct_groups"] = len({e.get("group_key", e["id"]) for e in merged_evs})
                    rec["distinct_sources"] = len({e.get("source_id", "unknown") for e in merged_evs})
                    rec["cluster_purity"] = compute_cluster_purity(merged_evs, slug)
                    ledger.stage_and_commit_jsonl(base / "v6" / "candidates.jsonl", [rec], staged_dir, id_field="cand_id")
                continue

            cand_id = f"V6-CAND-{run_id.replace('v6_run_', '')}-{idx:02d}"
            ev_ids = [e["id"] for e in c["evs"]]
            b_ids = [f"{cand_id}-B1", f"{cand_id}-B2", f"{cand_id}-B3"]
            beliefs_map[b_ids[0]] = {
                "belief_id": b_ids[0], "cand_id": cand_id,
                "statement": f"{c['who_pays']} repeatedly lose time/money on {slug.replace('_', ' ')}",
                "p": 0.55, "falsifiers": ["Built-in platform feature solves it natively"],
                "support_ids": ev_ids[:5], "against_ids": [], "test_status": "untested",
                "last_tested_at": None, "history": [],
            }
            beliefs_map[b_ids[1]] = {
                "belief_id": b_ids[1], "cand_id": cand_id,
                "statement": f"{c['who_pays']} already pay or lose money over {slug.replace('_', ' ')}",
                "p": 0.45, "falsifiers": ["Nobody pays; only free bug reports exist"],
                "support_ids": [e["id"] for e in c["evs"] if e.get("money", {}).get("type", "none") != "none"][:5],
                "against_ids": [], "test_status": "untested",
                "last_tested_at": None, "history": [],
            }
            beliefs_map[b_ids[2]] = {
                "belief_id": b_ids[2], "cand_id": cand_id,
                "statement": f"{c['who_pays']} can be reached cheaply via app marketplaces/communities",
                "p": 0.50, "falsifiers": ["Requires enterprise outbound sales"],
                "support_ids": [], "against_ids": [], "test_status": "untested",
                "last_tested_at": None, "history": [],
            }

            ledger.transition_candidate(
                base=base, cand_id=cand_id, to_state="LEAD",
                reason=f"Clustered {n_sig} signals across {n_grp} groups (purity={purity})",
                actor="semantic_cluster", staged_dir=staged_dir,
                updates={
                    "theme_key": tkey, "lane": c["lane"], "title": slug.replace("_", " ").title(),
                    "problem_statement": c["evs"][0]["quote"][:220], "who_pays": c["who_pays"],
                    "impact": 3, "cluster_purity": purity,
                    "hard_limit_check": {"limit": "none", "verdict": "pass", "evidence_ids": []},
                    "investigation_cycles": 0, "imported_v3": False, "evidence_ids": ev_ids,
                    "independent_signals": n_sig, "distinct_groups": n_grp,
                    "distinct_sources": len(c["sources"]), "claim_ids": [], "belief_ids": b_ids,
                    "memo_path": None, "scores": {}, "rank_rating": 1500.0,
                    "revive_if": "", "next_review_at": None,
                },
            )
            leads_created.append(cand_id)
        else:
            weak_records.append({
                "id": f"WS-{run_id}-{idx:02d}", "rev": 1, "group_key": tkey,
                "evidence_ids": [e["id"] for e in c["evs"]], "independent_count": n_sig,
                "purity": purity, "last_checked": ledger.utc_now(),
            })

    if unmatched_evs:
        weak_records.append({
            "id": f"WS-{run_id}-UNMATCHED", "rev": 1, "group_key": "unmatched_no_general_allowed",
            "evidence_ids": [e["id"] for e in unmatched_evs], "independent_count": len(unmatched_evs),
            "last_checked": ledger.utc_now(),
        })
    if weak_records:
        ledger.stage_and_commit_jsonl(base / "v6" / "weak_signals.jsonl", weak_records, staged_dir, id_field="id")
    ledger.save_beliefs(base, beliefs_doc)
    return {"leads_created": leads_created, "weak_clusters": len(weak_records), "on_topic_total": len(on_topic)}
