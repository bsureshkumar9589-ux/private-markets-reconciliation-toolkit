#!/usr/bin/env python3
"""Compare two private-markets portfolio position files and report reconciliation breaks."""

import argparse
import csv
from decimal import Decimal, InvalidOperation
from pathlib import Path

REQUIRED = {"investment_id", "investment_name", "units", "market_value"}

def load_positions(path):
    positions = {}
    with open(path, newline="", encoding="utf-8-sig") as f:
        reader = csv.DictReader(f)
        missing = REQUIRED - set(reader.fieldnames or [])
        if missing:
            raise ValueError(f"{path}: missing columns: {', '.join(sorted(missing))}")
        for line_no, row in enumerate(reader, start=2):
            key = row["investment_id"].strip()
            if not key:
                raise ValueError(f"{path}:{line_no}: investment_id cannot be blank")
            if key in positions:
                raise ValueError(f"{path}:{line_no}: duplicate investment_id '{key}'")
            try:
                positions[key] = {
                    "investment_name": row["investment_name"].strip(),
                    "units": Decimal(row["units"]),
                    "market_value": Decimal(row["market_value"]),
                }
            except InvalidOperation:
                raise ValueError(f"{path}:{line_no}: units and market_value must be numeric")
    return positions

def main():
    parser = argparse.ArgumentParser(
        description="Reconcile two portfolio position CSVs using investment_id."
    )
    parser.add_argument("source_file", help="First/source position CSV")
    parser.add_argument("comparison_file", help="Second/comparison position CSV")
    parser.add_argument("--tolerance", default="0.01",
                        help="Absolute market-value tolerance (default: 0.01)")
    parser.add_argument("--output", default="reconciliation_breaks.csv",
                        help="Output CSV path")
    args = parser.parse_args()

    tolerance = Decimal(args.tolerance)
    if tolerance < 0:
        parser.error("--tolerance must be zero or greater")

    source = load_positions(args.source_file)
    comparison = load_positions(args.comparison_file)
    all_ids = sorted(set(source) | set(comparison))
    breaks = []

    for investment_id in all_ids:
        a = source.get(investment_id)
        b = comparison.get(investment_id)

        if a is None:
            breaks.append([investment_id, b["investment_name"], "Missing from source",
                           "", str(b["units"]), "", str(b["market_value"])])
            continue
        if b is None:
            breaks.append([investment_id, a["investment_name"], "Missing from comparison",
                           str(a["units"]), "", str(a["market_value"]), ""])
            continue

        unit_diff = a["units"] - b["units"]
        value_diff = a["market_value"] - b["market_value"]
        if abs(unit_diff) > Decimal("0") or abs(value_diff) > tolerance:
            breaks.append([investment_id, a["investment_name"], "Value/units mismatch",
                           str(a["units"]), str(b["units"]),
                           str(a["market_value"]), str(b["market_value"])])

    output = Path(args.output)
    with output.open("w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerow([
            "investment_id", "investment_name", "break_type",
            "source_units", "comparison_units",
            "source_market_value", "comparison_market_value"
        ])
        writer.writerows(breaks)

    print(f"Reconciliation complete: {len(breaks)} break(s) found.")
    print(f"Report saved to: {output.resolve()}")

if __name__ == "__main__":
    main()
