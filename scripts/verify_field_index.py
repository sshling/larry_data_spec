#!/usr/bin/env python3
"""verify_field_index.py — 逐字段核验 field-index.md 的 seq/row 是否与 xlsx 一致。

Usage:
    python verify_field_index.py 02    # 验证 02-prompt-master-(fixed)
    python verify_field_index.py 04    # 验证 04-fees-extraction
    python verify_field_index.py       # 验证全部

xlsx ground truth: 从 read_xlsx.py 生成的 .json 文件读取
field-index: 从 field-index.md 读取
"""
from __future__ import annotations

import json
import re
import sys
from pathlib import Path

# ── helpers ──────────────────────────────────────────────────────────────────

_ROW_RE = re.compile(r'^(\d{2})R(\d+)$')   # e.g. "04R003"


def parse_xlsx_json(json_path: str) -> dict[str, dict]:
    """Return {fid: {row_num, en_label, tier, source}} from read_xlsx.py output."""
    with open(json_path, encoding='utf-8') as f:
        data = json.load(f)
    fields = {}
    for r in data['rows']:
        fid = (r.get('Field ID') or '').strip()
        if not fid or fid.startswith(('─', '═')) or re.match(r'^\d+\.$', fid):
            continue
        fields[fid.upper()] = {
            'row_num': r['_row'],   # xlsx row number (int)
            'en_label': r.get('EN Label', '') or '',
            'tier': r.get('Tier', '') or '',
            'source': r.get('Source', '') or '',
            'section': r.get('Section', '') or '',
        }
    return fields


def _detect_has_row_num(text: str) -> bool:
    """Detect whether field-index.md has a row_num column (02 format) or not (04 format)."""
    for line in text.splitlines():
        line = line.strip()
        if not line.startswith('|'):
            continue
        parts = [p.strip().lower() for p in line.split('|')]
        if len(parts) >= 5 and ('row' in parts[2] or 'num' in parts[2]):
            return True
        if len(parts) >= 5 and ('字段' in parts[2] or 'field' in parts[2]):
            return False
    return True


def parse_field_index(md_path: str) -> dict[str, dict]:
    """Return {fid: {seq, row_num, en_label}} from field-index.md.
    Supports both 02-style (with row num column) and 04-style (without)."""
    with open(md_path, encoding='utf-8') as f:
        text = f.read()

    has_row_num = _detect_has_row_num(text)
    fields = {}

    for line in text.splitlines():
        line = line.strip()
        if not line.startswith('|'):
            continue
        parts = [p.strip() for p in line.split('|')]

        if has_row_num:
            # 02 format: | seq | row num | fid | en_label | zh_label | tier | source |
            if len(parts) < 5:
                continue
            seq = parts[1]
            row_num = parts[2]
            fid = parts[3].upper()
            en_label = parts[4]
            if not fid or not seq.isdigit():
                continue
            fields[fid] = {
                'seq': int(seq),
                'row_num': row_num,   # "122" or "04R003"
                'en_label': en_label,
            }
        else:
            # 04 format: | 序号 | 字段ID | 中文名 | 英文名 | tier | ...
            if len(parts) < 5:
                continue
            seq = parts[1]
            fid = parts[2].upper()
            en_label = parts[4]       # col 4 = 英文名
            if not fid or not seq.isdigit():
                continue
            fields[fid] = {
                'seq': int(seq),
                'row_num': None,
                'en_label': en_label,
            }

    return fields


def _parse_row_num(raw: str | None) -> int | None:
    """Convert field-index row_num string to int, or None if unparseable."""
    if raw is None:
        return None
    raw = raw.strip()
    if raw.isdigit():
        return int(raw)
    m = _ROW_RE.match(raw)
    if m:
        return int(m.group(2))
    return None


def _is_cross_series(series_prefix: str, row_num_raw: str | None) -> bool:
    """Check if a field-index entry is a cross-series reference."""
    if row_num_raw is None:
        return True
    m = _ROW_RE.match(row_num_raw.strip())
    if m and m.group(1) != series_prefix:
        return True
    return False


def verify_series(series_dir: str, json_path: str, index_path: str) -> list[str]:
    """Verify one series. Returns list of discrepancy lines."""
    xlsx_fields = parse_xlsx_json(json_path)
    idx_fields = parse_field_index(index_path)
    series_prefix = series_dir[:2]   # "02" or "04"

    report = []
    report.append(f"\n{'='*60}")
    report.append(f"  {series_dir}")
    report.append(f"{'='*60}")

    # Check: each xlsx field should appear in field-index
    missing_in_index = []
    for fid, xlsx_info in sorted(xlsx_fields.items()):
        if fid not in idx_fields:
            missing_in_index.append(f"  [MISSING in field-index.md] {fid} (xlsx row {xlsx_info['row_num']}) — {xlsx_info['en_label']}")

    if missing_in_index:
        report.append(f"\n  ✗ xlsx 字段在 field-index.md 中无记录 ({len(missing_in_index)} 条):")
        report.extend(missing_in_index)
    else:
        report.append(f"\n  ✓ 所有 xlsx 字段在 field-index.md 均有记录")

    # Check: each field-index field should match xlsx (separate cross-series refs)
    missing_in_xlsx = []
    cross_refs = []
    for fid, idx_info in sorted(idx_fields.items()):
        if fid not in xlsx_fields:
            if _is_cross_series(series_prefix, idx_info['row_num']):
                cross_refs.append(f"  [CROSS-REF] {fid} (seq={idx_info['seq']}, row={idx_info['row_num']})")
            else:
                missing_in_xlsx.append(f"  [MISSING in xlsx] {fid} (seq={idx_info['seq']}, index row={idx_info['row_num']})")

    if missing_in_xlsx:
        report.append(f"\n  ✗ field-index 字段在 xlsx 中无对应行 ({len(missing_in_xlsx)} 条):")
        report.extend(missing_in_xlsx)
    else:
        report.append(f"\n  ✓ field-index 所有本 series 字段在 xlsx 中均有对应行")

    if cross_refs:
        report.append(f"\n  ℹ 跨 series 引用 ({len(cross_refs)} 条，预期行为):")
        report.extend(cross_refs)

    # Check: row number consistency (only when field-index has row_num)
    row_errors = []
    for fid in sorted(set(xlsx_fields.keys()) & set(idx_fields.keys())):
        x = xlsx_fields[fid]
        i = idx_fields[fid]
        idx_row = _parse_row_num(i['row_num'])
        if idx_row is None:
            continue
        if x['row_num'] != idx_row:
            row_errors.append(f"  [ROW MISMATCH] {fid}: xlsx row={x['row_num']}, field-index row={i['row_num']} — {x['en_label']}")

    if row_errors:
        report.append(f"\n  ✗ Excel 行号不一致 ({len(row_errors)} 条):")
        report.extend(row_errors)
    else:
        report.append(f"\n  ✓ Excel 行号全部一致")

    # Summary
    total_xlsx = len(xlsx_fields)
    total_idx = len(idx_fields)
    report.append(f"\n  统计: xlsx 字段={total_xlsx}, field-index 字段={total_idx}, 跨 series 引用={len(cross_refs)}")
    if missing_in_index or missing_in_xlsx or row_errors:
        report.append(f"  结果: ✗ 有差异，需要修正")
    else:
        report.append(f"  结果: ✓ 完全一致")

    return report


SERIES_MAP = {
    '02': '02-prompt-master-(fixed)',
    '04': '04-fees-extraction',
}


def main() -> int:
    base = Path('docs/data-spec')

    if len(sys.argv) == 1:
        series = list(SERIES_MAP.values())
    else:
        key = sys.argv[1]
        if key not in SERIES_MAP:
            print(f"ERROR: unknown series '{key}'. Valid: {', '.join(SERIES_MAP)}")
            return 1
        series = [SERIES_MAP[key]]

    json_map = {
        '02-prompt-master-(fixed)': 'docs/data-spec/scripts/.tmp/02-prompt-master.json',
        '04-fees-extraction': 'docs/data-spec/scripts/.tmp/04-fees-extraction.json',
    }

    all_reports = []
    for s in series:
        json_path = json_map.get(s)
        if not json_path:
            continue
        index_path = base / s / 'field-index.md'

        if not Path(json_path).exists():
            print(f"SKIP: {json_path} not found (run read_xlsx.py first)")
            continue
        if not index_path.exists():
            print(f"SKIP: {index_path} not found")
            continue

        lines = verify_series(s, json_path, str(index_path))
        all_reports.extend(lines)

    print('\n'.join(all_reports))
    return 0


if __name__ == '__main__':
    sys.exit(main())
