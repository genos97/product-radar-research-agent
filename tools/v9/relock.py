"""SHA-256 Lock Manager for Product Radar v9 (config/v9_locks.json)."""

import argparse
import datetime
import hashlib
import json
import sys
from pathlib import Path

LOCKED_V9_PATHS = [
    "config/v9_settings.yaml",
    "tools/v9/fetch.py",
    "tools/v9/orchestrator.py",
    "tools/v9/pii_scan.py",
    "tools/v9/relock.py",
    "tools/v9/scrubber.py",
    "tools/v9/validate.py",
]


def sha256_file(path: Path) -> str:
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(65536), b""):
            h.update(chunk)
    return h.hexdigest()


def verify_locks(base: Path) -> tuple[bool, list[str]]:
    lock_path = base / "config" / "v9_locks.json"
    if not lock_path.exists():
        return False, ["missing config/v9_locks.json"]
    data = json.loads(lock_path.read_text(encoding="utf-8"))
    errs = []
    for rel, expected in data.get("files", {}).items():
        fp = base / rel
        if not fp.exists():
            errs.append(f"MISSING:{rel}")
            continue
        actual = sha256_file(fp)
        if actual != expected:
            errs.append(f"HASH_MISMATCH:{rel}")
    return len(errs) == 0, errs


def init_locks(base: Path) -> dict:
    files = {}
    for rel in LOCKED_V9_PATHS:
        fp = base / rel
        if not fp.exists():
            raise FileNotFoundError(f"Cannot lock missing file: {fp}")
        files[rel] = sha256_file(fp)
    payload = {
        "schema_version": "1.0",
        "updated_at": datetime.datetime.now(datetime.timezone.utc).isoformat(),
        "files": files,
    }
    out = base / "config" / "v9_locks.json"
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(json.dumps(payload, indent=2) + "\n", encoding="utf-8")
    return payload


def main() -> int:
    ap = argparse.ArgumentParser(description="V9 Lock Verifier")
    ap.add_argument("--base", type=Path, default=Path("."))
    ap.add_argument("--verify", action="store_true")
    ap.add_argument("--init", action="store_true")
    args = ap.parse_args()

    if args.init:
        init_locks(args.base)
        print("V9_LOCKS_INITIALIZED")
        return 0
    ok, errs = verify_locks(args.base)
    if ok:
        print("LOCKS_OK")
        return 0
    for e in errs:
        print("LOCK_ERROR:", e)
    return 1


if __name__ == "__main__":
    sys.exit(main())
