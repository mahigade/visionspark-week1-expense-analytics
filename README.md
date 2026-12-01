
# VisionSpark Week 1 - Expense Analytics

## Project Description
This project analyzes a small fictional expense dataset using Python, Pandas, and Matplotlib.

## Dataset
- 12 original expense records.
- Three categories: Food, Travel, and Shopping.
- One missing amount.
- One accidental duplicate record.
- Two different transactions with the same amount.

## Data Cleaning
1. Identified missing values and duplicate records.
2. Removed the accidental duplicate.
3. Converted Amount into numeric values.
4. Replaced the missing amount with the median.

The median amount was ₹250. The imputed value is an estimate, not a verified accounting value.

## Analysis
Used Pandas groupby() to calculate category-wise expense totals.

- Food: ₹930
- Shopping: ₹2300
- Travel: ₹740

## Visualization
Created a labeled bar chart showing total expenses by category.

## Files
- expenses.csv: Original dataset.
- clean.csv: Cleaned dataset.
- expense_chart.png: Category-wise bar chart.
- expense_analysis.ipynb: Jupyter Notebook.
- expense_analysis.py: Standalone Python script.
- test_report.csv: Test results.

## How to Run
Install the required libraries:

pip install pandas matplotlib

Run the Python script:

python expense_analysis.py

## Testing
Tested normal data, an empty dataset, all-missing amounts, and an unexpected category.

## Limitation
Median imputation may not represent the actual missing expense. It can affect category totals.

## Controlled Variation
Tested an additional Entertainment category. The cleaning function preserved it successfully.
