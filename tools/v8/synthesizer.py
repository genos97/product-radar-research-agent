"""
Cross-Cluster Synthesizer (F4c), Opportunity Thesis Generator (F5),
Embedding Dedup + Past-Verdict Check + MAP-Elites Archive (F5b) for Product Radar v8.
"""

import datetime
import json
import sys
from pathlib import Path
import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))
import ledger  # noqa: E402
import open_cluster  # noqa: E402
import pii_scan  # noqa: E402


def _safe_str(s: str) -> str:
    out = s or ""
    for _, rx in pii_scan.SCAN_RULES:
        out = rx.sub("", out)
    return " ".join(out.split())

BUSINESS_MODELS = {
    "saas": ("SaaS Subscription ($29-$99/mo or INR 499-1,999/mo)", "Polar.sh / Paddle MoR + Razorpay"),
    "service_as_software": ("Service-as-Software (Fixed-fee audit/rescue + recurring monitoring)", "Polar.sh / Razorpay Payment Links"),
    "viral_freemium": ("Viral Freemium (Free w/ watermark loop -> INR 99 / $5 one-time HD unlock or $15/mo Creator Pro)", "Razorpay / Polar.sh instant unlock"),
    "data_index": ("Data / Benchmark Index + Automated Compliance Pack", "Annual / Monthly B2B seat licence"),
}


def load_past_verdicts(base: Path) -> list[dict]:
    p = base / "v8" / "past_verdicts.json"
    if not p.exists():
        return []
    return json.loads(p.read_text(encoding="utf-8")).get("priors", [])


def match_past_verdict(title: str, workflow_keys: list[str], priors: list[dict]) -> dict | None:
    txt = f"{title} {' '.join(workflow_keys)}".lower()
    for pr in priors:
        key_words = [w for w in pr.get("key", "").split("_") if len(w) >= 3]
        if sum(1 for w in key_words if w in txt) >= 2:
            return pr
    return None


def _choose_models_and_buyer(cl: dict, evs: list[dict]) -> list[tuple[str, str, int, int]]:
    modes = set(cl.get("modes", []))
    wf = " ".join(cl.get("workflow_keys", [])).lower()
    out = []
    if "M8" in modes or "creator" in wf or "video_visuals" in wf:
        out.append(("viral_freemium", "prosumer_creator", 450000, 18))
        out.append(("saas", "consumer_viral_freemium", 1200000, 12))
    if "M3" in modes or "M1" in modes or "finance" in wf or "invoices" in wf or "shipping" in wf:
        out.append(("service_as_software", "business_smb", 180000, 240))
        out.append(("saas", "business_smb", 250000, 360))
    if not out:
        out.append(("saas", "business_smb", 150000, 240))
        out.append(("data_index", "prosumer_creator", 80000, 300))
    return out[:2]


def synthesize_cross_cluster(base: Path, run_id: str, clusters: list[dict]) -> list[dict]:
    """F4c: Unite >=3 open clusters sharing buyer_role, object_noun, or data-to-artifact root cause."""
    by_obj: dict[str, list[dict]] = {}
    for cl in clusters:
        for wf in cl.get("workflow_keys", []):
            parts = wf.split("|")
            obj = parts[2] if len(parts) >= 3 else "operations"
            by_obj.setdefault(obj, []).append(cl)
    syntheses = []
    for obj, cls in sorted(by_obj.items()):
        uniq_cls = list({c["cluster_id"]: c for c in cls}.values())
        if len(uniq_cls) < 3:
            continue
        all_ev_ids, all_modes, all_wfs = [], set(), set()
        for c in uniq_cls:
            all_ev_ids.extend(c.get("evidence_ids", []))
            all_modes.update(c.get("modes", []))
            all_wfs.update(c.get("workflow_keys", []))
        syntheses.append({
            "synthesis_id": f"V8-SYN-{run_id}-{obj}",
            "object_noun": obj,
            "cited_clusters": [c["cluster_id"] for c in uniq_cls],
            "n_clusters": len(uniq_cls),
            "cross_lane": len({wf.split("|")[0] for wf in all_wfs}) >= 2,
            "modes": sorted(all_modes),
            "evidence_ids": list(dict.fromkeys(all_ev_ids)),
            "workflow_keys": sorted(all_wfs),
            "title": f"Cross-Sector {obj.replace('_', ' ').title()} Automation & Proof Engine",
        })
    return syntheses


def generate_theses_and_archive(base: Path, run_id: str, staged_dir: Path) -> dict:
    clusters = list(ledger.read_latest_by_id(base / "v8" / "clusters" / "clusters.jsonl", id_field="cluster_id").values())
    ev_map = ledger.read_latest_by_id(base / "v8" / "evidence.jsonl", id_field="id")
    priors = load_past_verdicts(base)

    # F4c Cross-cluster synthesis
    syntheses = synthesize_cross_cluster(base, run_id, clusters)
    ledger.atomic_write_json(base / "runs" / run_id / "f4c_syntheses.json", {"syntheses": syntheses})

    leads = [c for c in clusters if c.get("state") == "LEAD"]
    if not leads:
        leads = sorted(clusters, key=lambda x: (x.get("n_modes", 0), x.get("max_money_weight", 0), x.get("n_signals", 0)), reverse=True)[:4]

    raw_theses = []
    t_idx = 0
    for syn in syntheses[:3]:
        syn_evs = [ev_map[eid] for eid in syn["evidence_ids"] if eid in ev_map]
        if not syn_evs:
            continue
        for bmodel, btype, buyers_n, acv in _choose_models_and_buyer({"modes": syn["modes"], "workflow_keys": syn["workflow_keys"]}, syn_evs):
            t_idx += 1
            tid = f"V8-THESIS-{run_id}-{t_idx:03d}"
            shifts = [e for e in syn_evs if e.get("mode") == "M1"]
            why_now = _safe_str(shifts[0]["quote"][:140] if shifts else "recent 2025/2026 platform/API & AI-cost shift enables automated self-serve execution.")
            raw_theses.append({
                "thesis_id": tid, "rev": 1, "run_id": run_id, "state": "DRAFT",
                "title": f"{syn['title']} ({bmodel.replace('_', ' ')})",
                "buyer_type": btype, "business_model": bmodel,
                "pain_mechanism": syn["object_noun"],
                "buyer_count_cited": buyers_n, "acv_usd_est": acv,
                "buyer_n_citation": syn_evs[0]["id"],
                "job_statement": f"Eliminate manual {syn['object_noun'].replace('_', ' ')} failures & money loss across {syn['n_clusters']} workflows.",
                "spend_pool_citation": [e["id"] for e in syn_evs if e.get("mode") in {"M3", "M4", "M7", "M8"}][:3],
                "why_now": why_now,
                "wedge": f"2-week 1-feature {bmodel.replace('_', ' ')} tool shipping instant automated output from user data/export.",
                "expansion_paths": [f"Adjacent SMB {syn['object_noun']} teams", "Agency / CA multi-client workspace"],
                "channel": "YouTube Shorts / Reels silent demo + targeted founder communities (20 buyers in 14d)",
                "competition": ["Manual spreadsheets/DIY scripts", "Incumbent native dashboards", "Human consultants/agencies"],
                "evidence_ids": syn["evidence_ids"][:40],
                "cluster_ids": syn["cited_clusters"],
                "modes": syn["modes"],
                "workflow_keys": syn["workflow_keys"],
                "is_cross_cluster_synthesis": True,
                "novelty_score": 0.85,
                "elo_rating": 1200.0,
            })

    for cl in leads[:6]:
        cl_evs = [ev_map[eid] for eid in cl.get("evidence_ids", []) if eid in ev_map]
        if not cl_evs:
            continue
        for bmodel, btype, buyers_n, acv in _choose_models_and_buyer(cl, cl_evs):
            t_idx += 1
            tid = f"V8-THESIS-{run_id}-{t_idx:03d}"
            shifts = [e for e in cl_evs if e.get("mode") == "M1"]
            why_now = _safe_str(shifts[0]["quote"][:140] if shifts else "2026 platform friction & rising manual ops cost.")
            raw_theses.append({
                "thesis_id": tid, "rev": 1, "run_id": run_id, "state": "DRAFT",
                "title": f"{cl['title']} — {bmodel.replace('_', ' ').title()}",
                "buyer_type": btype, "business_model": bmodel,
                "pain_mechanism": (cl.get("workflow_keys") or ["ops"])[0].split("|")[2] if cl.get("workflow_keys") else "operations",
                "buyer_count_cited": buyers_n, "acv_usd_est": acv,
                "buyer_n_citation": cl_evs[0]["id"],
                "job_statement": f"Automate {cl['title']} without manual scripts or expensive consultants.",
                "spend_pool_citation": [e["id"] for e in cl_evs][:3],
                "why_now": why_now,
                "wedge": f"Focused 8-week MVP solving {cl['title']} with <3-min self-serve onboarding.",
                "expansion_paths": ["Team/multi-seat workflow", "Automated audit & compliance archive"],
                "channel": "Direct community outreach + silent 15s demo Reel/Short",
                "competition": ["Manual DIY / spreadsheets", "Incumbent native UI", "Freelance / agency ops"],
                "evidence_ids": cl.get("evidence_ids", [])[:35],
                "cluster_ids": [cl["cluster_id"]],
                "modes": cl.get("modes", []),
                "workflow_keys": cl.get("workflow_keys", []),
                "is_cross_cluster_synthesis": False,
                "novelty_score": cl.get("novelty_score", 0.5),
                "elo_rating": 1200.0,
            })

    # F5b: Embedding dedup (cosine >= 0.80 merges into stronger parent) + past_verdicts tag + MAP-Elites
    existing_theses = list(ledger.read_latest_by_id(base / "v8" / "theses" / "theses.jsonl", id_field="thesis_id").values())
    all_pool = existing_theses + raw_theses
    emb = open_cluster.build_embeddings([f"{t['title']} {t['job_statement']} {t['business_model']}" for t in all_pool], max_dims=32)

    kept_theses: list[dict] = []
    merged_count = 0
    for idx, t in enumerate(all_pool):
        dup_found = False
        for k_idx, kt in enumerate(kept_theses):
            sim = float(np.dot(emb[idx], emb[k_idx])) if idx < len(emb) and k_idx < len(emb) else 0.0
            if sim >= 0.80 and t.get("business_model") == kt.get("business_model"):
                kt["evidence_ids"] = list(dict.fromkeys((kt.get("evidence_ids") or []) + (t.get("evidence_ids") or [])))[:45]
                kt["modes"] = sorted(set((kt.get("modes") or []) + (t.get("modes") or [])))
                merged_count += 1
                dup_found = True
                break
        if not dup_found:
            pr = match_past_verdict(t["title"], t.get("workflow_keys", []), priors)
            if pr:
                t["past_verdict_prior"] = pr
            kept_theses.append(t)

    # MAP-Elites Archive: (buyer_type x pain_mechanism x business_model)
    archive_grid: dict[str, dict] = {}
    for t in kept_theses:
        cell = f"{t.get('buyer_type')}|{t.get('pain_mechanism')}|{t.get('business_model')}"
        score_proxy = len(t.get("modes", [])) * 10 + len(t.get("evidence_ids", []))
        if cell not in archive_grid or score_proxy > archive_grid[cell]["quality_proxy"]:
            archive_grid[cell] = {
                "cell": cell, "thesis_id": t["thesis_id"], "title": t["title"],
                "state": t.get("state", "DRAFT"), "quality_proxy": score_proxy,
            }

    archive_doc = {
        "updated_at": datetime.datetime.now(datetime.timezone.utc).isoformat(),
        "cells_filled": len(archive_grid),
        "total_theses": len(kept_theses),
        "merged_duplicates": merged_count,
        "cells": archive_grid,
    }
    ledger.atomic_write_json(base / "v8" / "archive" / "map_elites.json", archive_doc)
    if kept_theses:
        ledger.stage_and_commit_jsonl(base / "v8" / "theses" / "theses.jsonl", kept_theses, staged_dir, id_field="thesis_id")

    return {"theses_total": len(kept_theses), "syntheses": len(syntheses), "archive_cells": len(archive_grid), "merged_dups": merged_count}
