#!/usr/bin/env python3
"""compare_xlsx_to_md.py — diff xlsx-derived JSON against field-*.md files.

Usage:
    python compare_xlsx_to_md.py <json_path> <md_dir> [--out <report.md>]

Exits 0 if no mismatches, 1 otherwise. xlsx is never touched.
"""
from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path

EM_DASH = "—"
NULL_PLACEHOLDERS = {"", EM_DASH, "[不需要提示]", "[无需校验]", "N/A", "n/a", "NULL", "null", "None"}
RULE_ROW_FID = re.compile(r"^\d+\.$")
HEADER_ROW_PREFIXES = ("─", "═")
SRC_FOOTER_RE = re.compile(r"^> src: \d{2}R\d+\s*$")


def normalize(v) -> str | None:
    if v is None:
        return None
    s = str(v).strip()
    if s in NULL_PLACEHOLDERS:
        return None
    # collapse whitespace runs (md indenting / xlsx soft wraps differ)
    s = re.sub(r"\s+", " ", s)
    return s


def strip_code_fence(s: str) -> str:
    s = s.strip()
    if not (s.startswith("```") and s.endswith("```")):
        return s
    parts = s.split("\n")
    if len(parts) < 1:
        return s
    parts = parts[1:]
    if parts and parts[-1].rstrip() == "```":
        parts = parts[:-1]
    return "\n".join(parts).strip()


def strip_src_footer(s: str) -> str:
    """Strip trailing '> src: XX-RowN' metadata line from section content."""
    lines = s.splitlines()
    lines = [l for l in lines if not SRC_FOOTER_RE.match(l.strip())]
    return "\n".join(lines).strip()


def parse_md(path: Path) -> dict[str, str]:
    text = path.read_text(encoding="utf-8")
    sections: dict[str, str] = {}
    cur_name = None
    cur_buf: list[str] = []
    for line in text.splitlines():
        if line.startswith("## "):
            if cur_name is not None:
                sections[cur_name] = strip_src_footer(strip_code_fence("\n".join(cur_buf).strip()))
            cur_name = line[3:].strip()
            cur_buf = []
        elif cur_name is not None:
            cur_buf.append(line)
    if cur_name is not None:
        sections[cur_name] = strip_src_footer(strip_code_fence("\n".join(cur_buf).strip()))
    return sections


def find_md(md_dir: Path, fid: str) -> Path | None:
    fid_l = fid.lower()
    candidates = list(md_dir.glob(f"field-*-{fid_l}.md")) + list(md_dir.glob(f"field-*-{fid_l}-*.md"))
    return candidates[0] if candidates else None


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("json_path")
    ap.add_argument("md_dir")
    ap.add_argument("--out", default=None)
    args = ap.parse_args()

    data = json.loads(Path(args.json_path).read_text(encoding="utf-8"))
    md_dir = Path(args.md_dir)
    if not md_dir.is_dir():
        print(f"ERROR: md_dir not a directory: {md_dir}", file=sys.stderr)
        return 2

    report: list[str] = []
    summary = {"rows_checked": 0, "missing_md": 0, "mismatches": 0, "files_with_diffs": 0}

    sections = list(data["headers"])

    for row in data["rows"]:
        fid = row.get("Field ID")
        if not fid:
            continue
        fid_s = str(fid).strip()
        if fid_s.startswith(HEADER_ROW_PREFIXES) or RULE_ROW_FID.match(fid_s):
            continue
        summary["rows_checked"] += 1
        md_path = find_md(md_dir, fid_s)
        if md_path is None:
            report.append(f"\n## row {row['_row']} {fid_s} -- MD MISSING")
            summary["missing_md"] += 1
            continue

        md = parse_md(md_path)
        diffs = []
        for col in sections:
            xv = normalize(row.get(col))
            mv = normalize(md.get(col))
            if xv != mv:
                diffs.append((col, xv, mv))
        if diffs:
            summary["mismatches"] += len(diffs)
            summary["files_with_diffs"] += 1
            report.append(f"\n## row {row['_row']} {fid} -> `{md_path.name}`\n")
            for col, xv, mv in diffs:
                report.append(f"- **{col}**")
                report.append(f"  - xlsx: {xv!r}")
                report.append(f"  - md:   {mv!r}")

    out_lines = [
        f"# Diff Report",
        f"",
        f"- json: `{args.json_path}`",
        f"- md_dir: `{args.md_dir}`",
        f"- rows checked: {summary['rows_checked']}",
        f"- md missing: {summary['missing_md']}",
        f"- files with diffs: {summary['files_with_diffs']}",
        f"- total mismatches: {summary['mismatches']}",
        f"",
        *report,
    ]
    out_text = "\n".join(out_lines) + "\n"

    if args.out:
        Path(args.out).write_text(out_text, encoding="utf-8")
        print(f"wrote {args.out}: {summary['mismatches']} mismatches in {summary['files_with_diffs']} files (md missing: {summary['missing_md']})")
    else:
        print(out_text)

    return 0 if summary["mismatches"] == 0 and summary["missing_md"] == 0 else 1


if __name__ == "__main__":
    sys.exit(main())
