"""Crash-safe JSONL/JSON atomic ledger helpers for Product Radar v9."""

import datetime
import json
import os
from pathlib import Path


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
    ledger_path.parent.mkdir(parents=True, exist_ok=True)
    staged_dir.mkdir(parents=True, exist_ok=True)
    existing = read_jsonl(ledger_path)
    seen = {(r.get(id_field), int(r.get("rev", 1))) for r in existing}
    to_add = [r for r in new_records if (r.get(id_field), int(r.get("rev", 1))) not in seen]
    if not to_add:
        return 0
    staged_file = staged_dir / f"{ledger_path.name}.tmp"
    with open(staged_file, "w", encoding="utf-8") as f:
        for r in existing + to_add:
            f.write(json.dumps(r, ensure_ascii=False) + "\n")
    os.replace(staged_file, ledger_path)
    return len(to_add)
