"""Rank offline experiment runs by one decimal-valued metric."""
import argparse
import csv
import sys
from decimal import Decimal, InvalidOperation
from pathlib import Path


def rank(rows, metric, maximize=False):
    reader = csv.DictReader(rows, strict=True)
    fields = reader.fieldnames or []
    if metric == "run_id" or fields.count(metric) != 1 or fields.count("run_id") != 1:
        raise ValueError("expected unique run_id and metric columns")
    runs = []
    seen = set()
    for row in reader:
        label = (row.get("run_id") or "").strip()
        if not label or label in seen or None in row or None in row.values():
            raise ValueError(f"line {reader.line_num}: invalid row or duplicate run_id")
        try:
            value = Decimal(row[metric])
        except InvalidOperation:
            raise ValueError(f"line {reader.line_num}: invalid metric") from None
        if not value.is_finite():
            raise ValueError(f"line {reader.line_num}: metric must be finite")
        seen.add(label)
        runs.append((label, value))
    return sorted(runs, key=lambda item: item[1], reverse=maximize)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("csv_file", type=Path)
    parser.add_argument("metric")
    parser.add_argument("--maximize", action="store_true")
    args = parser.parse_args()
    try:
        with args.csv_file.open(encoding="utf-8-sig", newline="") as source:
            results = rank(source, args.metric, args.maximize)
    except (OSError, ValueError, csv.Error) as error:
        parser.error(str(error))
    writer = csv.writer(sys.stdout)
    writer.writerow(["run_id", args.metric])
    writer.writerows(results)


if __name__ == "__main__":
    main()
