#!/usr/bin/env python3
"""Validate the skill library.

Checks each .md file under the library root that the Hermes skills engine
treats as a skill candidate:
  - a YAML frontmatter block opens and closes,
  - it has non-empty `name` and `description` fields,
  - skill names are unique across the whole tree,
  - local markdown links resolve to a file that exists.

Exit code 0 means clean. Any failure is printed and exits non-zero.
Run with:  python scripts/validate_skills.py
"""

from __future__ import annotations

import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
LIBRARY = ROOT / "2026-10-03"

FRONTMATTER_RE = re.compile(r"\A---\r?\n(.*?)\r?\n---", re.DOTALL)
LINK_RE = re.compile(r"\[[^\]]*\]\(([^)]+)\)")


def frontmatter_fields(text: str) -> dict[str, str]:
    m = FRONTMATTER_RE.match(text)
    if not m:
        return {}
    fields: dict[str, str] = {}
    for line in m.group(1).splitlines():
        if ":" in line:
            key, _, val = line.partition(":")
            fields[key.strip()] = val.strip()
    return fields


def main() -> int:
    errors: list[str] = []
    seen_names: dict[str, list[Path]] = {}

    md_files = sorted(
        p for p in LIBRARY.rglob("*.md") if p.name.lower() != "readme.md"
    )

    for path in md_files:
        rel = path.relative_to(ROOT)
        try:
            text = path.read_text(encoding="utf-8")
        except UnicodeDecodeError as exc:
            errors.append(f"{rel}: cannot decode as UTF-8 ({exc})")
            continue

        fields = frontmatter_fields(text)
        if not fields:
            errors.append(f"{rel}: no YAML frontmatter block")
            continue

        name = fields.get("name", "").strip('"')
        desc = fields.get("description", "").strip('"')
        if not name:
            errors.append(f"{rel}: frontmatter has no `name` field")
        else:
            seen_names.setdefault(name, []).append(rel)
        if not desc:
            errors.append(f"{rel}: frontmatter has no `description` field")

        # Local markdown links must resolve to an existing file.
        for link in LINK_RE.findall(text):
            link = link.split("#", 1)[0]
            if not link or re.match(r"^[a-z]+://", link, re.I):
                continue
            target = (path.parent / link).resolve()
            if not target.exists():
                errors.append(f"{rel}: broken link -> {link}")

    for name, paths in seen_names.items():
        if len(paths) > 1:
            joined = ", ".join(str(p) for p in paths)
            errors.append(f"duplicate skill name '{name}' in: {joined}")

    if errors:
        print(f"validation FAILED with {len(errors)} issue(s)")
        for err in errors:
            print(f"  - {err}")
        return 1

    print(f"validation PASSED: {len(md_files)} skill file(s), no duplicate names, no broken local links")
    return 0


if __name__ == "__main__":
    sys.exit(main())