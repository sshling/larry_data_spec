"""Read an .xlsx file and dump its contents as JSON for downstream analysis.

Hard contract:
- Source xlsx is **read-only** (uses openpyxl read_only mode). Never writes back.
- Failures (missing file, corrupt xlsx, bad sheet) raise immediately with a non-zero exit code.
- No fallback to markdown / heuristic guessing.

Usage:
    python read_xlsx.py <xlsx-path> <out-json-path> [--sheet <name>]

Output JSON shape:
{
    "source": "<absolute path to xlsx>",
    "sheet": "<sheet name>",
    "headers": [<column names from row 1>, ...],
    "rows": [
        {"_row": 2, "<header-1>": <value>, "<header-2>": <value>, ...},
        ...
    ],
    "stats": {"row_count": <int>, "col_count": <int>}
}
"""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

import openpyxl


def read_xlsx(xlsx_path: Path, sheet_name: str | None = None) -> dict:
    if not xlsx_path.exists():
        raise FileNotFoundError(f"xlsx not found: {xlsx_path}")

    # read_only=True ensures no writes; data_only=True returns formula results
    wb = openpyxl.load_workbook(xlsx_path, read_only=True, data_only=True)
    try:
        ws = wb[sheet_name] if sheet_name else wb.active
        rows_iter = ws.iter_rows(values_only=True)

        try:
            header_row = next(rows_iter)
        except StopIteration:
            raise ValueError(f"sheet '{ws.title}' is empty")

        headers = [str(h).strip() if h is not None else f"_col_{i}" for i, h in enumerate(header_row, start=1)]

        rows: list[dict] = []
        for row_idx, row in enumerate(rows_iter, start=2):
            if all(cell is None for cell in row):
                continue
            record: dict = {"_row": row_idx}
            for header, value in zip(headers, row):
                record[header] = value
            rows.append(record)

        return {
            "source": str(xlsx_path.resolve()),
            "sheet": ws.title,
            "headers": headers,
            "rows": rows,
            "stats": {"row_count": len(rows), "col_count": len(headers)},
        }
    finally:
        wb.close()


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("xlsx_path", type=Path, help="Path to source .xlsx")
    parser.add_argument("out_json", type=Path, help="Path for output .json")
    parser.add_argument("--sheet", default=None, help="Sheet name (default: active sheet)")
    args = parser.parse_args()

    data = read_xlsx(args.xlsx_path, args.sheet)
    args.out_json.parent.mkdir(parents=True, exist_ok=True)
    args.out_json.write_text(json.dumps(data, ensure_ascii=False, indent=2, default=str), encoding="utf-8")
    print(
        f"OK | sheet='{data['sheet']}' rows={data['stats']['row_count']} cols={data['stats']['col_count']} -> {args.out_json}"
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
