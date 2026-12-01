import pandas as pd
import matplotlib.pyplot as plt


def clean_expenses(frame):
    cleaned = frame.copy()

    if cleaned.empty:
        raise ValueError("Input dataset is empty")

    cleaned["Amount"] = pd.to_numeric(
        cleaned["Amount"], errors="coerce"
    )

    cleaned = cleaned.drop_duplicates()

    if cleaned["Amount"].isna().all():
        raise ValueError("All expense amounts are missing")

    median_amount = cleaned["Amount"].median()
    cleaned["Amount"] = cleaned["Amount"].fillna(median_amount)

    return cleaned


def analyze_expenses():
    # Read the original expense data
    raw_data = pd.read_csv("expenses.csv")

    # Clean the data
    cleaned_data = clean_expenses(raw_data)

    # Save cleaned data
    cleaned_data.to_csv("clean.csv", index=False)

    # Calculate category totals
    category_totals = cleaned_data.groupby("Category")["Amount"].sum()

    print("Category-wise Expense Totals:")
    print(category_totals)

    # Create and save the bar chart
    category_totals.plot(kind="bar")

    plt.title("Total Expenses by Category")
    plt.xlabel("Category")
    plt.ylabel("Amount (₹)")
    plt.xticks(rotation=0)
    plt.tight_layout()

    plt.savefig("expense_chart.png", dpi=300, bbox_inches="tight")
    plt.show()


if __name__ == "__main__":
    analyze_expenses()