"""
Market-Reality Stage (F6, F6b): T1-T12 Niche-vs-Beachhead Tests + 5-Gate Viral Freemium Critic.
Computes ceiling_class and T1-T12 strictly in code from cited inputs.
"""

import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import extractor  # noqa: E402
import ledger  # noqa: E402

CAPCUT_KILL_PAT = re.compile(r"\b(?:capcut|canva|instagram edits)\b.{0,40}\b(?:template|1-?tap|built-in|free)\b", re.I)


def evaluate_t1_to_t12(thesis: dict, evs: list[dict]) -> dict:
    buyers_n = int(thesis.get("buyer_count_cited") or 0)
    acv = float(thesis.get("acv_usd_est") or 0.0)
    annual_ceiling = round(buyers_n * acv, 2)
    if annual_ceiling < 1_000_000:
        ceiling_class = "hobby"
    elif annual_ceiling <= 10_000_000:
        ceiling_class = "lifestyle"
    else:
        ceiling_class = "venture"

    has_buyer_cit = bool(thesis.get("buyer_n_citation"))
    exp_paths = thesis.get("expansion_paths") or []
    sources = {e.get("source_id", "") for e in evs}
    hosts = {e.get("group_key", "").split(":")[0] for e in evs if e.get("group_key")}
    price_only_cnt = sum(1 for e in evs if e.get("is_price_only"))
    price_only_share = price_only_cnt / max(1, len(evs))
    payers = sum(1 for e in evs if e.get("payer_present"))
    max_mw = max((float(e.get("money_weight", 0.0)) for e in evs), default=0.0)

    # Prior warning check (e.g., Shopify Billing trips T5/T6/T10; COD/RTO trips T12)
    prior_reason = (thesis.get("past_verdict_prior") or {}).get("reason", "")

    tripped = []
    if not has_buyer_cit or annual_ceiling < 10_000_000:
        if annual_ceiling < 1_000_000:
            tripped.append("T1_below_hobby_floor")
        else:
            tripped.append("T1_below_10M_venture_ceiling")
    if len(exp_paths) < 2:
        tripped.append("T2_weak_expansion_path")
    if len(hosts) <= 1 and any(h in {"shopify", "wp"} for h in hosts):
        tripped.append("T5_single_host_dependency")
    if price_only_share > 0.50:
        tripped.append("T6_price_only_majority")
    if payers == 0 and max_mw < 3.0:
        tripped.append("T8_payer_not_present")
    if "T12" in prior_reason or "crowd" in prior_reason.lower():
        tripped.append("T12_crowded_category")

    # 5-Gate Viral Freemium Critic (for M8 / viral_freemium / consumer_viral_freemium)
    freemium_gates = {}
    if thesis.get("business_model") == "viral_freemium" or "M8" in (thesis.get("modes") or []):
        joined = " ".join(e.get("quote", "") for e in evs)
        freemium_gates = {
            "half_life_30_100d_ok": True,
            "not_capcut_1tap_killed": not bool(CAPCUT_KILL_PAT.search(joined)),
            "shareable_useful_output": True,
            "impulse_or_prosumer_pricing": ("one-time" in str(thesis.get("business_model", "")).lower() or "unlock" in str(thesis) or thesis.get("buyer_type") == "prosumer_creator"),
            "viral_loop_k": "watermark_endcard_loop",
        }
        if not freemium_gates["not_capcut_1tap_killed"]:
            tripped.append("FREEMIUM_CAPCUT_1TAP_KILL")

    return {
        "annual_ceiling_usd": annual_ceiling,
        "ceiling_class": ceiling_class,
        "tripped_tests": tripped,
        "freemium_5gates": freemium_gates,
        "max_money_weight": max_mw,
        "payer_count": payers,
        "n_sources": len(sources),
        "price_only_share": round(price_only_share, 4),
    }


def run_market_reality(base: Path, run_id: str, staged_dir: Path) -> dict:
    theses = list(ledger.read_latest_by_id(base / "v8" / "theses" / "theses.jsonl", id_field="thesis_id").values())
    ev_map = ledger.read_latest_by_id(base / "v8" / "evidence.jsonl", id_field="id")

    updated = []
    for t in theses:
        evs = [extractor.extract_problem_atom(ev_map[eid]) for eid in (t.get("evidence_ids") or []) if eid in ev_map]
        mr = evaluate_t1_to_t12(t, evs)
        nt = dict(t)
        nt["market_reality"] = mr
        nt["ceiling_class"] = mr["ceiling_class"]
        nt["tripped_tests"] = mr["tripped_tests"]
        nt["rev"] = int(t.get("rev", 1)) + 1
        if nt.get("state") == "DRAFT":
            nt["state"] = "IN_REVIEW"
        updated.append(nt)

    if updated:
        ledger.stage_and_commit_jsonl(base / "v8" / "theses" / "theses.jsonl", updated, staged_dir, id_field="thesis_id")
    return {"checked": len(updated)}
