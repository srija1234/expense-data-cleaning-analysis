"""
Expense Data Cleaning and Exploratory Data Analysis
Run: python expense_analysis.py
Input: data/expenses.csv
Outputs: outputs/cleaned_expenses.csv, outputs/category_totals.csv,
         outputs/analysis_summary.txt, outputs/category_expenses.png
"""

from pathlib import Path
import pandas as pd
import matplotlib.pyplot as plt

BASE_DIR = Path(__file__).resolve().parent
INPUT_FILE = BASE_DIR / "data" / "expenses.csv"
OUTPUT_DIR = BASE_DIR / "outputs"


def main():
    OUTPUT_DIR.mkdir(exist_ok=True)

    if not INPUT_FILE.exists():
        raise FileNotFoundError(
            f"Input file not found: {INPUT_FILE}\n"
            "Make sure data/expenses.csv exists."
        )

    # Load source data
    df = pd.read_csv(INPUT_FILE)
    original_rows = len(df)

    # Standardize text fields
    for column in ["Description", "Category", "Payment_Method"]:
        df[column] = df[column].astype("string").str.strip()

    # Parse dates and amounts; invalid values become missing
    df["Date"] = pd.to_datetime(df["Date"], errors="coerce")
    df["Amount"] = pd.to_numeric(df["Amount"], errors="coerce")

    # Remove exact duplicate rows
    duplicate_count = int(df.duplicated().sum())
    df = df.drop_duplicates()

    # Remove rows missing essential fields
    before_missing = len(df)
    df = df.dropna(subset=["Date", "Category", "Amount"])
    removed_missing = before_missing - len(df)

    # Remove invalid / non-positive expenses
    before_amount = len(df)
    df = df[df["Amount"] > 0].copy()
    removed_nonpositive = before_amount - len(df)

    # Fill blank descriptions and payment methods with clear labels
    df["Description"] = df["Description"].fillna("Not specified")
    df["Payment_Method"] = df["Payment_Method"].fillna("Not specified")

    # Save cleaned dataset
    df = df.sort_values("Date")
    cleaned_path = OUTPUT_DIR / "cleaned_expenses.csv"
    df.to_csv(cleaned_path, index=False, date_format="%Y-%m-%d")

    # Summarize expenses by category
    category_totals = (
        df.groupby("Category", as_index=False)["Amount"]
        .sum()
        .sort_values("Amount", ascending=False)
    )
    category_totals["Amount"] = category_totals["Amount"].round(2)
    totals_path = OUTPUT_DIR / "category_totals.csv"
    category_totals.to_csv(totals_path, index=False)

    # Create a chart
    plt.figure(figsize=(9, 5))
    plt.bar(category_totals["Category"], category_totals["Amount"])
    plt.title("Total Expenses by Category")
    plt.xlabel("Category")
    plt.ylabel("Total Amount (INR)")
    plt.xticks(rotation=35, ha="right")
    plt.tight_layout()
    chart_path = OUTPUT_DIR / "category_expenses.png"
    plt.savefig(chart_path, dpi=150)
    plt.close()

    # Write a readable summary
    total_spending = df["Amount"].sum()
    average_expense = df["Amount"].mean()
    highest_category = category_totals.iloc[0]

    summary = [
        "EXPENSE DATA CLEANING AND EXPLORATORY DATA ANALYSIS",
        "=" * 55,
        f"Rows in original dataset: {original_rows}",
        f"Exact duplicate rows removed: {duplicate_count}",
        f"Rows removed for missing date/category/amount: {removed_missing}",
        f"Rows removed for zero or negative amounts: {removed_nonpositive}",
        f"Rows in cleaned dataset: {len(df)}",
        "",
        f"Total spending: INR {total_spending:.2f}",
        f"Average expense: INR {average_expense:.2f}",
        f"Highest spending category: {highest_category['Category']} "
        f"(INR {highest_category['Amount']:.2f})",
        "",
        "Category totals:",
        category_totals.to_string(index=False),
        "",
        "Output files saved in the outputs folder."
    ]
    summary_path = OUTPUT_DIR / "analysis_summary.txt"
    summary_path.write_text("\n".join(summary), encoding="utf-8")

    print("Analysis completed successfully!")
    print(f"Original rows: {original_rows}")
    print(f"Cleaned rows: {len(df)}")
    print(f"Total spending: INR {total_spending:.2f}")
    print("\nCreated files:")
    print(f"- {cleaned_path.relative_to(BASE_DIR)}")
    print(f"- {totals_path.relative_to(BASE_DIR)}")
    print(f"- {summary_path.relative_to(BASE_DIR)}")
    print(f"- {chart_path.relative_to(BASE_DIR)}")


if __name__ == "__main__":
    main()
