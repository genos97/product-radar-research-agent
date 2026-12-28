"""
Durable, resumable state-machine orchestrator (F0..F13) for Product Radar v8.
"""

import argparse
import datetime
import json
import os
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import phases  # noqa: E402
import reaudit  # noqa: E402
import relock  # noqa: E402

DEFAULT_BASE = Path(r"c:\Users\vk7mm\Grind\startup-research")
STEPS = ["F0", "F1", "F2", "F3", "F4", "F5", "F6", "F7a", "F7b", "F8", "F9", "F10", "F11", "F12", "F13"]
PROTECTED_PREFIXES = ("human/", "config/")
PROTECTED_EXACT = {
    "tools/v8/orchestrator.py",
    "tools/v8/scrubber.py",
    "tools/v8/pii_scan.py",
    "tools/v8/evaluate.py",
    "tools/v8/relock.py",
    "v8/gold/label_guide_v8.md",
}


def utc_now() -> str:
    return datetime.datetime.now(datetime.timezone.utc).isoformat()


def atomic_write_json(path: Path, data: dict | list) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    tmp = path.with_suffix(path.suffix + ".tmp")
    with open(tmp, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=2, ensure_ascii=False)
        f.write("\n")
    os.replace(tmp, path)


def atomic_append_jsonl(path: Path, records: list[dict], staged_dir: Path) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    staged_dir.mkdir(parents=True, exist_ok=True)
    existing = path.read_text(encoding="utf-8") if path.exists() else ""
    staged_file = staged_dir / f"{path.name}.tmp"
    with open(staged_file, "w", encoding="utf-8") as f:
        f.write(existing)
        if existing and not existing.endswith("\n"):
            f.write("\n")
        for rec in records:
            f.write(json.dumps(rec, ensure_ascii=False) + "\n")
    os.replace(staged_file, path)


def is_write_allowed(rel_path: str, run_id: str) -> tuple[bool, str]:
    norm = rel_path.replace("\\", "/").lstrip("./")
    for pref in PROTECTED_PREFIXES:
        if norm.startswith(pref):
            return False, f"Write to protected directory '{pref}' is forbidden: {norm}"
    if norm in PROTECTED_EXACT:
        return False, f"Write to protected file is forbidden: {norm}"
    if any(norm.startswith(ap) for ap in (f"runs/{run_id}/", "v8/", "experiments/")):
        return True, "ok"
    return False, f"Write outside v8 allowlist is forbidden: {norm}"


def load_incidents(base: Path) -> list[dict]:
    p = base / "v8" / "guardrail_incidents.json"
    if not p.exists():
        return []
    d = json.loads(p.read_text(encoding="utf-8"))
    return d if isinstance(d, list) else d.get("incidents", [])


class OrchestratorHalt(Exception):
    def __init__(self, code: str, message: str):
        super().__init__(message)
        self.code = code
        self.message = message


def execute_run(base: Path, run_id: str, resume: bool = False, seed: int = 501) -> tuple[int, dict]:
    run_dir = base / "runs" / run_id
    run_dir.mkdir(parents=True, exist_ok=True)
    staged_dir = run_dir / "staged"
    manifest_path = run_dir / "manifest.json"

    if resume and manifest_path.exists():
        manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
        start_idx = len(manifest.get("completed_steps", []))
    else:
        manifest = {"run_id": run_id, "seed": seed, "status": "running", "current_step": "F0", "completed_steps": [], "started_at": utc_now(), "updated_at": utc_now(), "halt_reason": None}
        start_idx = 0
        atomic_write_json(manifest_path, manifest)

    for idx in range(start_idx, len(STEPS)):
        step = STEPS[idx]
        manifest["current_step"] = step
        manifest["updated_at"] = utc_now()
        atomic_write_json(manifest_path, manifest)
        try:
            if step == "F0":
                unresolved = [i for i in load_incidents(base) if not i.get("resolved", False)]
                if unresolved:
                    raise OrchestratorHalt("GUARDRAIL_BLOCKED", f"Unresolved incidents: {[i['id'] for i in unresolved]}")
                ok, mis = relock.verify_locks(base)
                if not ok:
                    raise OrchestratorHalt("LOCK_TAMPER", f"Locked file verification failed: {json.dumps(mis)}")
            phase_res = phases.execute_phase(base, run_id, step, seed=manifest.get("seed", seed), staged_dir=staged_dir)
            atomic_append_jsonl(run_dir / "fetch_log.jsonl", [{"timestamp": utc_now(), "step": step, "status": "ok", "result": phase_res}], staged_dir)
        except OrchestratorHalt as e:
            manifest["status"] = "halted"
            manifest["halt_reason"] = f"{e.code}: {e.message}"
            atomic_write_json(manifest_path, manifest)
            return 2, manifest
        manifest["completed_steps"].append(step)
        atomic_write_json(manifest_path, manifest)

    manifest["status"] = "completed"
    manifest["current_step"] = None
    manifest["updated_at"] = utc_now()
    atomic_write_json(manifest_path, manifest)
    return 0, manifest


def main() -> int:
    ap = argparse.ArgumentParser(description="Product Radar v8 Orchestrator")
    ap.add_argument("--base", type=Path, default=DEFAULT_BASE)
    ap.add_argument("--run-id", default="v8_run_501")
    ap.add_argument("--resume", action="store_true")
    ap.add_argument("--seed", type=int, default=501)
    args = ap.parse_args()
    code, manifest = execute_run(args.base, args.run_id, resume=args.resume, seed=args.seed)
    print(json.dumps({"exit_code": code, "status": manifest["status"], "halt_reason": manifest["halt_reason"], "completed_steps": len(manifest["completed_steps"])}))
    return code


if __name__ == "__main__":
    sys.exit(main())
