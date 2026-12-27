"""
Shared crash-safe JSONL/JSON ledger helpers & candidate state-machine (§3.3) for Product Radar v4.
"""

import datetime
import json
import os
from pathlib import Path

ALLOWED_TRANSITIONS = {
    (None, "LEAD"),
    (None, "IN_REVIEW"),  # Step 7 v3 import
    ("LEAD", "TRIAGED"),
    ("LEAD", "PARKED"),
    ("LEAD", "KILLED"),
    ("TRIAGED", "INVESTIGATING"),
    ("TRIAGED", "PARKED"),
    ("INVESTIGATING", "IN_REVIEW"),
    ("INVESTIGATING", "PARKED"),
    ("IN_REVIEW", "INVESTIGATING"),
    ("IN_REVIEW", "RANKED"),
    ("IN_REVIEW", "PARKED"),
    ("IN_REVIEW", "KILLED"),
    ("RANKED", "RANKED"),
    ("RANKED", "PARKED"),
    ("RANKED", "KILLED"),
    ("RANKED", "VALIDATION_QUEUED"),
    ("RANKED", "INVESTIGATING"),
    ("PARKED", "INVESTIGATING"),
    ("VALIDATION_QUEUED", "VALIDATED"),
    ("VALIDATION_QUEUED", "RANKED"),
    ("VALIDATION_QUEUED", "KILLED"),
    ("VALIDATION_QUEUED", "PARKED"),
    ("KILLED", "TRIAGED"),
    ("KILLED", "INVESTIGATING"),
}


def utc_now() -> str:
    return datetime.datetime.now(datetime.timezone.utc).isoformat()


def atomic_write_json(path: Path, data) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    tmp = path.with_suffix(path.suffix + ".tmp")
    with open(tmp, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=2, ensure_ascii=False)
        f.write("\n")
    os.replace(tmp, path)


def read_jsonl(path: Path) -> list[dict]:
    if not path.exists():
        return []
    out = []
    with open(path, "r", encoding="utf-8") as f:
        for line in f:
            s = line.strip()
            if s:
                out.append(json.loads(s))
    return out


def read_latest_by_id(path: Path, id_field: str = "id") -> dict[str, dict]:
    """Returns latest revision per id."""
    latest: dict[str, dict] = {}
    for rec in read_jsonl(path):
        rid = rec.get(id_field)
        if not rid:
            continue
        prev = latest.get(rid)
        if prev is None or int(rec.get("rev", 1)) >= int(prev.get("rev", 1)):
            latest[rid] = rec
    return latest


def stage_and_commit_jsonl(ledger_path: Path, new_records: list[dict], staged_dir: Path, id_field: str = "id") -> int:
    """
    Crash-safe append with (id, rev) deduplication and atomic os.replace() swap (§3.0).
    Returns number of new records committed.
    """
    ledger_path.parent.mkdir(parents=True, exist_ok=True)
    staged_dir.mkdir(parents=True, exist_ok=True)
    existing = read_jsonl(ledger_path)
    seen_keys = {(r.get(id_field), int(r.get("rev", 1))) for r in existing}
    to_add = []
    for r in new_records:
        key = (r.get(id_field), int(r.get("rev", 1)))
        if key not in seen_keys:
            seen_keys.add(key)
            to_add.append(r)

    if not to_add and ledger_path.exists():
        return 0

    staged_file = staged_dir / f"{ledger_path.name}.staged.tmp"
    with open(staged_file, "w", encoding="utf-8") as f:
        for r in existing + to_add:
            f.write(json.dumps(r, ensure_ascii=False) + "\n")
    os.replace(staged_file, ledger_path)
    return len(to_add)


def validate_transition(from_state: str | None, to_state: str) -> None:
    if to_state == "KILLED":
        return  # any -> KILLED allowed on hard-limit violation (§3.3)
    if (from_state, to_state) not in ALLOWED_TRANSITIONS:
        raise ValueError(f"Illegal candidate state transition: {from_state} -> {to_state}")


def transition_candidate(
    base: Path,
    cand_id: str,
    to_state: str,
    reason: str,
    actor: str,
    staged_dir: Path,
    updates: dict | None = None,
) -> dict:
    cand_path = base / "v7" / "candidates.jsonl"
    latest = read_latest_by_id(cand_path, id_field="cand_id")
    prev = latest.get(cand_id)
    from_state = prev["state"] if prev else None
    validate_transition(from_state, to_state)

    rec = dict(prev) if prev else {"cand_id": cand_id, "history": []}
    rec["rev"] = (int(prev.get("rev", 0)) + 1) if prev else 1
    rec["state"] = to_state
    rec["state_reason"] = reason
    if updates:
        rec.update(updates)
    hist = list(rec.get("history") or [])
    hist.append({"from": from_state, "to": to_state, "at": utc_now(), "by": actor, "reason": reason})
    rec["history"] = hist
    stage_and_commit_jsonl(cand_path, [rec], staged_dir, id_field="cand_id")
    return rec


def load_beliefs(base: Path) -> dict:
    p = base / "v7" / "beliefs.json"
    if not p.exists():
        return {"schema_version": "1.0", "beliefs": {}}
    return json.loads(p.read_text(encoding="utf-8"))


def save_beliefs(base: Path, data: dict) -> None:
    atomic_write_json(base / "v7" / "beliefs.json", data)
