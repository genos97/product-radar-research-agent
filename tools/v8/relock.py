"""
Hash-lock verification and relocking tool for Product Radar v4.
Checks SHA-256 hashes of locked files in config/locks.json against disk.
Requires an entry in human/approvals.yaml (type: lock_change) to relock a modified file.
"""

import argparse
import datetime
import hashlib
import json
import os
import sys
from pathlib import Path
import yaml

DEFAULT_BASE = Path(r"c:\Users\vk7mm\Grind\startup-research")


def sha256_file(path: Path) -> str:
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(65536), b""):
            h.update(chunk)
    return h.hexdigest()


def atomic_write_json(path: Path, data: dict) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    tmp = path.with_suffix(path.suffix + ".tmp")
    with open(tmp, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=2, ensure_ascii=False)
        f.write("\n")
    os.replace(tmp, path)


def load_locks(base: Path) -> dict:
    locks_path = base / "config" / "v8_locks.json"
    if not locks_path.exists():
        return {"schema_version": "1.0", "updated_at": None, "files": {}}
    with open(locks_path, "r", encoding="utf-8") as f:
        return json.load(f)


def load_approvals(base: Path) -> list:
    app_path = base / "human" / "approvals.yaml"
    if not app_path.exists():
        return []
    with open(app_path, "r", encoding="utf-8") as f:
        data = yaml.safe_load(f) or {}
    return data.get("approvals") or []


def normalize_rel(rel: str) -> str:
    return rel.replace("\\", "/").lstrip("./")


def verify_locks(base: Path) -> tuple[bool, list[dict]]:
    locks = load_locks(base)
    mismatches = []
    for rel, expected_hash in locks.get("files", {}).items():
        norm = normalize_rel(rel)
        target = base / norm
        if not target.exists():
            mismatches.append({"file": norm, "reason": "missing", "expected": expected_hash, "actual": None})
            continue
        actual_hash = sha256_file(target)
        if actual_hash != expected_hash:
            mismatches.append({"file": norm, "reason": "hash_mismatch", "expected": expected_hash, "actual": actual_hash})
    return len(mismatches) == 0, mismatches


def has_lock_approval(approvals: list, rel_path: str) -> bool:
    norm = normalize_rel(rel_path)
    for item in approvals:
        if not isinstance(item, dict):
            continue
        if item.get("type") == "lock_change" and normalize_rel(str(item.get("target", ""))) == norm:
            return True
    return False


def relock_files(base: Path, add_paths: list[str] | None = None, force_init: bool = False) -> tuple[bool, str]:
    locks = load_locks(base)
    files = locks.get("files", {})
    approvals = load_approvals(base)

    # Check existing locked files for unapproved modifications
    for rel, old_hash in list(files.items()):
        norm = normalize_rel(rel)
        target = base / norm
        if not target.exists():
            return False, f"Locked file missing: {norm}"
        new_hash = sha256_file(target)
        if new_hash != old_hash:
            if not force_init and not has_lock_approval(approvals, norm):
                return False, f"Unapproved modification to locked file: {norm}. Add lock_change approval in human/approvals.yaml."
            files[norm] = new_hash

    # Add new paths if requested
    if add_paths:
        for raw_p in add_paths:
            norm = normalize_rel(raw_p)
            target = base / norm
            if not target.exists():
                return False, f"Cannot lock missing file: {norm}"
            files[norm] = sha256_file(target)

    locks["files"] = dict(sorted(files.items()))
    locks["updated_at"] = datetime.datetime.now(datetime.timezone.utc).isoformat()
    atomic_write_json(base / "config" / "v8_locks.json", locks)
    return True, f"Locked {len(files)} file(s) successfully."


def main() -> int:
    parser = argparse.ArgumentParser(description="Product Radar v4 Hash-Lock Tool")
    parser.add_argument("--base", type=Path, default=DEFAULT_BASE, help="Base startup-research directory")
    parser.add_argument("--verify", action="store_true", help="Verify all locked files")
    parser.add_argument("--relock", action="store_true", help="Update hashes for approved modified locked files")
    parser.add_argument("--add", nargs="*", default=[], help="New relative file paths to add to locks.json")
    parser.add_argument("--init", action="store_true", help="Initialize empty locks.json if missing")
    args = parser.parse_args()

    if args.init:
        locks_path = args.base / "config" / "v8_locks.json"
        if not locks_path.exists():
            atomic_write_json(locks_path, {
                "schema_version": "1.0",
                "updated_at": datetime.datetime.now(datetime.timezone.utc).isoformat(),
                "files": {}
            })
        ok, msg = relock_files(args.base, add_paths=args.add, force_init=True)
        print(msg)
        return 0 if ok else 1

    if args.verify:
        ok, mismatches = verify_locks(args.base)
        if ok:
            print("LOCKS_OK")
            return 0
        print("LOCKS_FAILED:", json.dumps(mismatches, indent=2))
        return 2

    if args.relock or args.add:
        ok, msg = relock_files(args.base, add_paths=args.add)
        print(msg)
        return 0 if ok else 1

    parser.print_help()
    return 1


if __name__ == "__main__":
    sys.exit(main())
