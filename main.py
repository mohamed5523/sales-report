"""SalesClean: read the monthly sales CSV, clean it and write a verified report."""

import csv
from pathlib import Path

from cleaning import clean_row
from validation import validate_row

BASE_DIR = Path(__file__).resolve().parent
DATA_FILE = BASE_DIR / "data" / "sales_transactions.csv"


def load_rows(path):
    """Read the CSV file and return a list of raw row dictionaries."""
    with open(path, encoding="utf-8", newline="") as file:
        return list(csv.DictReader(file))


def process_rows(cleaned_rows):
    """Split the cleaned rows into valid rows and rejected records."""
    valid_rows = []
    rejected_rows = []
    seen_ids = set()

    for row_number, row in enumerate(cleaned_rows, start=1):
        try:
            valid_row = validate_row(row, seen_ids)
        except ValueError as error:
            rejected_rows.append((row_number, row["transaction_id"], str(error)))
        else:
            valid_rows.append(valid_row)
            # add the ID only after the row passed, so a rejected row cannot block a later one
            seen_ids.add(row["transaction_id"])

    return valid_rows, rejected_rows


def main():
    """Run the SalesClean pipeline."""
    if not DATA_FILE.exists():
        print(f"Data file not found: {DATA_FILE}")
        return

    rows = load_rows(DATA_FILE)
    cleaned_rows = [clean_row(row) for row in rows]
    valid_rows, rejected_rows = process_rows(cleaned_rows)

    print(f"Rows read: {len(rows)}")
    print(f"Valid rows: {len(valid_rows)}")
    print(f"Rejected rows: {len(rejected_rows)}")
    for row_number, transaction_id, reason in rejected_rows:
        print(f"  row {row_number} {transaction_id}: {reason}")


if __name__ == "__main__":
    main()
