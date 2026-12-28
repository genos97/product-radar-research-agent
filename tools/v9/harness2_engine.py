"""
Weekly Harness2 Engine (ANSWER_FREE_SELECT) for Product Radar v9.
- Uses owner taste ratings from human/taste/*.yaml (EXCLUDING seen_claude_verdict: true).
- Requires explicit owner approval in human/approvals.yaml before changing weights or gates.
- All network calls route through fetch.py only.
"""

import json
import sys
from pathlib import Path
import yaml

sys.path.insert(0, str(Path(__file__).resolve().parent))
import ledger  # noqa: E402


def load_unseen_taste_ratings(base: Path) -> list[dict]:
    tdir = base / "human" / "taste"
    ratings = []
    if not tdir.exists():
        return ratings
    for p in sorted(tdir.glob("*.yaml")):
        data = yaml.safe_load(p.read_text(encoding="utf-8")) or {}
        for item in data.get("ratings", []):
            if item.get("seen_claude_verdict") is True:
                continue
            if item.get("item_id") and isinstance(item.get("rating"), (int, float)):
                ratings.append(item)
    return ratings


def has_owner_weight_approval(base: Path, target_id: str) -> bool:
    ap = base / "human" / "approvals.yaml"
    if not ap.exists():
        return False
    data = yaml.safe_load(ap.read_text(encoding="utf-8")) or {}
    for row in data.get("approvals", []):
        if row.get("type") == "v9_weight_change" and row.get("target") == target_id and row.get("approved") is True:
            return True
    return False


def run_weekly_harness2(base: Path, run_id: str, agent_ranked_ids: list[str]) -> dict:
    ratings = load_unseen_taste_ratings(base)
    if not ratings or not agent_ranked_ids:
        rep = {"run_id": run_id, "selection_mode": "answer_free", "adopted": False, "owner_agreement": None, "unseen_ratings": len(ratings)}
        ledger.atomic_write_json(base / "runs" / run_id / "h2_report.json", rep)
        return rep

    rating_map = {r["item_id"]: float(r["rating"]) for r in ratings}
    scored = [(rating_map[i], i) for i in agent_ranked_ids if i in rating_map]
    top_hits = sum(1 for r, _ in scored[:3] if r >= 4.0)
    agr = round(top_hits / max(1, min(3, len(scored))), 4) if scored else None
    rep = {
        "run_id": run_id,
        "selection_mode": "answer_free",
        "owner_agreement": agr,
        "unseen_ratings": len(ratings),
        "adopted": False,
        "note": "Owner approval required in human/approvals.yaml before applying any weight/gate edits.",
    }
    ledger.atomic_write_json(base / "runs" / run_id / "h2_report.json", rep)
    return rep
