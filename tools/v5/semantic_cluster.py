"""
Semantic Clustering & Purity Gate (F4) for Product Radar v5.
- Bans general catch-all buckets (unmatched rows -> v5/weak_signals.jsonl).
- Uses domain anchors + exclusion rules + pure-numpy TF-IDF cosine similarity
  against each vertical's core job prototype.
- Computes deterministic cluster_purity (0.0-1.0) and enforces >= 0.70 for LEAD.
"""

import math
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
    ("india_upi_refund_autopay", "B_india_consumer_smb", "Indian consumers & small merchants",
     "upi payment debited failed transaction refund stuck autopay mandate phonepe paytm gpay bank account",
     re.compile(r"\b(?:upi|autopay|mandate|phonepe|paytm|gpay|debited|bank|razorpay|cashfree|upi refund)\b", re.I),
     re.compile(r"\b(?:wordpress|woocommerce|elementor|bitwarden|firefox|jira)\b", re.I)),

    ("india_gst_erp_reconcile", "B_india_consumer_smb", "Indian SMBs, kiranas & CAs",
     "gst gstr-2b e-invoice eway bill tally vyapar khatabook erpnext frappe india compliance tds hsn",
     re.compile(r"\b(?:gst|gstr|gstin|tally|vyapar|khatabook|e-?invoice|eway|erpnext|frappe|hsn|tds|india.?compliance)\b", re.I),
     re.compile(r"\b(?:bitwarden|firefox|elementor)\b", re.I)),

    ("india_qcomm_food_refunds", "B_india_consumer_smb", "Indian urban consumers & D2C buyers",
     "zomato swiggy blinkit zepto flipkart shiprocket missing item delivery refund refused order cancel",
     re.compile(r"\b(?:zomato|swiggy|blinkit|zepto|flipkart|shiprocket|urban company|missing item|stale food|delivery fee)\b", re.I),
     re.compile(r"\b(?:wordpress|jira|bitwarden)\b", re.I)),

    ("india_travel_cancel_refunds", "B_india_consumer_smb", "Indian travelers & commuters",
     "makemytrip irctc indigo flight cancel pnr ticket refund hotel booking convenience fee",
     re.compile(r"\b(?:makemytrip|irctc|indigo|flight cancel|pnr|ticket refund|hotel booking|convenience fee)\b", re.I),
     re.compile(r"\b(?:wordpress|jira|bitwarden)\b", re.I)),

    ("india_fintech_broker_kyc", "B_india_consumer_smb", "Indian retail investors & credit users",
     "zerodha groww cred policybazaar kyc demat credit card bill hidden charge claim rejected",
     re.compile(r"\b(?:zerodha|groww|cred|policybazaar|kyc|demat|credit card bill|hidden charge|claim rejected)\b", re.I),
     re.compile(r"\b(?:wordpress|jira|bitwarden)\b", re.I)),

    ("india_housing_rental_ops", "B_india_consumer_smb", "Indian tenants, landlords & RWAs",
     "nobroker mygate society maintenance bill security deposit landlord tenant brokerage",
     re.compile(r"\b(?:nobroker|mygate|society|maintenance bill|security deposit|landlord|tenant|brokerage)\b", re.I),
     re.compile(r"\b(?:wordpress|jira|bitwarden)\b", re.I)),

    ("stripe_woo_order_reconcile", "A_indie_b2b", "WooCommerce & Shopify store owners",
     "woocommerce stripe checkout session webhook failed order pending stuck chargeback dispute reconcile",
     re.compile(r"\bstripe\b|\bwoocommerce\b.{0,80}\b(?:webhook|checkout|payment|chargeback|dispute|pending order)\b", re.I),
     re.compile(r"\b(?:bitwarden|firefox|makemytrip|zomato|swiggy|mullenweg|wp engine)\b", re.I)),

    ("wp_plugin_outage_guard", "A_indie_b2b", "WordPress agencies & site owners",
     "wordpress plugin update fatal error php broke site wpforms elementor yoast wp-admin lockout",
     re.compile(r"\b(?:wordpress|wpforms|elementor|yoast|litespeed|contact form|wp-admin|plugin update|fatal error)\b", re.I),
     re.compile(r"\b(?:bitwarden|firefox|5 stars|makes website building much easier)\b", re.I)),

    ("automation_webhook_observability", "A_indie_b2b", "Ops teams & automation builders",
     "n8n zapier make webhook retry silent failure rate limit workflow broken dead letter",
     re.compile(r"\b(?:n8n|zapier|make\.com|webhook|retry|silent failure|rate limit|workflow failed)\b", re.I),
     re.compile(r"\b(?:bitwarden|firefox|elementor)\b", re.I)),

    ("jira_devops_seat_export", "A_indie_b2b", "Engineering & QA teams on Jira",
     "jira atlassian tempo xray zephyr worklog timesheet seat tax jql export csv timeout",
     re.compile(r"\b(?:jira|atlassian|tempo|xray|zephyr|worklog|timesheet|seat tax|jql)\b", re.I),
     re.compile(r"\b(?:bitwarden|firefox|elementor)\b", re.I)),

    ("saas_subscription_price_shock", "A_indie_b2b", "SMBs & prosumers paying SaaS",
     "saas price hike price increase per seat tier cliff billing shock cancel subscription renewal",
     re.compile(r"\b(?:price hike|price increase|per seat|tier|subscription|renewal|cancel|paywall|pricing)\b", re.I),
     re.compile(r"\b(?:bitwarden|firefox|raspberry pi|goldman sachs|prosus)\b", re.I)),

    ("email_html_deliverability_qa", "A_indie_b2b", "Email developers & CRM agencies",
     "outlook gmail dark mode dmarc spf dkim deliverability spam folder email html litmus",
     re.compile(r"\b(?:outlook|gmail|dark mode|dmarc|spf|dkim|deliverability|spam folder|email html|litmus)\b", re.I),
     re.compile(r"\b(?:bitwarden|firefox|elementor)\b", re.I)),

    ("invoice_ap_ar_reconcile", "A_indie_b2b", "Small businesses & bookkeepers",
     "invoice billing reconcile receipt expense accounting quickbooks xero bookkeeper bank statement",
     re.compile(r"\b(?:invoice|reconcil|receipt|expense|accounting|quickbooks|xero|bookkeep|ap/ar|ledger)\b", re.I),
     re.compile(r"\b(?:bitwarden|firefox|elementor|raspberry pi)\b", re.I)),

    ("dev_cloud_billing_alerts", "A_indie_b2b", "Indie devs & small engineering teams",
     "aws vercel cloudflare supabase heroku egress bill shock quota database postgres docker",
     re.compile(r"\b(?:aws|vercel|cloudflare|supabase|heroku|egress|bill shock|quota|postgres|docker)\b", re.I),
     re.compile(r"\b(?:bitwarden|firefox|elementor)\b", re.I)),

    ("ai_agent_cost_eval_ops", "C_exploration", "AI builders & small product teams",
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
    ev_lane = ev.get("lane", "A_indie_b2b")
    best = None
    best_sim = -1.0
    for slug, v_lane, buyer, proto, must_pat, excl_pat in VERTICALS:
        # Strict lane isolation: B_india_consumer_smb only matches Lane B; A/C never mix with B
        if ev_lane == "B_india_consumer_smb" and v_lane != "B_india_consumer_smb":
            continue
        if ev_lane != "B_india_consumer_smb" and v_lane == "B_india_consumer_smb":
            continue
        if excl_pat.search(q):
            continue
        if not must_pat.search(q):
            continue
        sim = tfidf_cosine(q, proto)
        if sim > best_sim:
            best_sim = sim
            best = (f"{v_lane}:{slug}", v_lane, buyer, round(sim, 4))
    return best


def matches_candidate(ev: dict, cand: dict) -> bool:
    """Used by Investigator (F6) so off-topic or cross-lane rows never pollute a candidate."""
    if ev.get("relevance", {}).get("label") != "on_topic":
        return False
    cand_lane = cand.get("lane", "A_indie_b2b")
    ev_lane = ev.get("lane", "A_indie_b2b")
    if cand_lane == "B_india_consumer_smb" and ev_lane != "B_india_consumer_smb":
        return False
    if cand_lane != "B_india_consumer_smb" and ev_lane == "B_india_consumer_smb":
        return False
    tkey = cand.get("theme_key", "")
    slug = tkey.split(":")[-1]
    spec = VERTICAL_MAP.get(slug)
    if not spec:
        return False
    _, _, _, proto, must_pat, excl_pat = spec
    q = ev.get("quote", "")
    if excl_pat.search(q) or not must_pat.search(q):
        return False
    return tfidf_cosine(q, proto) >= 0.09


def compute_cluster_purity(evs: list[dict], slug: str) -> float:
    spec = VERTICAL_MAP.get(slug)
    if not spec or not evs:
        return 0.0
    _, v_lane, _, proto, must_pat, excl_pat = spec
    clean_cnt = 0
    for e in evs:
        q = e.get("quote", "")
        e_lane = e.get("lane", "A_indie_b2b")
        lane_ok = (e_lane == v_lane) or (v_lane != "B_india_consumer_smb" and e_lane != "B_india_consumer_smb")
        if lane_ok and e.get("relevance", {}).get("label") == "on_topic" and must_pat.search(q) and not excl_pat.search(q) and tfidf_cosine(q, proto) >= 0.09:
            clean_cnt += 1
    return round(clean_cnt / len(evs), 4)


def run_cluster(base: Path, run_id: str, staged_dir: Path) -> dict:
    ev_path = base / "v5" / "evidence.jsonl"
    all_evs = list(ledger.read_latest_by_id(ev_path, id_field="id").values())
    on_topic = [e for e in all_evs if e.get("relevance", {}).get("label") == "on_topic"]

    clusters: dict[str, dict] = {}
    unmatched_evs = []
    seen_dedup: set[str] = set()

    for e in on_topic:
        dk = e.get("dedup_key") or e["id"]
        if dk in seen_dedup:
            continue
        seen_dedup.add(dk)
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

    existing_cands = ledger.read_latest_by_id(base / "v5" / "candidates.jsonl", id_field="cand_id")
    beliefs_doc = ledger.load_beliefs(base)
    beliefs_map = beliefs_doc.setdefault("beliefs", {})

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
                all_evs_map = {e["id"]: e for e in all_evs}
                seen_dk_url = {(all_evs_map[eid].get("dedup_key", eid), all_evs_map[eid].get("url", "")) for eid in prev_ids if eid in all_evs_map}
                merged_ids = list(prev_ids)
                for e in c["evs"]:
                    key = (e.get("dedup_key", e["id"]), e.get("url", ""))
                    if key not in seen_dk_url and e["id"] not in merged_ids:
                        seen_dk_url.add(key)
                        merged_ids.append(e["id"])
                if len(merged_ids) > len(prev_ids):
                    rec = dict(prev)
                    rec["rev"] = int(rec.get("rev", 1)) + 1
                    rec["evidence_ids"] = merged_ids
                    rec["independent_signals"] = len(merged_ids)
                    rec["distinct_groups"] = max(int(rec.get("distinct_groups", 0)), n_grp)
                    rec["distinct_sources"] = max(int(rec.get("distinct_sources", 0)), len(c["sources"]))
                    rec["cluster_purity"] = purity
                    ledger.stage_and_commit_jsonl(base / "v5" / "candidates.jsonl", [rec], staged_dir, id_field="cand_id")
                continue

            cand_id = f"V5-CAND-{run_id.replace('v5_run_', '')}-{idx:02d}"
            ev_ids = [e["id"] for e in c["evs"]]
            b_ids = [f"{cand_id}-B1", f"{cand_id}-B2", f"{cand_id}-B3"]
            beliefs_map[b_ids[0]] = {
                "belief_id": b_ids[0], "cand_id": cand_id,
                "statement": f"{c['who_pays']} repeatedly lose time/money on {slug.replace('_', ' ')}",
                "p": 0.55, "falsifiers": ["Built-in OS/platform feature solves it natively"],
                "support_ids": ev_ids[:5], "against_ids": [], "test_status": "untested",
                "last_tested_at": None, "history": [],
            }
            beliefs_map[b_ids[1]] = {
                "belief_id": b_ids[1], "cand_id": cand_id,
                "statement": f"{c['who_pays']} already pay or lose money over {slug.replace('_', ' ')}",
                "p": 0.45, "falsifiers": ["Nobody pays; only free workarounds used"],
                "support_ids": [e["id"] for e in c["evs"] if e.get("money", {}).get("type", "none") != "none"][:5],
                "against_ids": [], "test_status": "untested",
                "last_tested_at": None, "history": [],
            }
            beliefs_map[b_ids[2]] = {
                "belief_id": b_ids[2], "cand_id": cand_id,
                "statement": f"{c['who_pays']} can be reached cheaply via communities/SEO",
                "p": 0.50, "falsifiers": ["Requires enterprise outbound sales"],
                "support_ids": [], "against_ids": [], "test_status": "untested",
                "last_tested_at": None, "history": [],
            }

            ledger.transition_candidate(
                base=base,
                cand_id=cand_id,
                to_state="LEAD",
                reason=f"Clustered {n_sig} signals across {n_grp} groups (purity={purity})",
                actor="semantic_cluster",
                staged_dir=staged_dir,
                updates={
                    "theme_key": tkey,
                    "lane": c["lane"],
                    "title": slug.replace("_", " ").title(),
                    "problem_statement": c["evs"][0]["quote"][:220],
                    "who_pays": c["who_pays"],
                    "impact": 3,
                    "cluster_purity": purity,
                    "hard_limit_check": {"limit": "none", "verdict": "pass", "evidence_ids": []},
                    "investigation_cycles": 0,
                    "imported_v3": False,
                    "evidence_ids": ev_ids,
                    "independent_signals": n_sig,
                    "distinct_groups": n_grp,
                    "distinct_sources": len(c["sources"]),
                    "claim_ids": [],
                    "belief_ids": b_ids,
                    "memo_path": None,
                    "scores": {},
                    "rank_rating": 1500.0,
                    "revive_if": "",
                    "next_review_at": None,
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
        ledger.stage_and_commit_jsonl(base / "v5" / "weak_signals.jsonl", weak_records, staged_dir, id_field="id")
    ledger.save_beliefs(base, beliefs_doc)
    return {"leads_created": leads_created, "weak_clusters": len(weak_records), "on_topic_total": len(on_topic)}
