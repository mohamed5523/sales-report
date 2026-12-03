"""SalesClean: read the monthly sales CSV, clean it and write a verified report."""

import csv
from pathlib import Path

from cleaning import clean_row

BASE_DIR = Path(__file__).resolve().parent
DATA_FILE = BASE_DIR / "data" / "sales_transactions.csv"


def load_rows(path):
    """Read the CSV file and return a list of raw row dictionaries."""
    with open(path, encoding="utf-8", newline="") as file:
        return list(csv.DictReader(file))


def main():
    """Run the SalesClean pipeline."""
    if not DATA_FILE.exists():
        print(f"Data file not found: {DATA_FILE}")
        return

    rows = load_rows(DATA_FILE)
    cleaned_rows = [clean_row(row) for row in rows]
    print(f"Rows read: {len(rows)}")


if __name__ == "__main__":
    main()
