"""
Validates all Antigravity customizations (SKILL.md, agents/*.md, plugin.json)
in both the global product-radar plugin and workspace .agents/.
"""

import json
import sys
from pathlib import Path
import yaml

ROOTS = [
    Path(r"C:\Users\vk7mm\.gemini\config\plugins\product-radar"),
    Path(r"c:\Users\vk7mm\Grind\.agents"),
]


def validate_md_frontmatter(path: Path) -> list[str]:
    errs = []
    text = path.read_text(encoding="utf-8")
    if not text.startswith("---"):
        return [f"{path}: missing opening YAML frontmatter '---'"]
    parts = text.split("---", 2)
    if len(parts) < 3:
        return [f"{path}: missing closing YAML frontmatter '---'"]
    try:
        fm = yaml.safe_load(parts[1])
    except Exception as e:
        return [f"{path}: invalid YAML frontmatter: {e}"]
    if not isinstance(fm, dict):
        return [f"{path}: frontmatter is not a YAML mapping"]
    for req in ("name", "description"):
        val = fm.get(req)
        if not isinstance(val, str) or not val.strip():
            errs.append(f"{path}: missing or empty '{req}' in frontmatter")
    return errs


def main() -> int:
    errors = []
    checked = 0
    for root in ROOTS:
        if not root.exists():
            errors.append(f"Missing root: {root}")
            continue
        pj = root / "plugin.json"
        if pj.exists():
            try:
                data = json.loads(pj.read_text(encoding="utf-8"))
                if not data.get("name") or not data.get("version"):
                    errors.append(f"{pj}: missing name or version")
                checked += 1
            except Exception as e:
                errors.append(f"{pj}: invalid JSON: {e}")
        for md in root.rglob("*.md"):
            if md.name.upper() == "README.MD":
                continue
            checked += 1
            errors.extend(validate_md_frontmatter(md))

    if errors:
        for e in errors:
            print("ERROR:", e)
        return 1
    print(f"ALL_CUSTOMIZATIONS_VALID ({checked} files checked)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
