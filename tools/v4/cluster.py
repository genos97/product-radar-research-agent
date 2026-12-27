"""
Cluster & Hypothesis Builder (F4) for Product Radar v4.
Groups on_topic evidence into 16 sharp problem veins across Lanes A, B, and C,
enforces dedup_key & max-3/group_key, promotes >=5 signals from >=2 groups to LEAD.
"""

import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import ledger  # noqa: E402

# (slug, lane, buyer, regex)
THEME_RULES = [
    ("india_upi_refund_autopay", "B_india_consumer_smb", "Indian consumers & small merchants",
     re.compile(r"\b(?:upi|autopay|mandate|phonepe|paytm|gpay|debited|bank account|failed transaction|upi refund)\b", re.I)),
    ("india_gst_erp_reconcile", "B_india_consumer_smb", "Indian SMBs, kiranas & CAs",
     re.compile(r"\b(?:gst|gstr|gstin|tally|vyapar|khatabook|e-?invoice|eway|erpnext|frappe|hsn|tds)\b", re.I)),
    ("india_qcomm_food_refunds", "B_india_consumer_smb", "Indian urban consumers & D2C buyers",
     re.compile(r"\b(?:zomato|swiggy|blinkit|zepto|flipkart|urban company|missing item|stale food|delivery fee|order cancel)\b", re.I)),
    ("india_travel_cancel_refunds", "B_india_consumer_smb", "Indian travelers & commuters",
     re.compile(r"\b(?:makemytrip|irctc|indigo|flight cancel|pnr|ticket refund|hotel booking|convenience fee)\b", re.I)),
    ("india_fintech_broker_kyc", "B_india_consumer_smb", "Indian retail investors & credit users",
     re.compile(r"\b(?:zerodha|groww|cred|policybazaar|kyc|demat|credit card bill|hidden charge|claim rejected)\b", re.I)),
    ("india_housing_rental_ops", "B_india_consumer_smb", "Indian tenants, landlords & RWAs",
     re.compile(r"\b(?:nobroker|mygate|society|maintenance bill|security deposit|landlord|tenant|brokerage)\b", re.I)),
    ("stripe_woo_order_reconcile", "A_indie_b2b", "WooCommerce & Shopify store owners",
     re.compile(r"\b(?:woocommerce|stripe|checkout session|webhook|chargeback|dispute|pending order|shopify)\b", re.I)),
    ("wp_plugin_billing_breakage", "A_indie_b2b", "WordPress agencies & site owners",
     re.compile(r"\b(?:wordpress|wpforms|elementor|yoast|litespeed|contact form|plugin update|renewal|pro version)\b", re.I)),
    ("automation_webhook_observability", "A_indie_b2b", "Ops teams & automation builders",
     re.compile(r"\b(?:n8n|zapier|make\.com|webhook|retry|silent failure|rate limit|cron|workflow failed)\b", re.I)),
    ("jira_devops_seat_export", "A_indie_b2b", "Engineering & QA teams on Jira",
     re.compile(r"\b(?:jira|atlassian|tempo|xray|zephyr|worklog|timesheet|seat tax|jql|export csv)\b", re.I)),
    ("saas_subscription_price_shock", "A_indie_b2b", "SMBs & prosumers paying SaaS",
     re.compile(r"\b(?:price hike|price increase|pricing|subscription|per seat|enterprise tier|cancel|paywall|locked)\b", re.I)),
    ("email_html_deliverability_qa", "A_indie_b2b", "Email developers & CRM agencies",
     re.compile(r"\b(?:outlook|gmail|dark mode|dmarc|spf|dkim|deliverability|spam folder|email html|newsletter)\b", re.I)),
    ("invoice_ap_ar_reconcile", "A_indie_b2b", "Small businesses & bookkeepers",
     re.compile(r"\b(?:invoice|billing|reconcil|receipt|expense|accounting|quickbooks|xero|bookkeep)\b", re.I)),
    ("dev_cloud_billing_alerts", "A_indie_b2b", "Indie devs & small engineering teams",
     re.compile(r"\b(?:aws|vercel|cloudflare|supabase|heroku|egress|bill shock|quota|database|postgres|docker)\b", re.I)),
    ("browser_extension_privacy_paywall", "A_indie_b2b", "Prosumers & browser power users",
     re.compile(r"\b(?:firefox|extension|addon|adblock|ublock|darkreader|bitwarden|manifest v3|sync)\b", re.I)),
    ("ai_agent_cost_eval_ops", "C_exploration", "AI builders & small product teams",
     re.compile(r"\b(?:llm|openai|anthropic|token cost|hallucinat|prompt|eval|local model|ollama|mcp)\b", re.I)),
]


def classify_theme(ev: dict) -> tuple[str, str, str]:
    q = ev.get("quote", "")
    ev_lane = ev.get("lane", "A_indie_b2b")
    for slug, t_lane, buyer, pat in THEME_RULES:
        if pat.search(q):
            lane = ev_lane if ev_lane == "B_india_consumer_smb" and t_lane == "B_india_consumer_smb" else t_lane
            return f"{lane}:{slug}", lane, buyer
    fallback_slug = "india_consumer_general" if ev_lane == "B_india_consumer_smb" else "saas_workflow_general"
    return f"{ev_lane}:{fallback_slug}", ev_lane, "Small businesses & consumers"


def run_cluster(base: Path, run_id: str, staged_dir: Path) -> dict:
    ev_path = base / "v4" / "evidence.jsonl"
    all_evs = list(ledger.read_latest_by_id(ev_path, id_field="id").values())
    on_topic = [e for e in all_evs if e.get("relevance", {}).get("label") == "on_topic"]

    clusters: dict[str, dict] = {}
    seen_dedup: set[str] = set()
    for e in on_topic:
        dk = e.get("dedup_key") or e["id"]
        if dk in seen_dedup:
            continue
        seen_dedup.add(dk)
        theme_key, lane, buyer = classify_theme(e)
        c = clusters.setdefault(theme_key, {
            "theme_key": theme_key,
            "lane": lane,
            "who_pays": buyer,
            "evs": [],
            "group_counts": {},
            "sources": set(),
        })
        gk = e.get("group_key") or e["id"]
        if c["group_counts"].get(gk, 0) >= 3:
            continue
        c["group_counts"][gk] = c["group_counts"].get(gk, 0) + 1
        c["evs"].append(e)
        c["sources"].add(e.get("source_id", "unknown"))

    existing_cands = ledger.read_latest_by_id(base / "v4" / "candidates.jsonl", id_field="cand_id")
    beliefs_doc = ledger.load_beliefs(base)
    beliefs_map = beliefs_doc.setdefault("beliefs", {})

    leads_created = []
    weak_records = []

    for idx, (tkey, c) in enumerate(sorted(clusters.items()), start=1):
        n_sig = len(c["evs"])
        n_grp = len(c["group_counts"])
        if n_sig >= 5 and n_grp >= 2:
            slug = tkey.split(":")[-1]
            existing_match = next((cid for cid, cv in existing_cands.items() if cv.get("theme_key") == tkey), None)
            if existing_match:
                cand_id = existing_match
                prev = existing_cands[cand_id]
                prev_ids = list(prev.get("evidence_ids") or [])
                merged_ids = list(dict.fromkeys(prev_ids + [e["id"] for e in c["evs"]]))
                if len(merged_ids) > len(prev_ids):
                    rec = dict(prev)
                    rec["rev"] = int(rec.get("rev", 1)) + 1
                    rec["evidence_ids"] = merged_ids
                    rec["independent_signals"] = len(merged_ids)
                    rec["distinct_groups"] = max(int(rec.get("distinct_groups", 0)), n_grp)
                    rec["distinct_sources"] = max(int(rec.get("distinct_sources", 0)), len(c["sources"]))
                    ledger.stage_and_commit_jsonl(base / "v4" / "candidates.jsonl", [rec], staged_dir, id_field="cand_id")
                continue

            cand_id = f"CAND-{run_id.replace('run_', '')}-{idx:02d}"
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
                reason=f"Clustered {n_sig} independent signals across {n_grp} groups",
                actor="cluster_builder",
                staged_dir=staged_dir,
                updates={
                    "theme_key": tkey,
                    "lane": c["lane"],
                    "title": slug.replace("_", " ").title(),
                    "problem_statement": c["evs"][0]["quote"][:220],
                    "who_pays": c["who_pays"],
                    "impact": 3,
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
                "id": f"WS-{run_id}-{idx:02d}",
                "rev": 1,
                "group_key": tkey,
                "evidence_ids": [e["id"] for e in c["evs"]],
                "independent_count": n_sig,
                "last_checked": ledger.utc_now(),
            })

    if weak_records:
        ledger.stage_and_commit_jsonl(base / "v4" / "weak_signals.jsonl", weak_records, staged_dir, id_field="id")
    ledger.save_beliefs(base, beliefs_doc)
    return {"leads_created": leads_created, "weak_clusters": len(weak_records), "on_topic_total": len(on_topic)}
