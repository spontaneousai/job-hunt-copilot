#!/usr/bin/env python3
"""Build a deterministic .skill archive from the tracked skill directory."""

from __future__ import annotations

import argparse
import io
import re
import sys
import zipfile
from pathlib import Path


REPO_ROOT = Path(__file__).resolve().parents[1]
DEFAULT_SOURCE = REPO_ROOT / "job-hunt-copilot"
DEFAULT_OUTPUT = REPO_ROOT / "job-hunt-copilot.skill"
FIXED_TIMESTAMP = (2020, 1, 1, 0, 0, 0)
TEXT_SUFFIXES = {".md", ".yaml", ".yml", ".txt"}


def validate(source: Path) -> None:
    skill_file = source / "SKILL.md"
    if not skill_file.is_file():
        raise ValueError(f"missing required file: {skill_file}")

    text = skill_file.read_text(encoding="utf-8")
    frontmatter = re.match(r"\A---\n(.*?)\n---\n", text, re.DOTALL)
    if not frontmatter:
        raise ValueError("SKILL.md must start with YAML frontmatter")
    metadata = frontmatter.group(1)
    if not re.search(r"^name:\s*job-hunt-copilot\s*$", metadata, re.MULTILINE):
        raise ValueError("SKILL.md name must be job-hunt-copilot")
    if not re.search(r"^description:\s*\S", metadata, re.MULTILINE):
        raise ValueError("SKILL.md must contain a non-empty description")

    forbidden = ("/mnt/skills/", "resources/self_profile.md", "必须通过交互按钮")
    for path in source.rglob("*"):
        if path.is_file() and path.suffix in {".md", ".yaml", ".yml"}:
            content = path.read_text(encoding="utf-8")
            for value in forbidden:
                if value in content:
                    raise ValueError(f"platform-specific assumption {value!r} in {path}")


def build_archive(source: Path) -> bytes:
    validate(source)
    buffer = io.BytesIO()
    with zipfile.ZipFile(buffer, "w", compression=zipfile.ZIP_DEFLATED, compresslevel=9) as archive:
        for path in sorted(item for item in source.rglob("*") if item.is_file()):
            relative = Path(source.name) / path.relative_to(source)
            info = zipfile.ZipInfo(relative.as_posix(), FIXED_TIMESTAMP)
            info.compress_type = zipfile.ZIP_DEFLATED
            info.external_attr = 0o100644 << 16
            payload = path.read_bytes()
            if path.suffix.lower() in TEXT_SUFFIXES:
                payload = payload.replace(b"\r\n", b"\n").replace(b"\r", b"\n")
            archive.writestr(info, payload)
    return buffer.getvalue()


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--source", type=Path, default=DEFAULT_SOURCE)
    parser.add_argument("--output", type=Path, default=DEFAULT_OUTPUT)
    parser.add_argument("--check", action="store_true", help="verify that the output is current")
    args = parser.parse_args()

    expected = build_archive(args.source.resolve())
    output = args.output.resolve()
    if args.check:
        if not output.is_file() or output.read_bytes() != expected:
            print(f"{output} is missing or stale; run scripts/package_skill.py", file=sys.stderr)
            return 1
        print(f"OK: {output} matches {args.source.resolve()}")
        return 0

    output.write_bytes(expected)
    print(f"Built {output} ({len(expected)} bytes)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
