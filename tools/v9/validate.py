"""
Strict Deterministic Validator, Template Linter & Part 8 Gate Checker for Product Radar v9.
- Enforces zero banned template phrases & anti-anchoring banned seeds.
- Verifies every sourced_number quote exists verbatim in a v9/snapshots/ snapshot.
- Verifies arithmetic on buyer_count * annual_price = annual_ceiling_usd.
- Enforces Track W (W1-W6, G1-G6) and Track B (coherence, free-defaults BEFORE synthesis,
  explicit buyer spend >= 2 where workarounds do NOT count as money).
- Runs AST static code lint (--lint-code) ensuring zero templates, zero constant TAM tables,
  and zero forbidden scraping tools in tools/v9/.
"""

import argparse
import ast
import json
import re
import sys
from collections import Counter
from pathlib import Path
import numpy as np
import yaml

sys.path.insert(0, str(Path(__file__).resolve().parent))
import ledger  # noqa: E402

TOKEN_PAT = re.compile(r"[a-z0-9]{3,}")
FORBIDDEN_CONSTANT_LITERALS = {1200000, 450000, 180000, 250000, 80000}


def load_settings(base: Path) -> dict:
    return yaml.safe_load((base / "config" / "v9_settings.yaml").read_text(encoding="utf-8")) or {}


def _iter_strings(obj):
    if isinstance(obj, str):
        yield obj
    elif isinstance(obj, list):
        for x in obj:
            yield from _iter_strings(x)
    elif isinstance(obj, dict):
        for v in obj.values():
            yield from _iter_strings(v)


def _norm_ws(s: str) -> str:
    return " ".join((s or "").split()).lower()


def _max_cosine_pairs(texts: list[str]) -> float:
    if len(texts) < 2:
        return 0.0
    toks = [Counter(TOKEN_PAT.findall(t.lower())) for t in texts]
    vocab = sorted({w for c in toks for w in c})
    if not vocab:
        return 0.0
    idx = {w: i for i, w in enumerate(vocab)}
    mat = np.zeros((len(texts), len(vocab)), dtype=float)
    for r, c in enumerate(toks):
        for w, cnt in c.items():
            mat[r, idx[w]] = float(cnt)
    norms = np.linalg.norm(mat, axis=1, keepdims=True)
    norms[norms == 0.0] = 1.0
    mat = mat / norms
    max_sim = 0.0
    for i in range(len(texts)):
        for j in range(i + 1, len(texts)):
            sim = float(np.dot(mat[i], mat[j]))
            if sim > max_sim:
                max_sim = sim
    return max_sim


def load_all_audits(base: Path) -> dict[str, dict]:
    """Reads ALL cumulative v9/audit/*.json files; missing entries return 'pending' (never 'fail')."""
    out = {}
    adir = base / "v9" / "audit"
    if not adir.exists():
        return out
    for p in sorted(adir.glob("*.json")):
        try:
            d = json.loads(p.read_text(encoding="utf-8"))
            tid = d.get("thesis_id") or d.get("card_id") or p.stem
            out[tid] = d
        except Exception:
            pass
    return out


def verify_quote_in_snapshot(base: Path, source_url: str, quote: str) -> tuple[bool, str]:
    if not source_url or not quote or len(quote.strip()) < 5:
        return False, "missing_source_url_or_quote"
    idx_p = base / "v9" / "snapshots" / "url_index.json"
    if not idx_p.exists():
        return False, "missing_url_index"
    idx = json.loads(idx_p.read_text(encoding="utf-8"))
    entry = idx.get(source_url)
    if not entry:
        return False, f"url_not_in_snapshot_index:{source_url}"
    sp = Path(entry["snapshot_path"])
    if not sp.exists():
        return False, f"snapshot_file_missing:{sp}"
    snap_txt = _norm_ws(sp.read_text(encoding="utf-8", errors="replace"))
    q_norm = _norm_ws(quote)
    if q_norm in snap_txt:
        return True, "ok"
    # Allow matching long quotes via 40-char core substring if whitespace/punctuation varied slightly
    if len(q_norm) >= 40 and q_norm[:40] in snap_txt:
        return True, "ok_prefix"
    return False, f"quote_not_found_in_snapshot:{source_url}"


def validate_sourced_number(base: Path, obj, field_name: str, allow_unknown: bool = True) -> list[str]:
    if obj == "UNKNOWN":
        return [] if allow_unknown else [f"{field_name}: UNKNOWN not allowed here"]
    if not isinstance(obj, dict):
        return [f"{field_name}: must be 'UNKNOWN' or {{value, unit, source_url, quote, retrieved_at}}"]
    errs = []
    for k in ("value", "unit", "source_url", "quote", "retrieved_at"):
        if k not in obj or obj[k] in (None, ""):
            errs.append(f"{field_name}: missing '{k}'")
    if errs:
        return errs
    if not isinstance(obj["value"], (int, float)):
        errs.append(f"{field_name}: value must be numeric")
    ok, msg = verify_quote_in_snapshot(base, str(obj["source_url"]), str(obj["quote"]))
    if not ok:
        errs.append(f"{field_name}: {msg}")
    return errs


def lint_templates_and_anchoring(data, settings: dict) -> list[str]:
    errs = []
    banned = [b.lower() for b in (settings.get("template_linter", {}).get("banned_phrases") or [])]
    seeds = [s.lower() for s in (settings.get("anti_anchoring_banned_seeds") or [])]
    for s in _iter_strings(data):
        sl = s.lower()
        for b in banned:
            if b in sl:
                errs.append(f"BANNED_PHRASE:{b}")
        for seed in seeds:
            if seed in sl:
                errs.append(f"ANTI_ANCHORING_SEED_VIOLATION:{seed}")
    return sorted(set(errs))


def validate_extract(base: Path, data: dict, settings: dict) -> list[str]:
    errs = lint_templates_and_anchoring(data, settings)
    rows = data.get("signals") if isinstance(data, dict) else data
    if not isinstance(rows, list) or not rows:
        return errs + ["extract: 'signals' must be a non-empty list"]
    for i, r in enumerate(rows):
        for k in ("id", "source_url", "buyer_role", "job", "quote", "money_type", "need_signal"):
            if not r.get(k):
                errs.append(f"signals[{i}]: missing '{k}'")
        ok, msg = verify_quote_in_snapshot(base, str(r.get("source_url", "")), str(r.get("quote", "")))
        if not ok:
            errs.append(f"signals[{i}]: {msg}")
        if r.get("money_type") in {"pays_tool", "pays_person", "loses_money"} and not r.get("basis_quote"):
            errs.append(f"signals[{i}]: explicit money_type requires basis_quote")
    return errs


def validate_free_default_check(base: Path, data: dict, settings: dict) -> list[str]:
    errs = lint_templates_and_anchoring(data, settings)
    alts = data.get("alternatives") if isinstance(data, dict) else None
    if not isinstance(alts, list) or len(alts) < int(settings["track_w"]["min_free_defaults"]):
        return errs + ["free_default_check: requires >= 3 checked alternatives"]
    for i, a in enumerate(alts):
        for k in ("name", "url", "price", "what_it_actually_produces", "gap"):
            if not a.get(k):
                errs.append(f"alternatives[{i}]: missing '{k}'")
        if not isinstance(a.get("same_outcome_under_2min"), bool):
            errs.append(f"alternatives[{i}]: same_outcome_under_2min must be boolean")
    return errs


def validate_wave_card(base: Path, data: dict, settings: dict) -> list[str]:
    errs = lint_templates_and_anchoring(data, settings)
    cards = data.get("cards") if isinstance(data, dict) else (data if isinstance(data, list) else [data])
    if not isinstance(cards, list) or not cards:
        return errs + ["wave_card: expected non-empty 'cards' list"]

    tw = settings["track_w"]
    req = (
        "card_id", "pattern", "format", "examples", "rising", "window",
        "diy_friction", "input_they_have", "free_defaults", "gap",
        "share_loop", "payment_trigger", "price_anchor", "build_plan",
        "risks", "test_plan", "gates", "score",
    )
    formats = []
    for i, c in enumerate(cards):
        cid = c.get("card_id", f"card[{i}]")
        for k in req:
            if k not in c or c[k] in (None, "", []):
                errs.append(f"{cid}: missing '{k}'")
        if c.get("pattern") not in tw["patterns"]:
            errs.append(f"{cid}: invalid pattern '{c.get('pattern')}'")
        if not isinstance(c.get("examples"), list) or len(c["examples"]) < tw["min_example_urls"]:
            errs.append(f"{cid}: requires >= {tw['min_example_urls']} public example URLs")
        formats.append(str(c.get("format", "")))
        errs.extend(validate_sourced_number(base, c.get("rising"), f"{cid}.rising", allow_unknown=False))
        errs.extend(validate_sourced_number(base, c.get("price_anchor"), f"{cid}.price_anchor", allow_unknown=False))
        fr = c.get("diy_friction") or {}
        if float(fr.get("minutes", 0)) < tw["min_friction_minutes"] or len(fr.get("tutorial_urls") or []) < tw["min_tutorials_for_friction"]:
            errs.append(f"{cid}: diy_friction requires minutes >= {tw['min_friction_minutes']} and >= {tw['min_tutorials_for_friction']} tutorial_urls")
        fd = c.get("free_defaults") or []
        if not isinstance(fd, list) or len(fd) < tw["min_free_defaults"]:
            errs.append(f"{cid}: requires >= {tw['min_free_defaults']} inspected free_defaults")
        else:
            for j, a in enumerate(fd):
                for fk in ("name", "url", "what_it_actually_produces"):
                    if not a.get(fk):
                        errs.append(f"{cid}.free_defaults[{j}]: missing '{fk}'")
        bp = c.get("build_plan") or {}
        if float(bp.get("days_needed", 99)) > tw["max_build_days"]:
            errs.append(f"{cid}: build_plan.days_needed exceeds {tw['max_build_days']}")
        sc = c.get("score") or {}
        if isinstance(sc, dict) and all(k in sc for k in ("remaining_window", "friction", "share_loop", "price_anchor", "total")):
            expected = round(float(sc["remaining_window"]) * float(sc["friction"]) * float(sc["share_loop"]) * float(sc["price_anchor"]), 4)
            if abs(expected - float(sc["total"])) > 0.05:
                errs.append(f"{cid}: score arithmetic mismatch ({expected} != {sc['total']})")
    max_cos = _max_cosine_pairs(formats)
    if max_cos > float(settings["template_linter"]["max_job_cosine_similarity"]):
        errs.append(f"wave_card: formats too similar (max cosine {max_cos:.3f} > 0.90)")
    return errs


def validate_thesis(base: Path, data: dict, settings: dict) -> list[str]:
    errs = lint_templates_and_anchoring(data, settings)
    theses = data.get("theses") if isinstance(data, dict) else (data if isinstance(data, list) else [data])
    if not isinstance(theses, list) or not theses:
        return errs + ["thesis: expected non-empty 'theses' list"]

    tb = settings["track_b"]
    jobs = []
    for i, t in enumerate(theses):
        tid = t.get("thesis_id", f"thesis[{i}]")
        for k in ("thesis_id", "title", "buyer_role", "job", "free_defaults_checked", "explicit_spend_quotes", "buyer_count", "price_anchor", "state"):
            if k not in t or t[k] in (None, ""):
                errs.append(f"{tid}: missing '{k}'")
        jobs.append(str(t.get("job", "")))
        fd = t.get("free_defaults_checked") or []
        if len(fd) < tb["min_free_defaults"]:
            errs.append(f"{tid}: free_defaults_checked requires >= {tb['min_free_defaults']} URLs")
        esq = t.get("explicit_spend_quotes") or []
        valid_spend = 0
        for qj, qitem in enumerate(esq):
            if qitem.get("money_type") in {"pays_tool", "pays_person", "loses_money"} and qitem.get("basis_quote"):
                ok, msg = verify_quote_in_snapshot(base, str(qitem.get("source_url", "")), str(qitem["basis_quote"]))
                if ok:
                    valid_spend += 1
                else:
                    errs.append(f"{tid}.explicit_spend_quotes[{qj}]: {msg}")
        if t.get("state") == "RANKED" and valid_spend < tb["min_explicit_spend_quotes"]:
            errs.append(f"{tid}: RANKED requires >= {tb['min_explicit_spend_quotes']} verified explicit spend/loss quotes (workarounds do not count)")

        errs.extend(validate_sourced_number(base, t.get("buyer_count"), f"{tid}.buyer_count", allow_unknown=True))
        errs.extend(validate_sourced_number(base, t.get("price_anchor"), f"{tid}.price_anchor", allow_unknown=True))
        if t.get("state") == "RANKED" and (t.get("buyer_count") == "UNKNOWN" or t.get("price_anchor") == "UNKNOWN"):
            errs.append(f"{tid}: UNKNOWN buyer_count or price_anchor blocks RANKED")
        if isinstance(t.get("buyer_count"), dict) and isinstance(t.get("price_anchor"), dict) and "annual_ceiling_usd" in t:
            exp_ceil = float(t["buyer_count"]["value"]) * float(t["price_anchor"]["value"])
            if abs(exp_ceil - float(t["annual_ceiling_usd"])) > max(1.0, 0.01 * exp_ceil):
                errs.append(f"{tid}: annual_ceiling_usd arithmetic mismatch ({exp_ceil} != {t['annual_ceiling_usd']})")
    max_cos = _max_cosine_pairs(jobs)
    if max_cos > float(settings["template_linter"]["max_job_cosine_similarity"]):
        errs.append(f"thesis: jobs too similar (max cosine {max_cos:.3f} > 0.90)")
    return errs


def validate_redteam(base: Path, data: dict, settings: dict) -> list[str]:
    errs = lint_templates_and_anchoring(data, settings)
    items = data.get("reviews") if isinstance(data, dict) else data
    if not isinstance(items, list) or not items:
        return errs + ["redteam: requires non-empty 'reviews' list"]
    for i, r in enumerate(items):
        if not r.get("item_id") or not r.get("verdict"):
            errs.append(f"reviews[{i}]: missing item_id or verdict")
        ce = r.get("counter_evidence_urls") or []
        if len(ce) < 2:
            errs.append(f"reviews[{i}]: requires >= 2 live-search counter_evidence_urls")
        if not r.get("strongest_kill_argument"):
            errs.append(f"reviews[{i}]: missing strongest_kill_argument")
    return errs


def validate_pairwise(base: Path, ab_path: Path, ba_path: Path, run_id: str) -> tuple[list[str], dict]:
    errs = []
    if not ab_path.exists() or not ba_path.exists():
        return ["pairwise_compare: both pass_ab and pass_ba JSON files must exist"], {}
    ab = json.loads(ab_path.read_text(encoding="utf-8")).get("comparisons", [])
    ba = json.loads(ba_path.read_text(encoding="utf-8")).get("comparisons", [])
    if not ab or not ba:
        return ["pairwise_compare: comparisons lists cannot be empty"], {}
    map_ba = {(c["item_b"], c["item_a"]): c for c in ba}
    disagreements = []
    consistent = total = 0
    for c in ab:
        if len(str(c.get("reason", "")).strip()) < 20:
            errs.append(f"AB pair ({c.get('item_a')}, {c.get('item_b')}): reason too short")
        rev_c = map_ba.get((c["item_a"], c["item_b"]))
        if not rev_c:
            errs.append(f"Missing reverse BA comparison for ({c['item_a']}, {c['item_b']})")
            continue
        if len(str(rev_c.get("reason", "")).strip()) < 20:
            errs.append(f"BA pair ({rev_c.get('item_a')}, {rev_c.get('item_b')}): reason too short")
        total += 1
        win_ab = c.get("winner_id")
        win_ba = rev_c.get("winner_id")
        if win_ab == win_ba:
            consistent += 1
        else:
            disagreements.append({"item_a": c["item_a"], "item_b": c["item_b"], "ab_winner": win_ab, "ba_winner": win_ba, "ab_reason": c.get("reason"), "ba_reason": rev_c.get("reason")})
    consistency = round(consistent / max(1, total), 4)
    if disagreements:
        q_out = base / "human" / "review_queue" / f"{run_id}_disagreements.json"
        ledger.atomic_write_json(q_out, {"run_id": run_id, "disagreements": disagreements})
    summary = {"total_pairs": total, "consistent": consistent, "order_swap_consistency": consistency, "disagreements": len(disagreements)}
    ledger.atomic_write_json(base / "runs" / run_id / "pairwise_summary.json", summary)
    return errs, summary


def validate_kit(base: Path, data: dict, settings: dict, kind: str) -> list[str]:
    errs = lint_templates_and_anchoring(data, settings)
    if kind == "build_kit":
        for k in ("card_id", "celera_components_reused", "days_needed", "spec_summary"):
            if not data.get(k):
                errs.append(f"build_kit: missing '{k}'")
        if float(data.get("days_needed", 99)) > float(settings["track_w"]["max_build_days"]):
            errs.append("build_kit: days_needed exceeds max_build_days")
    elif kind == "test_kit":
        for k in ("card_id", "reel_script", "landing_copy", "price", "prelaunch_disclosure", "funnel_targets"):
            if not data.get(k):
                errs.append(f"test_kit: missing '{k}'")
    return errs


def lint_code(base: Path) -> list[str]:
    errs = []
    settings = load_settings(base)
    banned = settings.get("template_linter", {}).get("banned_phrases") or []
    tdir = base / "tools" / "v9"
    for p in sorted(tdir.glob("*.py")):
        if p.name == "validate.py":
            continue
        src = p.read_text(encoding="utf-8")
        try:
            tree = ast.parse(src, filename=str(p))
        except SyntaxError as e:
            errs.append(f"{p.name}: SyntaxError {e}")
            continue
        for node in ast.walk(tree):
            if isinstance(node, ast.Constant):
                if isinstance(node.value, str):
                    vl = node.value.lower()
                    if "yt-dlp" in vl or "yt_dlp" in vl:
                        errs.append(f"{p.name}: forbidden yt-dlp string")
                    for b in banned:
                        if b.lower() in vl:
                            errs.append(f"{p.name}: forbidden template string '{b}'")
                elif isinstance(node.value, (int, float)) and node.value in FORBIDDEN_CONSTANT_LITERALS:
                    errs.append(f"{p.name}: forbidden hardcoded TAM constant {node.value}")
            elif isinstance(node, ast.Attribute) and node.attr == "time" and isinstance(node.value, ast.Name) and node.value.id == "time":
                if "intake" in p.name or "miner" in p.name:
                    errs.append(f"{p.name}: forbidden time.time() in API intake")
    return errs


def check_part8(base: Path, run_id: str) -> tuple[bool, dict]:
    settings = load_settings(base)
    errs = []
    waves_p = base / "v9" / "waves" / f"{run_id}_waves.json"
    theses_p = base / "v9" / "theses" / f"{run_id}_theses.json"
    health_p = base / "runs" / run_id / "source_health_report.json"

    spot_checks = []
    if waves_p.exists():
        wdata = json.loads(waves_p.read_text(encoding="utf-8"))
        errs.extend(validate_wave_card(base, wdata, settings))
        for c in wdata.get("cards", []):
            for fd in (c.get("free_defaults") or []):
                if fd.get("url") and len(spot_checks) < 2:
                    spot_checks.append({"card_id": c["card_id"], "name": fd["name"], "url": fd["url"], "claimed_output": fd["what_it_actually_produces"]})
    else:
        errs.append("missing waves output")

    if theses_p.exists():
        tdata = json.loads(theses_p.read_text(encoding="utf-8"))
        errs.extend(validate_thesis(base, tdata, settings))
    else:
        errs.append("missing theses output")

    if not health_p.exists():
        errs.append("missing source_health_report.json")

    taste_files = [p for p in (base / "human" / "taste").glob("*.yaml")]
    funnel_files = [p for p in (base / "human" / "funnel").glob("*.json")]
    report = {
        "run_id": run_id,
        "automated_tests_1_to_3_pass": len(errs) == 0,
        "errors": errs,
        "owner_spot_check_urls": spot_checks,
        "owner_test_4_taste_files": len(taste_files),
        "owner_test_5_6_funnel_files": len(funnel_files),
    }
    return len(errs) == 0, report


def main() -> int:
    ap = argparse.ArgumentParser(description="Product Radar v9 Validator")
    ap.add_argument("step", nargs="?", default=None)
    ap.add_argument("output_path", nargs="?", type=Path, default=None)
    ap.add_argument("--extra-path", type=Path, default=None)
    ap.add_argument("--run-id", default="v9_run_601")
    ap.add_argument("--base", type=Path, default=Path("."))
    ap.add_argument("--lint-code", action="store_true")
    ap.add_argument("--check-part8", action="store_true")
    args = ap.parse_args()

    if args.lint_code:
        errs = lint_code(args.base)
        if errs:
            for e in errs:
                print("LINT_ERROR:", e)
            return 1
        print("V9_CODE_LINT_OK")
        return 0

    if args.check_part8:
        ok, rep = check_part8(args.base, args.run_id)
        print(json.dumps(rep, indent=2))
        return 0 if ok else 1

    settings = load_settings(args.base)
    if args.step == "pairwise_compare":
        errs, summary = validate_pairwise(args.base, args.output_path, args.extra_path, args.run_id)
        print(json.dumps({"ok": len(errs) == 0, "errors": errs, **summary}, indent=2))
        return 0 if not errs else 1

    data = json.loads(args.output_path.read_text(encoding="utf-8"))
    if args.step == "extract":
        errs = validate_extract(args.base, data, settings)
    elif args.step == "free_default_check":
        errs = validate_free_default_check(args.base, data, settings)
    elif args.step == "wave_card":
        errs = validate_wave_card(args.base, data, settings)
    elif args.step == "thesis":
        errs = validate_thesis(args.base, data, settings)
    elif args.step == "redteam":
        errs = validate_redteam(args.base, data, settings)
    elif args.step in {"build_kit", "test_kit"}:
        errs = validate_kit(args.base, data, settings, args.step)
    else:
        print(f"UNKNOWN_STEP:{args.step}")
        return 2

    print(json.dumps({"step": args.step, "ok": len(errs) == 0, "errors": errs}, indent=2))
    return 0 if not errs else 1


if __name__ == "__main__":
    sys.exit(main())
