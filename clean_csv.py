#!/usr/bin/env python3
"""Clean a messy csv file.

Trims spaces, drops empty rows and removes duplicate rows.
Can also dedupe on selected columns only.
"""

import argparse
import csv
import sys


def tidy(value):
    # trim ends and collapse repeated spaces inside
    return " ".join((value or "").split())


def tidy_headers(raw_fields):
    fields = []
    used = {}
    for i, name in enumerate(raw_fields, start=1):
        name = tidy(name) or f"column_{i}"
        if name in used:
            used[name] += 1
            name = f"{name}_{used[name]}"
        else:
            used[name] = 1
        fields.append(name)
    return fields


def main():
    parser = argparse.ArgumentParser(description="Clean a messy csv file")
    parser.add_argument("input", help="input csv file")
    parser.add_argument("-o", "--output", default="cleaned.csv", help="output csv file")
    parser.add_argument(
        "--key",
        help="column names for dedupe, separated by comma. default is whole row",
    )
    args = parser.parse_args()

    # utf-8-sig so files saved from Excel do not keep a hidden mark
    # on the first column name
    with open(args.input, newline="", encoding="utf-8-sig") as f:
        rows = list(csv.reader(f))

    if not rows:
        print("empty file:", args.input)
        return 1

    fields = tidy_headers(rows[0])
    data = rows[1:]

    key_idx = None
    if args.key:
        key_cols = [tidy(c) for c in args.key.split(",") if tidy(c)]
        missing = [c for c in key_cols if c not in fields]
        if missing:
            print("key column not found:", ", ".join(missing))
            print("available columns:", ", ".join(fields))
            return 1
        key_idx = [fields.index(c) for c in key_cols]

    seen = set()
    clean = []
    empty = 0
    dupes = 0

    for row in data:
        # clean first, then check duplicates. checking raw values
        # missed rows that only differed by extra spaces
        values = [tidy(v) for v in row]
        if all(v == "" for v in values):
            empty += 1
            continue

        # pad short rows so every row has the same width
        if len(values) < len(fields):
            values += [""] * (len(fields) - len(values))
        elif len(values) > len(fields):
            for n in range(len(fields) + 1, len(values) + 1):
                fields.append(f"extra_{n}")

        if key_idx is not None:
            key = tuple(values[i] for i in key_idx)
        else:
            key = tuple(values)

        if key in seen:
            dupes += 1
            continue
        seen.add(key)
        clean.append(values)

    with open(args.output, "w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerow(fields)
        for values in clean:
            writer.writerow(values + [""] * (len(fields) - len(values)))

    print(f"read {len(data)} rows from {args.input}")
    print(f"dropped {empty} empty rows and {dupes} duplicate rows")
    print(f"wrote {len(clean)} rows to {args.output}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
