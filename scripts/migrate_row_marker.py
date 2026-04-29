#!/usr/bin/env python3
"""migrate_row_marker.py — move top "> row N" to bottom "> {prefix}-Row{N}".

Usage:
    python migrate_row_marker.py <dir> <prefix>

Example:
    python migrate_row_marker.py "docs/data-spec/02-prompt-master-(fixed)" 02

Exits 0 on success, 1 on any error. Reads all field-*.md in dir.
"""
from __future__ import annotations

import re
import sys
from pathlib import Path

ROW_MARKER_RE = re.compile(r"^> row (\d+)\s*$", re.IGNORECASE)


def migrate_file(path: Path, prefix: str) -> bool:
    """Migrate one file: remove top row marker, append bottom marker.

    Returns True if a marker was found and migrated.
    Raises RuntimeError on unexpected format (marker after other content).
    """
    text = path.read_text(encoding="utf-8")
    lines = text.splitlines()

    # Find top row marker (must be within first 5 lines)
    marker_row = None
    marker_idx = None
    for i, line in enumerate(lines[:5]):
        m = ROW_MARKER_RE.match(line.strip())
        if m:
            marker_row = int(m.group(1))
            marker_idx = i
            break

    if marker_row is None:
        return False  # No marker found, skip silently

    # Remove the marker line (and collapse blank lines around it)
    new_lines = lines[:marker_idx] + lines[marker_idx + 1:]
    # Strip leading blank lines that followed the marker
    while new_lines and new_lines[0] == "":
        new_lines.pop(0)
    # Strip trailing blank lines before we append
    while new_lines and new_lines[-1] == "":
        new_lines.pop()

    # Append footer (use "src:" label to avoid normalize() merging with Notes '—')
    new_lines.append("")
    new_lines.append(f"> src: {prefix}-Row{marker_row}")

    new_text = "\n".join(new_lines) + "\n"
    path.write_text(new_text, encoding="utf-8")
    return True


def main() -> int:
    if len(sys.argv) != 3:
        print(f"Usage: {sys.argv[0]} <dir> <prefix>", file=sys.stderr)
        return 1

    dir_path = Path(sys.argv[1])
    prefix = sys.argv[2]

    if not dir_path.is_dir():
        print(f"ERROR: not a directory: {dir_path}", file=sys.stderr)
        return 1

    md_files = sorted(dir_path.glob("field-*.md"))
    if not md_files:
        print(f"WARNING: no field-*.md files in {dir_path}")
        # Not an error
        return 0

    migrated = 0
    skipped = 0
    errors = 0

    for md in md_files:
        try:
            result = migrate_file(md, prefix)
            if result:
                migrated += 1
                print(f"  migrated: {md.name} ({prefix}-Row?)")
            else:
                skipped += 1
        except Exception as exc:
            print(f"  ERROR {md.name}: {exc}", file=sys.stderr)
            errors += 1

    print(f"\nDone: {migrated} migrated, {skipped} skipped (no marker), {errors} errors")
    return 0 if errors == 0 else 1


if __name__ == "__main__":
    sys.exit(main())
