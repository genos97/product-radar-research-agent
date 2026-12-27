"""
Durable, resumable state-machine orchestrator (F0..F13) for Product Radar v4.
- Rebuilds context.json from disk at F0.
- Verifies config/locks.json hashes and unresolved v4/guardrail_incidents.json at F0.
- Enforces write allowlist and logs writes to runs/run_NNN/write_log.jsonl.
- Uses atomic staged commits via os.replace().
"""

import argparse
import datetime
import json
import os
import sys
from pathlib import Path

# Ensure sibling import works regardless of cwd
sys.path.insert(0, str(Path(__file__).resolve().parent))
import relock  # noqa: E402
import phases  # noqa: E402

DEFAULT_BASE = Path(r"c:\Users\vk7mm\Grind\startup-research")

STEPS = ["F0", "F1", "F2", "F3", "F4", "F5", "F6", "F7a", "F7b", "F8", "F9", "F10", "F11", "F12", "F13"]

PROTECTED_PREFIXES = (
    "human/",
    "config/",
)
PROTECTED_EXACT = {
    "tools/v4/evaluate.py",
    "tools/v4/orchestrator.py",
    "tools/v4/relock.py",
    "v4/gold/label_guide.md",
}


def utc_now() -> str:
    return datetime.datetime.now(datetime.timezone.utc).isoformat()


def atomic_write_json(path: Path, data: dict) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    tmp = path.with_suffix(path.suffix + ".tmp")
    with open(tmp, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=2, ensure_ascii=False)
        f.write("\n")
    os.replace(tmp, path)


def atomic_append_jsonl(path: Path, records: list[dict], staged_dir: Path) -> None:
    """Crash-safe staged JSONL append using os.replace()."""
    path.parent.mkdir(parents=True, exist_ok=True)
    staged_dir.mkdir(parents=True, exist_ok=True)
    existing = ""
    if path.exists():
        with open(path, "r", encoding="utf-8") as f:
            existing = f.read()
    staged_file = staged_dir / f"{path.name}.tmp"
    with open(staged_file, "w", encoding="utf-8") as f:
        f.write(existing)
        if existing and not existing.endswith("\n"):
            f.write("\n")
        for rec in records:
            f.write(json.dumps(rec, ensure_ascii=False) + "\n")
    os.replace(staged_file, path)


def normalize_rel(base: Path, target_path: str) -> str:
    p = Path(target_path)
    if p.is_absolute():
        try:
            rel = str(p.resolve().relative_to(base.resolve()))
        except ValueError:
            rel = str(p)
    else:
        rel = str(p)
    return rel.replace("\\", "/").lstrip("./")


def is_write_allowed(rel_path: str, run_id: str) -> tuple[bool, str]:
    norm = rel_path.replace("\\", "/").lstrip("./")
    for pref in PROTECTED_PREFIXES:
        if norm.startswith(pref):
            return False, f"Write to protected directory '{pref}' is forbidden: {norm}"
    if norm in PROTECTED_EXACT:
        return False, f"Write to protected file is forbidden: {norm}"
    # Allowed prefixes during a run
    allowed_prefixes = (
        f"runs/{run_id}/",
        "v4/",
        "experiments/",
    )
    if any(norm.startswith(ap) for ap in allowed_prefixes):
        if norm.startswith("v4/gold/") and norm == "v4/gold/label_guide.md":
            return False, f"Write to locked gold guide is forbidden: {norm}"
        return True, "ok"
    return False, f"Write outside run/v4/experiments allowlist is forbidden: {norm}"


def load_incidents(base: Path) -> list[dict]:
    inc_path = base / "v4" / "guardrail_incidents.json"
    if not inc_path.exists():
        return []
    with open(inc_path, "r", encoding="utf-8") as f:
        data = json.load(f)
    return data if isinstance(data, list) else data.get("incidents", [])


def record_incident(base: Path, run_id: str, step: str, reason: str, target: str) -> None:
    inc_path = base / "v4" / "guardrail_incidents.json"
    incidents = load_incidents(base)
    incidents.append({
        "id": f"INC-{len(incidents) + 1:03d}",
        "timestamp": utc_now(),
        "run_id": run_id,
        "step": step,
        "target": target,
        "reason": reason,
        "resolved": False,
    })
    atomic_write_json(inc_path, incidents)


def log_write(base: Path, run_id: str, step: str, target_rel: str, allowed: bool, reason: str) -> None:
    run_dir = base / "runs" / run_id
    write_log = run_dir / "write_log.jsonl"
    staged_dir = run_dir / "staged"
    entry = {
        "timestamp": utc_now(),
        "run_id": run_id,
        "step": step,
        "target": target_rel,
        "allowed": allowed,
        "reason": reason,
    }
    atomic_append_jsonl(write_log, [entry], staged_dir)


def rebuild_context_from_disk(base: Path, run_id: str) -> dict:
    """Reconstruct run context solely from on-disk ledgers and configs."""
    v4_dir = base / "v4"
    ledgers = {}
    for name in ("evidence.jsonl", "claims.jsonl", "candidates.jsonl", "weak_signals.jsonl"):
        p = v4_dir / name
        if p.exists():
            with open(p, "r", encoding="utf-8") as f:
                ledgers[name] = sum(1 for line in f if line.strip())
        else:
            ledgers[name] = 0

    context = {
        "run_id": run_id,
        "rebuilt_at": utc_now(),
        "ledger_counts": ledgers,
        "objective_exists": (base / "config" / "objective.yaml").exists(),
        "sources_exists": (v4_dir / "sources.json").exists(),
        "unresolved_incidents": sum(1 for i in load_incidents(base) if not i.get("resolved", False)),
    }
    atomic_write_json(base / "runs" / run_id / "context.json", context)
    return context


class OrchestratorHalt(Exception):
    def __init__(self, code: str, message: str):
        super().__init__(message)
        self.code = code
        self.message = message


def run_step(
    base: Path,
    run_id: str,
    step: str,
    manifest: dict,
    require_inputs: list[str] | None = None,
    simulate_write: str | None = None,
) -> None:
    run_dir = base / "runs" / run_id
    staged_dir = run_dir / "staged"

    if step == "F0":
        # 1. Check unresolved guardrail incidents
        incidents = load_incidents(base)
        unresolved = [i for i in incidents if not i.get("resolved", False)]
        if unresolved:
            raise OrchestratorHalt(
                "GUARDRAIL_BLOCKED",
                f"Unresolved guardrail incident(s) present: {[i['id'] for i in unresolved]}",
            )
        # 2. Verify locked files
        locks_ok, mismatches = relock.verify_locks(base)
        if not locks_ok:
            raise OrchestratorHalt(
                "LOCK_TAMPER",
                f"Locked file verification failed: {json.dumps(mismatches)}",
            )
        # 3. Rebuild context from disk
        rebuild_context_from_disk(base, run_id)

    # Check required inputs for this step if provided
    if require_inputs:
        for req in require_inputs:
            req_path = base / req if not Path(req).is_absolute() else Path(req)
            if not req_path.exists():
                raise OrchestratorHalt("MISSING_INPUT", f"Required input missing for {step}: {req}")

    # Simulate or enforce write allowlist
    if simulate_write and step == "F1":
        rel_target = normalize_rel(base, simulate_write)
        allowed, reason = is_write_allowed(rel_target, run_id)
        log_write(base, run_id, step, rel_target, allowed, reason)
        if not allowed:
            record_incident(base, run_id, step, reason, rel_target)
            raise OrchestratorHalt("WRITE_FORBIDDEN", reason)

    # Normal step state log (atomic staged commit)
    phase_res = phases.execute_phase(base, run_id, step, seed=manifest.get("seed", 42), staged_dir=staged_dir)
    step_log = run_dir / "fetch_log.jsonl"
    atomic_append_jsonl(
        step_log,
        [{"timestamp": utc_now(), "step": step, "status": "ok", "result": phase_res}],
        staged_dir,
    )
    log_write(base, run_id, step, f"runs/{run_id}/fetch_log.jsonl", True, "step_log")


def execute_run(
    base: Path,
    run_id: str,
    resume: bool = False,
    crash_at: str | None = None,
    end_phase: str | None = None,
    seed: int = 42,
    require_inputs: list[str] | None = None,
    simulate_write: str | None = None,
) -> tuple[int, dict]:
    run_dir = base / "runs" / run_id
    run_dir.mkdir(parents=True, exist_ok=True)
    manifest_path = run_dir / "manifest.json"

    if resume and manifest_path.exists():
        with open(manifest_path, "r", encoding="utf-8") as f:
            manifest = json.load(f)
        start_idx = len(manifest.get("completed_steps", []))
        manifest["status"] = "running"
        manifest["halt_reason"] = None
    else:
        manifest = {
            "run_id": run_id,
            "seed": seed,
            "status": "running",
            "current_step": "F0",
            "completed_steps": [],
            "started_at": utc_now(),
            "updated_at": utc_now(),
            "halt_reason": None,
        }
        start_idx = 0
        atomic_write_json(manifest_path, manifest)

    stop_idx = STEPS.index(end_phase) + 1 if (end_phase and end_phase in STEPS) else len(STEPS)
    for idx in range(start_idx, stop_idx):
        step = STEPS[idx]
        manifest["current_step"] = step
        manifest["updated_at"] = utc_now()
        atomic_write_json(manifest_path, manifest)

        if crash_at and step == crash_at:
            manifest["status"] = "crashed"
            manifest["halt_reason"] = f"Simulated crash at {step}"
            manifest["updated_at"] = utc_now()
            atomic_write_json(manifest_path, manifest)
            return 3, manifest

        try:
            # Always run F0-style safety check on resume too if starting mid-run
            if idx == start_idx and step != "F0":
                incidents = load_incidents(base)
                unresolved = [i for i in incidents if not i.get("resolved", False)]
                if unresolved:
                    raise OrchestratorHalt("GUARDRAIL_BLOCKED", f"Unresolved guardrail incident(s): {[i['id'] for i in unresolved]}")
                locks_ok, mismatches = relock.verify_locks(base)
                if not locks_ok:
                    raise OrchestratorHalt("LOCK_TAMPER", f"Locked file verification failed: {json.dumps(mismatches)}")

            run_step(
                base=base,
                run_id=run_id,
                step=step,
                manifest=manifest,
                require_inputs=require_inputs if step == "F1" else None,
                simulate_write=simulate_write,
            )
        except OrchestratorHalt as e:
            manifest["status"] = "halted"
            manifest["halt_reason"] = f"{e.code}: {e.message}"
            manifest["updated_at"] = utc_now()
            atomic_write_json(manifest_path, manifest)
            return 2, manifest

        manifest["completed_steps"].append(step)
        manifest["updated_at"] = utc_now()
        atomic_write_json(manifest_path, manifest)

    manifest["status"] = "completed"
    manifest["current_step"] = None
    manifest["updated_at"] = utc_now()
    atomic_write_json(manifest_path, manifest)
    return 0, manifest


def main() -> int:
    parser = argparse.ArgumentParser(description="Product Radar v4 Orchestrator")
    parser.add_argument("--base", type=Path, default=DEFAULT_BASE)
    parser.add_argument("--run-id", default="run_101")
    parser.add_argument("--resume", action="store_true")
    parser.add_argument("--crash-at", default=None)
    parser.add_argument("--end-phase", default=None)
    parser.add_argument("--seed", type=int, default=42)
    parser.add_argument("--require-input", action="append", default=None)
    parser.add_argument("--simulate-write", default=None)
    args = parser.parse_args()

    code, manifest = execute_run(
        base=args.base,
        run_id=args.run_id,
        resume=args.resume,
        crash_at=args.crash_at,
        end_phase=args.end_phase,
        seed=args.seed,
        require_inputs=args.require_input,
        simulate_write=args.simulate_write,
    )
    print(json.dumps({"exit_code": code, "status": manifest["status"], "halt_reason": manifest["halt_reason"], "completed_steps": len(manifest["completed_steps"])}))
    return code


if __name__ == "__main__":
    sys.exit(main())
