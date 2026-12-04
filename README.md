# Private Markets Position Reconciliation Toolkit

A small, beginner-friendly Python project that compares two portfolio position files and identifies differences. It is intended as an educational starter tool for private-equity/private-credit fund operations workflows.

## What it does

- Matches investments using a unique `investment_id`.
- Flags investments missing from either file.
- Flags unit differences and market-value differences above a configurable tolerance.
- Creates a CSV report that can be opened in Excel.
- Uses Python's standard library; no third-party packages are required.

## Requirements

- Python 3.9 or later

## Input format

Both input CSV files must contain these columns:

| Column | Meaning |
|---|---|
| `investment_id` | Unique identifier used to match positions |
| `investment_name` | Investment display name |
| `units` | Units/quantity held |
| `market_value` | Market value in the same currency and valuation basis |

Use consistent currency, units and valuation dates in both files.

## Run the sample

From the project folder, run:

```bash
python reconcile.py sample_data/source_positions.csv sample_data/comparison_positions.csv
```

The program creates `reconciliation_breaks.csv` in the current folder.

To change the market-value tolerance:

```bash
python reconcile.py sample_data/source_positions.csv sample_data/comparison_positions.csv --tolerance 1.00
```

To choose a different report location:

```bash
python reconcile.py sample_data/source_positions.csv sample_data/comparison_positions.csv --output output/breaks.csv
```

## Important limitations

This is a basic demonstration, not a production fund-accounting control. It does not validate NAV, ownership, FX rates, accrued income, fees, corporate actions, valuation methodology or accounting policy. It assumes both files are already aligned to the same date, currency and measurement basis. Review every reported break before taking action.

Do not upload confidential employer, fund, investor or portfolio data to a public repository. Use synthetic or properly anonymised data only.

## Planned improvements

- Add currency and valuation-date checks.
- Add configurable matching tolerances for units and values.
- Create an Excel-friendly summary of breaks.
- Add automated tests and sample test cases.
- Support additional portfolio fields such as cost, unrealised gain/loss and accrued interest.

## Author

Created as a learning project by a fund-accounting professional exploring practical automation for private markets operations.
