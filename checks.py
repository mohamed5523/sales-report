"""Self-checks: compare every SalesClean figure with the hand-calculated answer key.

The expected values are typed by hand from the answer key, never copied from
the program output, so a wrong rule or a wrong total prints False.
"""

from cleaning import clean_row
from main import DATA_FILE, load_rows, process_rows
import reporting


def show(label, condition):
    """Print one labelled check, for example 'Valid rows: True'."""
    print(f"{label}: {condition}")


def rounded(totals):
    """Return a copy of a dictionary with every value rounded to 2 decimals."""
    return {key: round(value, 2) for key, value in totals.items()}


def main():
    """Run the project functions on the supplied file and check each figure."""
    rows = load_rows(DATA_FILE)
    valid_rows, rejected_rows = process_rows([clean_row(row) for row in rows])

    show("Rows read", len(rows) == 15)
    show("Valid rows", len(valid_rows) == 9)
    show("Rejected rows", len(rejected_rows) == 6)
    show("Rejected row numbers", [record[0] for record in rejected_rows] == [5, 7, 11, 13, 14, 15])
    show("Paid orders", len(reporting.paid_rows(valid_rows)) == 7)

    # 440.00 + 1850.00 + 1951.50 + 1950.00 + 600.00 + 3700.00 + 1430.00 = 11921.50
    show("Paid revenue", round(reporting.paid_revenue(valid_rows), 2) == 11921.50)
    # 11921.50 / 7 = 1703.071... so 1703.07
    show("Average paid order", round(reporting.average_paid_order(valid_rows), 2) == 1703.07)
    # T1010 is 2 x 1850.00 = 3700.00, and Salma Nabil has only that order
    show("Largest paid order", reporting.largest_paid_order(valid_rows) == ("T1010", 3700.00))
    show("Top customer", reporting.top_customer(valid_rows) == ("Salma Nabil", 3700.00))
    show("Distinct customers", reporting.distinct_customers(valid_rows) == 7)
    show("Status counts", reporting.counts_by_status(valid_rows) == {"paid": 7, "pending": 1, "refunded": 1})

    expected_city = {"Alexandria": 5651.50, "Cairo": 3820.00, "Giza": 2450.00}
    expected_month = {"2025-01": 4241.50, "2025-02": 6250.00, "2025-03": 1430.00}
    expected_product = {
        "Headphones": 5550.00,
        "Keyboard": 1950.00,
        "Phone Case": 1430.00,
        "Power Bank": 1951.50,
        "USB-C Cable": 600.00,
        "Wireless Mouse": 440.00,
    }
    show("Revenue by city", rounded(reporting.revenue_by_key(valid_rows, "city")) == expected_city)
    show("Revenue by month", rounded(reporting.revenue_by_key(valid_rows, "month")) == expected_month)
    show("Revenue by product", rounded(reporting.revenue_by_key(valid_rows, "product")) == expected_product)

    # each breakdown must add up to the same paid revenue
    for field in ["city", "month", "product"]:
        total = sum(reporting.revenue_by_key(valid_rows, field).values())
        show(f"Breakdown by {field} adds up", round(total, 2) == 11921.50)


if __name__ == "__main__":
    main()
