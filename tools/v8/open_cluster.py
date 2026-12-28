"""
Open Semantic Clustering & Novelty Scorer (F4) for Product Radar v8.
- RETIRES the 16 hard-coded vertical buckets!
- Keeps old 16 vertical prototypes ONLY in KNOWN_TERRITORY_PROTOS to compute novelty_score.
- Uses pure-numpy word + char-ngram TF-IDF + SVD dense embeddings + agglomerative cosine clustering
  + cross-mode workflow_key join.
- Enforces Part 7.2 2-Mode Assembly Rule (shift M1 alone or M5 aggregate can NEVER form a LEAD).
"""

import datetime
import re
import sys
from collections import Counter
from pathlib import Path
import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))
import extractor  # noqa: E402
import ledger  # noqa: E402
import v8_mandate  # noqa: E402

TOKEN_PAT = re.compile(r"[a-z0-9]{2,}")
STOPWORDS = {"the", "and", "for", "that", "this", "with", "you", "are", "was", "have", "not", "but", "they", "from", "all", "can", "just", "app", "very", "even", "one", "get", "out", "when", "what", "will", "there", "more", "about", "has", "had"}

KNOWN_TERRITORY_PROTOS = [
    ("shopify_billing_tier_shock", "shopify aftership printful smile bold loop recharge shipstation billing tier price hike overpaying cancel subscription charged billed plan monthly"),
    ("b2b_accounting_invoicing_ops", "quickbooks xero freshbooks gusto invoice bookkeeping accounts payable receivable reconcile bank statement payroll hiring analyst billing ops"),
    ("pos_merchant_payout_holds", "square pos stripe merchant payout frozen hold reserve chargeback dispute instant transfer fee hardware terminal"),
    ("jira_crm_seat_tax_ops", "jira hubspot calendly atlassian tempo xray crm seat tax renewal workflow licensing pricing upgrade"),
    ("wp_agency_plugin_renewal_trap", "elementor wpforms wp-mail-smtp updraftplus wordfence all-in-one-wp-migration plugin renewal pro license upsell nag broken update backup"),
    ("email_marketing_tier_shock", "mailchimp klaviyo omnisend privy active profiles suppressed contacts email marketing deliverability spam dmarc spf billed tier"),
    ("saas_price_hike_exit_ops", "saas price hike price increase per seat tier cliff renewal shock cancel subscription overcharged charged billed plan monthly"),
    ("cloud_api_bill_shock_guard", "aws vercel cloudflare supabase heroku egress bill shock quota database postgres docker"),
    ("india_b2b_lead_spam_roi", "indiamart justdial b2b supplier paid package fake leads spam calls renewal refund buyleads subscription merchant"),
    ("india_smb_gst_tally_billing", "zoho books zohobooks khatabook okcredit tally gst gstr gstin e-invoice eway tds billing ledger merchant sync"),
    ("india_d2c_cod_rto_shipping", "shiprocket razorpay bharatpe rto cod courier shipping weight discrepancy settlement hold merchant payout"),
    ("india_high_ticket_ota_dispute", "makemytrip goibibo cleartrip ixigo easemytrip flight hotel booking cancellation fee convenience fee refund airline denied"),
    ("india_upi_mandate_bank_leak", "upi autopay mandate phonepe paytm cred groww zerodha debited bank account failed transaction refund stuck blocked wallet"),
    ("india_rwa_society_treasurer_ops", "nobroker mygate society maintenance bill security deposit landlord tenant brokerage subscription flat apartment"),
    ("ai_llm_token_cost_ops", "llm openai anthropic claude token cost meter drift callback api cost prompt eval mcp server"),
    ("browser_ext_workflow_breakage", "firefox chrome extension addon ublock darkreader bitwarden autofill broken update sync"),
]


def _features(text: str) -> list[str]:
    words = [w for w in TOKEN_PAT.findall((text or "").lower()) if w not in STOPWORDS]
    bigrams = [f"{words[i]}_{words[i+1]}" for i in range(len(words) - 1)]
    compact = " ".join(words)
    c4 = [compact[i : i + 4] for i in range(max(0, len(compact) - 3)) if " " not in compact[i : i + 4]]
    return words + bigrams + c4


def build_embeddings(texts: list[str], max_dims: int = 48) -> np.ndarray:
    if not texts:
        return np.zeros((0, 1), dtype=float)
    doc_tokens = [_features(t) for t in texts]
    df: Counter[str] = Counter()
    for toks in doc_tokens:
        df.update(set(toks))
    n_docs = len(texts)
    vocab = [tok for tok, cnt in df.items() if cnt >= 2 or n_docs < 10][:1800]
    if not vocab:
        vocab = list(df.keys())[:500]
    if not vocab:
        return np.zeros((n_docs, 1), dtype=float)
    v_idx = {tok: i for i, tok in enumerate(vocab)}
    mat = np.zeros((n_docs, len(vocab)), dtype=float)
    for i, toks in enumerate(doc_tokens):
        c = Counter(toks)
        for tok, cnt in c.items():
            if tok in v_idx:
                idf = np.log((1.0 + n_docs) / (1.0 + df[tok])) + 1.0
                mat[i, v_idx[tok]] = (1.0 + np.log(cnt)) * idf
    # Project via truncated SVD when large enough
    if min(mat.shape) > 4:
        k = min(max_dims, min(mat.shape) - 1)
        u, s, _ = np.linalg.svd(mat, full_matrices=False)
        emb = u[:, :k] * s[:k]
    else:
        emb = mat
    norms = np.linalg.norm(emb, axis=1, keepdims=True)
    norms[norms == 0.0] = 1.0
    return emb / norms


def compute_novelty_against_known(cluster_text: str) -> tuple[float, str]:
    c_toks = set(TOKEN_PAT.findall((cluster_text or "").lower())) - STOPWORDS
    if not c_toks:
        return 1.0, "none"
    best_sim = 0.0
    best_slug = "none"
    for slug, proto in KNOWN_TERRITORY_PROTOS:
        p_toks = set(TOKEN_PAT.findall(proto.lower())) - STOPWORDS
        if not p_toks:
            continue
        inter = len(c_toks & p_toks)
        sim = inter / np.sqrt(len(c_toks) * len(p_toks))
        if sim > best_sim:
            best_sim = sim
            best_slug = slug
    return round(max(0.0, 1.0 - float(best_sim)), 4), best_slug


def infer_cluster_title(evs: list[dict]) -> str:
    atoms = [e.get("problem_atom", {}) for e in evs]
    roles = Counter(a.get("buyer_role", "smb_operator") for a in atoms).most_common(1)[0][0]
    objs = Counter(a.get("object_noun", "operations") for a in atoms).most_common(1)[0][0]
    tok_counts: Counter[str] = Counter()
    for e in evs:
        tok_counts.update(w for w in TOKEN_PAT.findall((e.get("quote") or "").lower()) if w not in STOPWORDS and len(w) >= 4)
    top_words = [w for w, _ in tok_counts.most_common(3)]
    role_clean = roles.replace("_", " ").title()
    obj_clean = objs.replace("_", " ").title()
    kw = ", ".join(top_words) if top_words else obj_clean
    return f"{role_clean}: {obj_clean} ({kw})"[:85]


def run_open_cluster(base: Path, run_id: str, staged_dir: Path, extra_rows: list[dict] | None = None) -> dict:
    ev_path = base / "v8" / "evidence.jsonl"
    raw_evs = extra_rows if extra_rows is not None else list(ledger.read_latest_by_id(ev_path, id_field="id").values())

    # Enrich via F3 extractor if not yet enriched, filter out M5 aggregates and non-pain off-topic (except M1/M3/M4/M8)
    eligible = []
    seen_dk_url: set[tuple[str, str]] = set()
    for e in raw_evs:
        if e.get("mode") == "M5" or e.get("record_kind") == "aggregate":
            continue
        ee = e if "workflow_key" in e and "money_weight" in e else extractor.extract_problem_atom(e)
        lbl = ee.get("relevance", {}).get("label", "off_topic")
        if lbl != "on_topic" and ee.get("mode") not in {"M1", "M3", "M4", "M8"}:
            continue
        dk_url = (ee.get("dedup_key") or ee["id"], ee.get("url") or "")
        if dk_url in seen_dk_url:
            continue
        seen_dk_url.add(dk_url)
        eligible.append(ee)

    if not eligible:
        return {"leads_created": 0, "clusters_total": 0, "unmatched_share": 1.0, "money_attached_share": 0.0, "novel_clusters": 0}

    # First pass: group by workflow_key/object_noun and clean quote SVD cosine >= 0.34 (no group_key/boilerplate isolation)
    _miner_bp = re.compile(
        r"(?:Regulatory Shift \([^)]*\):|Company \([^)]*\) hiring|Self-built (?:GitHub|npm) workaround (?:repo|script)[^:]*:|Manual engineering workaround question \([^)]*\):|Breakout viral DIY format/tool tutorial \([^)]*\):|High viewer demand for faster no-code/free generator alternative\.)",
        re.I,
    )
    texts = []
    for e in eligible:
        wf_toks = (e.get("workflow_key") or "").replace("|", " ")
        clean_q = _miner_bp.sub(" ", e.get("quote") or "")
        texts.append(f"{wf_toks} {wf_toks} {clean_q}")
    emb = build_embeddings(texts)

    clusters_idx: list[list[int]] = []
    centroids: list[np.ndarray] = []

    for i, e in enumerate(eligible):
        vec = emb[i]
        best_c = -1
        best_sim = -1.0
        wf_i = e.get("workflow_key", "")
        obj_i = (e.get("problem_atom") or {}).get("object_noun", "operations")
        for ci, c_indices in enumerate(clusters_idx):
            sim = float(np.dot(vec, centroids[ci]))
            # Boost cross-mode joins sharing exact workflow_key or specific object_noun
            c0 = eligible[c_indices[0]]
            wf_c = c0.get("workflow_key", "")
            obj_c = (c0.get("problem_atom") or {}).get("object_noun", "operations")
            eff_sim = sim + (0.14 if wf_i == wf_c else 0.0) + (0.22 if obj_i == obj_c and obj_i != "operations" else 0.0)
            if eff_sim >= 0.34 and eff_sim > best_sim:
                best_sim = eff_sim
                best_c = ci
        if best_c == -1:
            clusters_idx.append([i])
            centroids.append(vec.copy())
        else:
            clusters_idx[best_c].append(i)
            mean_v = emb[clusters_idx[best_c]].mean(axis=0)
            nrm = np.linalg.norm(mean_v)
            centroids[best_c] = mean_v / (nrm if nrm > 0 else 1.0)

    cluster_records = []
    attached_ids = set()
    novel_cnt = 0
    lead_cnt = 0
    now_iso = datetime.datetime.now(datetime.timezone.utc).isoformat()

    for ci, idxs in enumerate(clusters_idx):
        evs_c = [eligible[i] for i in idxs]
        # Per-thread dedup (use post_id/url thread key, NOT whole app listing)
        thread_counts: dict[str, int] = {}
        deduped_evs = []
        for e in evs_c:
            th = f"{e.get('source_id')}:{e.get('post_id') or e.get('url')}"
            if thread_counts.get(th, 0) >= 2:
                continue
            thread_counts[th] = thread_counts.get(th, 0) + 1
            deduped_evs.append(e)

        if len(deduped_evs) < 2:
            continue

        modes = sorted({e.get("mode", "M7") for e in deduped_evs if e.get("mode") != "M5"})
        has_non_shift = any(m in {"M2", "M3", "M4", "M7", "M8"} for m in modes)
        is_lead = (len(modes) >= 2 and has_non_shift and len(deduped_evs) >= 3)

        joined_txt = " ".join(e.get("quote", "") for e in deduped_evs[:20])
        novelty, nearest_old = compute_novelty_against_known(joined_txt)
        is_novel = novelty >= 0.78
        if is_novel:
            novel_cnt += 1
        if is_lead:
            lead_cnt += 1

        attached_ids.update(e["id"] for e in deduped_evs)
        max_mw = max(float(e.get("money_weight", 1.0)) for e in deduped_evs)
        avg_mw = round(sum(float(e.get("money_weight", 1.0)) for e in deduped_evs) / len(deduped_evs), 2)
        groups = sorted({e.get("group_key", e["id"]) for e in deduped_evs})
        sources = sorted({e.get("source_id", "unknown") for e in deduped_evs})

        cid = f"V8-CL-{run_id}-{ci+1:03d}"
        cluster_records.append({
            "cluster_id": cid,
            "rev": 1,
            "run_id": run_id,
            "title": infer_cluster_title(deduped_evs),
            "state": "LEAD" if is_lead else "WEAK_CLUSTER",
            "modes": modes,
            "n_modes": len(modes),
            "n_signals": len(deduped_evs),
            "n_groups": len(groups),
            "n_sources": len(sources),
            "evidence_ids": [e["id"] for e in deduped_evs],
            "workflow_keys": sorted({e.get("workflow_key", "") for e in deduped_evs}),
            "max_money_weight": max_mw,
            "avg_money_weight": avg_mw,
            "novelty_score": novelty,
            "nearest_known_16": nearest_old,
            "is_novel_outside_16": is_novel,
            "created_at": now_iso,
        })

    if extra_rows is None and cluster_records:
        ledger.stage_and_commit_jsonl(base / "v8" / "clusters" / "clusters.jsonl", cluster_records, staged_dir, id_field="cluster_id")

    total_comm_money = [e for e in eligible if e.get("source_id") in v8_mandate.COMMERCIAL_MONEY_SOURCES and float(e.get("money_weight", 0.0)) >= 3.0]
    attached_comm = [e for e in total_comm_money if e["id"] in attached_ids]
    unmatched_share = round(1.0 - (len(attached_ids) / max(1, len(eligible))), 4)
    money_attached_share = round(len(attached_comm) / max(1, len(total_comm_money)), 4) if total_comm_money else 0.0

    summary = {
        "run_id": run_id,
        "eligible_rows": len(eligible),
        "clusters_total": len(cluster_records),
        "leads_created": lead_cnt,
        "novel_clusters_outside_16": novel_cnt,
        "unmatched_share": unmatched_share,
        "money_attached_share": money_attached_share,
        "total_comm_money": len(total_comm_money),
        "attached_comm_money": len(attached_comm),
        "clusters": cluster_records,
    }
    if extra_rows is None:
        ledger.atomic_write_json(base / "runs" / run_id / "open_cluster_summary.json", {k: v for k, v in summary.items() if k != "clusters"})
    return summary
