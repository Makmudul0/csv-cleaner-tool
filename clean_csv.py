#!/usr/bin/env python3
"""Clean a messy csv file.

Trims spaces, drops empty rows and removes duplicate rows.
Can also dedupe on selected columns only.
"""

import argparse
import csv
import sys


def main():
    parser = argparse.ArgumentParser(description="Clean a messy csv file")
    parser.add_argument("input", help="input csv file")
    parser.add_argument("-o", "--output", default="cleaned.csv", help="output csv file")
    parser.add_argument(
        "--key",
        help="column names for dedupe, separated by comma. default is whole row",
    )
    args = parser.parse_args()

    with open(args.input, newline="", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        if not reader.fieldnames:
            print("no header found in", args.input)
            return 1
        fields = reader.fieldnames
        rows = list(reader)

    key_cols = None
    if args.key:
        key_cols = [c.strip() for c in args.key.split(",") if c.strip()]
        missing = [c for c in key_cols if c not in fields]
        if missing:
            print("key column not found:", ", ".join(missing))
            print("available columns:", ", ".join(fields))
            return 1

    seen = set()
    clean = []
    empty = 0
    dupes = 0

    for row in rows:
        values = [(row.get(c) or "") for c in fields]
        if all(v.strip() == "" for v in values):
            empty += 1
            continue

        if key_cols:
            key = tuple(row.get(c) or "" for c in key_cols)
        else:
            key = tuple(values)

        if key in seen:
            dupes += 1
            continue
        seen.add(key)

        clean.append({c: (row.get(c) or "").strip() for c in fields})

    with open(args.output, "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=fields)
        writer.writeheader()
        writer.writerows(clean)

    print(f"read {len(rows)} rows from {args.input}")
    print(f"dropped {empty} empty rows and {dupes} duplicate rows")
    print(f"wrote {len(clean)} rows to {args.output}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
