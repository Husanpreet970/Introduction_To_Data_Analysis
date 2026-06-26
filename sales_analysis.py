"""
Sales Data Analysis
--------------------
A simple, beginner-friendly script that loads sales data from a CSV file,
cleans it, calculates key metrics, and prints a formatted report.

Requirements covered:
1. Load data with pandas
2. Handle missing values
3. Calculate at least 3 metrics (total revenue, best-selling product,
   average sale value, and more)
4. Produce a clean, formatted report
"""

import pandas as pd


def load_data(filepath):
    """Load the CSV file into a pandas DataFrame."""
    df = pd.read_csv(filepath)
    print(f"✅ Data loaded successfully from '{filepath}'")
    return df


def explore_data(df):
    """Print basic information about the dataset."""
    print("\n--- Dataset Overview ---")
    print(f"Shape (rows, columns): {df.shape}")
    print(f"Columns: {list(df.columns)}")
    print("\nData types:")
    print(df.dtypes)
    print("\nFirst 5 rows:")
    print(df.head())


def clean_data(df):
    """Handle missing values and remove duplicate rows."""
    print("\n--- Cleaning Data ---")

    # Show how many missing values exist per column
    missing_before = df.isnull().sum()
    print("Missing values per column (before cleaning):")
    print(missing_before)

    # Fill missing numerical values with the column average,
    # and missing text values with 'Unknown'
    for col in df.columns:
        if df[col].isnull().sum() > 0:
            if pd.api.types.is_numeric_dtype(df[col]):
                df[col] = df[col].fillna(df[col].mean())
            else:
                df[col] = df[col].fillna("Unknown")

    # Remove exact duplicate rows, if any
    duplicates_found = df.duplicated().sum()
    df = df.drop_duplicates()
    print(f"\nDuplicate rows found and removed: {duplicates_found}")

    missing_after = df.isnull().sum().sum()
    print(f"Total missing values after cleaning: {missing_after}")

    return df


def analyze_data(df):
    """Calculate key sales metrics and return them as a dictionary."""
    print("\n--- Analyzing Sales ---")

    metrics = {}

    # Metric 1: Total revenue
    metrics["total_revenue"] = df["Total_Sales"].sum()

    # Metric 2: Best-selling product (by total revenue)
    revenue_by_product = df.groupby("Product")["Total_Sales"].sum().sort_values(ascending=False)
    metrics["best_selling_product"] = revenue_by_product.idxmax()
    metrics["best_selling_product_revenue"] = revenue_by_product.max()

    # Metric 3: Average sale value
    metrics["average_sale_value"] = df["Total_Sales"].mean()

    # Metric 4: Highest and lowest single sale
    metrics["highest_sale"] = df["Total_Sales"].max()
    metrics["lowest_sale"] = df["Total_Sales"].min()

    # Metric 5: Best-performing region (by total revenue)
    revenue_by_region = df.groupby("Region")["Total_Sales"].sum().sort_values(ascending=False)
    metrics["top_region"] = revenue_by_region.idxmax()
    metrics["top_region_revenue"] = revenue_by_region.max()

    # Extra detail: full revenue breakdown by product (useful for the report)
    metrics["revenue_by_product"] = revenue_by_product

    return metrics


def print_report(metrics):
    """Print a clean, formatted report to the console."""
    print("\n" + "=" * 45)
    print("           SALES ANALYSIS REPORT")
    print("=" * 45)

    print(f"💰 Total Revenue        : ₹{metrics['total_revenue']:,.2f}")
    print(f"📊 Average Sale Value   : ₹{metrics['average_sale_value']:,.2f}")
    print(f"⬆️  Highest Single Sale  : ₹{metrics['highest_sale']:,.2f}")
    print(f"⬇️  Lowest Single Sale   : ₹{metrics['lowest_sale']:,.2f}")
    print(f"🏆 Best-Selling Product : {metrics['best_selling_product']} "
          f"(₹{metrics['best_selling_product_revenue']:,.2f} in revenue)")
    print(f"🌍 Top Region           : {metrics['top_region']} "
          f"(₹{metrics['top_region_revenue']:,.2f} in revenue)")

    print("\nRevenue by Product:")
    for product, revenue in metrics["revenue_by_product"].items():
        print(f"  - {product:<12}: ₹{revenue:,.2f}")

    print("=" * 45)


def main():
    filepath = "sales_data.csv"

    df = load_data(filepath)
    explore_data(df)
    df = clean_data(df)
    metrics = analyze_data(df)
    print_report(metrics)


if __name__ == "__main__":
    main()
