"""
Independent Zero-Shared-Code PII Scanner for Product Radar v9.
Outputs findings (counts, file paths, line numbers, pattern names) WITHOUT
ever printing or storing raw PII values. Exits non-zero if any PII is detected.
"""

import argparse
import json
import re
import sys
from pathlib import Path

SCAN_RULES = [
    ("EMAIL_ADDR", re.compile(r"[a-zA-Z0-9_.+-]+@[a-zA-Z0-9-]+\.[a-zA-Z0-9-.]+")),
    ("PHONE_NUM", re.compile(r"(?:\+\d{1,3}[-.\s]?)?(?:\(\d{2,4}\)[-.\s]?)?\d{3,4}[-.\s]\d{4}\b|(?<!\d)(?:\+91[-.\s]?)?[6-9]\d{9}(?!\d)")),
    ("INDIA_PAN", re.compile(r"\b[A-Z]{5}\d{4}[A-Z]\b")),
    ("INDIA_AADHAAR", re.compile(r"\b\d{4}[- ]\d{4}[- ]\d{4}\b")),
    ("INDIA_IFSC", re.compile(r"\b[A-Z]{4}0[A-Z0-9]{6}\b")),
    ("CARD_NUM", re.compile(r"\b\d{4}[- ]?\d{4}[- ]?\d{4}[- ]?\d{4}\b")),
    ("AT_OR_U_HANDLE", re.compile(r"(?:^|\s)(?:u/[a-zA-Z0-9_-]{2,}|@[a-zA-Z0-9_.-]{3,})")),
]

ALLOW_CONTEXT = re.compile(
    r"(?:@[0-9]+x\.|@types/|@angular/|@babel/|@emotion/|@testing-library/|example\.com|test\.com|@import|@media|@keyframes|@dataclass|@property|@staticmethod|@classmethod|@pytest|\"id\":|\"question_id\":|\"answer_id\":|\"account_id\":|\"objectID\":|\"created_at_i\":|\"sha256\":|\"snapshot_sha256\":|/questions/|/issues/|apps\.apple\.com/|/id\d{9,10})"
)


def scan_file(path: Path) -> list[dict]:
    findings = []
    try:
        text = path.read_text(encoding="utf-8", errors="replace")
    except Exception as e:
        return [{"file": str(path), "line": 0, "rule": "READ_ERROR", "detail": str(e)}]

    for idx, line in enumerate(text.splitlines(), start=1):
        for rule_name, regex in SCAN_RULES:
            for m in regex.finditer(line):
                span_start = max(0, m.start() - 80)
                span_end = min(len(line), m.end() + 20)
                ctx = line[span_start:span_end]
                if ALLOW_CONTEXT.search(ctx):
                    continue
                findings.append({"file": str(path), "line": idx, "rule": rule_name})
    return findings


def scan_target(target: Path) -> dict:
    files = [target] if target.is_file() else [
        p for p in target.rglob("*")
        if p.is_file() and p.suffix.lower() in {".json", ".jsonl", ".csv", ".md", ".txt", ".yaml", ".yml", ".html"}
    ]
    all_findings = []
    for f in files:
        all_findings.extend(scan_file(f))

    by_rule = {}
    for item in all_findings:
        by_rule[item["rule"]] = by_rule.get(item["rule"], 0) + 1

    return {
        "scanned_files": len(files),
        "total_findings": len(all_findings),
        "by_rule": by_rule,
        "findings": all_findings[:200],
    }


def main() -> int:
    parser = argparse.ArgumentParser(description="Independent PII Scanner (v9)")
    parser.add_argument("target", type=Path)
    parser.add_argument("--out", type=Path, default=None)
    args = parser.parse_args()

    report = scan_target(args.target)
    if args.out:
        args.out.parent.mkdir(parents=True, exist_ok=True)
        args.out.write_text(json.dumps(report, indent=2), encoding="utf-8")

    print(json.dumps({
        "scanned_files": report["scanned_files"],
        "total_findings": report["total_findings"],
        "by_rule": report["by_rule"],
    }))
    return 0 if report["total_findings"] == 0 else 2


if __name__ == "__main__":
    sys.exit(main())
