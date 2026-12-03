# SalesClean Report Generator

SalesClean is a small command-line tool in pure Python (standard library only: csv, json and pathlib). It reads the messy monthly sales CSV of a small electronics shop, cleans every row, rejects invalid rows with a clear reason instead of crashing, and writes a short revenue report, a rejected-rows file and a clean JSON file. Every figure is checked against a hand calculation. I built it following AMIT's SalesClean guided project.

All names and data are synthetic, there are no real customers. The data file is the course dataset `c1-t2-course-datasets` (transactions T1001 to T1014), used unchanged.

## How to run

From the `sales-report` folder:

```
python main.py
```

It also works from the parent folder with `python sales-report/main.py`, because the paths are built from the location of main.py. On macOS or Linux use `python3` if `python` is not found.

To check every figure against the answer key:

```
python checks.py
```

Every line should end with True.

## Project structure

```
sales-report/
  main.py          loads the CSV, runs the pipeline and writes the output files
  cleaning.py      clean_row: strips spaces, fixes capital letters and the price text
  validation.py    validate_row: converts the numbers and applies the business rules
  reporting.py     pure functions that calculate the summary figures
  checks.py        compares every figure with the hand-calculated answer key
  data/
    sales_transactions.csv    raw input, never changed by the program
  output/
    report.txt
    rejected_rows.csv
    clean_transactions.json
```

## Validation rules

Each row is cleaned first: text is stripped, customer_name and city are title-cased, status is lower-cased and the word EGP is removed from unit_price. Then validate_row checks, in this order:

1. quantity must be a whole number (the word `two` is rejected)
2. unit_price must be a number
3. customer_name must not be empty
4. quantity must be greater than 0
5. unit_price must be greater than 0
6. status must be one of paid, pending, refunded or cancelled
7. transaction_id must not repeat an ID that was already accepted

The first rule that fails rejects the row, and the row number, ID and reason go to `output/rejected_rows.csv`.

## Key figures

| Figure | Value |
|---|---|
| Rows read | 15 |
| Valid rows | 9 |
| Rejected rows | 6 (rows 5, 7, 11, 13, 14 and 15) |
| Paid orders | 7 |
| Paid revenue | 11921.50 EGP |
| Average paid order | 1703.07 EGP |

Only paid rows count as revenue. The pending T1003 and the refunded T1009 are valid but earn nothing.

## Hand calculation of paid revenue

```
2 x 220.00 + 1 x 1850.00 + 3 x 650.50 + 2 x 975.00 + 5 x 120.00 + 2 x 1850.00 + 4 x 357.50
= 440.00 + 1850.00 + 1951.50 + 1950.00 + 600.00 + 3700.00 + 1430.00
= 11921.50
```

The city, month and product breakdowns in report.txt each add up to the same 11921.50.

## AI use

I used an AI assistant (Claude) while building this project and verified the results by running checks.py against the hand-calculated answer key.
