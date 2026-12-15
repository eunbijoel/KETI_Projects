#!/usr/bin/env python3
"""Structural checks for the AI Agent Skill Library (no upstream script execution)."""

from __future__ import annotations

import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
CATALOG = ROOT / "catalog.yaml"
ALLOWED_STATUS = {"unverified", "verified", "reference-only"}


def _load_yaml(path: Path) -> dict:
    try:
        import yaml  # type: ignore
    except ImportError:
        return _load_yaml_minimal(path)
    data = yaml.safe_load(path.read_text(encoding="utf-8"))
    if not isinstance(data, dict):
        raise SystemExit(f"catalog root must be a mapping: {path}")
    return data


def _load_yaml_minimal(path: Path) -> dict:
    """Tiny subset parser for this catalog when PyYAML is unavailable."""
    text = path.read_text(encoding="utf-8")
    skills: list[dict] = []
    current: dict | None = None
    in_skills = False

    for raw in text.splitlines():
        line = raw.split("#", 1)[0].rstrip()
        if not line.strip():
            continue
        if line.startswith("skills:"):
            in_skills = True
            continue
        if not in_skills:
            continue
        if line.startswith("  - id:"):
            if current:
                skills.append(current)
            current = {"id": line.split(":", 1)[1].strip().strip('"')}
            continue
        if current is None:
            continue
        m = re.match(r"^    ([a-z_]+):\s*(.*)$", line)
        if not m:
            continue
        key, val = m.group(1), m.group(2).strip()
        if val in ("", ">", "|"):
            current[key] = ""
            continue
        if val == "null":
            current[key] = None
        elif val.startswith('"') and val.endswith('"'):
            current[key] = val[1:-1]
        else:
            current[key] = val

    if current:
        skills.append(current)
    return {"skills": skills}


def _frontmatter_name(skill_md: Path) -> str | None:
    text = skill_md.read_text(encoding="utf-8")
    if not text.startswith("---"):
        return None
    end = text.find("\n---", 3)
    if end < 0:
        return None
    block = text[3:end]
    for line in block.splitlines():
        if line.startswith("name:"):
            return line.split(":", 1)[1].strip().strip('"').strip("'")
    return None


def main() -> int:
    errors: list[str] = []
    if not CATALOG.is_file():
        print(f"FAIL: missing {CATALOG}")
        return 1

    data = _load_yaml(CATALOG)
    skills = data.get("skills") or []
    if not skills:
        errors.append("catalog has no skills entries")

    for skill in skills:
        sid = skill.get("id", "<unknown>")
        status = skill.get("status")
        if status not in ALLOWED_STATUS:
            errors.append(f"{sid}: invalid status {status!r}")

        skill_md_path = skill.get("skill_md_path")
        if status == "reference-only":
            if skill_md_path not in (None, "", "null"):
                errors.append(f"{sid}: reference-only must not vendor skill_md_path")
            continue

        if not skill_md_path:
            errors.append(f"{sid}: skill_md_path required")
            continue

        abs_md = ROOT / skill_md_path
        if not abs_md.is_file():
            errors.append(f"{sid}: missing SKILL.md at {skill_md_path}")
            continue

        if skill.get("source_type") == "center":
            expected = Path(skill_md_path).parent.name
            actual = _frontmatter_name(abs_md)
            if actual and actual != expected:
                errors.append(
                    f"{sid}: SKILL.md name {actual!r} != directory {expected!r}"
                )

    # Center skill dirs (if any) must include SKILL.md
    skills_root = ROOT / "skills"
    for child in sorted(skills_root.iterdir()):
        if not child.is_dir() or child.name.startswith("."):
            continue
        if child.name.lower() == "readme.md":
            continue
        # skip if only README lives at skills/ level — directories only
        md = child / "SKILL.md"
        if not md.is_file():
            # allow placeholder dirs without SKILL only if empty of code; require SKILL
            errors.append(f"skills/{child.name}: missing SKILL.md")

    if errors:
        print("FAIL:")
        for e in errors:
            print(f"  - {e}")
        return 1

    print(f"OK: {len(skills)} catalog entries; structure checks passed")
    return 0


if __name__ == "__main__":
    sys.exit(main())
