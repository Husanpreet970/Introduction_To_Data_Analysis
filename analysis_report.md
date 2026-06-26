# Sales Data Analysis — Project Report

## 1. Project Overview

This project analyzes a sample sales dataset (`sales_data.csv`) using Python
and the pandas library. The goal is to practice core data analysis skills —
loading data, exploring it, cleaning it, and calculating useful business
metrics — and to present the results as a clear, readable report.

**Objectives:**
- Load real-world style data from a CSV file
- Explore the structure of the dataset (rows, columns, data types)
- Detect and handle missing values / duplicates
- Calculate at least three meaningful sales metrics
- Generate a clean, formatted console report

## 2. Setup & Installation Instructions

**Requirements:** Python 3.8+ and pip

1. Clone or download this repository.
2. (Optional but recommended) Create a virtual environment:
   ```bash
   python -m venv venv
   source venv/bin/activate   # On Windows: venv\Scripts\activate
   ```
3. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
4. Make sure `sales_data.csv` is in the same folder as `sales_analysis.py`.
5. Run the script:
   ```bash
   python sales_analysis.py
   ```

## 3. Code Structure

```
sales-analysis/
├── sales_analysis.py     # Main analysis script
├── sales_data.csv        # Sample sales dataset
├── requirements.txt      # Python dependencies
└── analysis_report.md    # This documentation file
```

The script (`sales_analysis.py`) is organized into small, single-purpose
functions, each handling one step of the analysis pipeline:

| Function | Purpose |
|---|---|
| `load_data()` | Reads the CSV file into a pandas DataFrame |
| `explore_data()` | Prints shape, column names, data types, and a preview of the data |
| `clean_data()` | Detects missing values and duplicates, and handles them |
| `analyze_data()` | Calculates the sales metrics and returns them in a dictionary |
| `print_report()` | Formats and prints the final report |
| `main()` | Runs all the steps above in order |

## 4. How the Technical Requirements Were Met

- **Use pandas to load and analyze data** — `pd.read_csv()` loads the file;
  `groupby()`, `sum()`, `mean()`, `max()`, and `min()` are used for analysis.
- **Handle missing values appropriately** — `clean_data()` checks every
  column with `isnull().sum()`. Numeric columns with missing values are
  filled with the column average; text columns are filled with `"Unknown"`.
  Duplicate rows are also detected and removed with `drop_duplicates()`.
- **Calculate at least 3 metrics** — five metrics are calculated:
  1. Total revenue
  2. Best-selling product (by revenue)
  3. Average sale value
  4. Highest and lowest single sale
  5. Top-performing region (by revenue)
- **Clean, formatted report** — `print_report()` outputs a labeled, currency
  -formatted summary with a header/footer separator and a per-product
  revenue breakdown.
- **Comments explaining each step** — the script includes a docstring at the
  top and inline comments throughout explaining what each block of code does.

## 5. Findings

Based on the sample dataset (100 sales records, January–April 2024):

| Metric | Value |
|---|---|
| Total Revenue | ₹12,365,048.00 |
| Average Sale Value | ₹123,650.48 |
| Highest Single Sale | ₹373,932.00 |
| Lowest Single Sale | ₹6,540.00 |
| Best-Selling Product | **Laptop** (₹3,889,210.00) |
| Top Region | **North** (₹3,983,635.00) |

**Revenue by product:**

| Product | Revenue |
|---|---|
| Laptop | ₹3,889,210.00 |
| Tablet | ₹2,884,340.00 |
| Phone | ₹2,859,394.00 |
| Headphones | ₹1,384,033.00 |
| Monitor | ₹1,348,071.00 |

**Insights:**
- Laptops generated the most revenue overall, despite not necessarily having
  the most individual transactions — driven by a higher average price per
  unit.
- The North region outperformed all others in total revenue.
- This particular dataset had no missing values or duplicate rows, so the
  cleaning step ran but did not need to alter any data. The cleaning logic
  is still included so the script works correctly on messier real-world data.

## 6. Testing / Validation Notes

The script was run end-to-end against the sample `sales_data.csv`
(100 rows, 7 columns) and produced consistent results across the dataset
overview, cleaning summary, and final report sections. The dataset was
manually checked against the script's own missing-value count (0) and
duplicate-row count (0) to confirm the cleaning logic correctly identifies
when no action is needed.

## 7. Screenshots

> Add a screenshot of your terminal output here after running
> `python sales_analysis.py`, showing the full report (dataset overview,
> cleaning summary, and final formatted report).
