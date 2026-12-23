# Expense Data Cleaning and Exploratory Data Analysis

## Project overview
This beginner-friendly Python project cleans a sample expense dataset, removes duplicate and invalid records, summarizes spending by category, and creates a chart.

## Tools used
- Python
- Pandas
- Matplotlib

## Folder structure
```text
Expense_Data_Cleaning_Project/
├── data/
│   └── expenses.csv
├── outputs/
│   └── (generated files appear here after running)
├── expense_analysis.py
├── requirements.txt
└── README.md
```

## Requirements
- Python 3.10 or newer
- Visual Studio Code (recommended)

## Run in VS Code (Windows)

1. Extract the ZIP file.
2. Open VS Code.
3. Select **File > Open Folder** and choose `Expense_Data_Cleaning_Project`.
4. Open **Terminal > New Terminal**.
5. Check Python:
   ```powershell
   python --version
   ```
6. Install libraries:
   ```powershell
   python -m pip install -r requirements.txt
   ```
7. Run the project:
   ```powershell
   python expense_analysis.py
   ```
8. Open the `outputs` folder to see the generated results.

If `python` is not recognized, try `py` instead:
```powershell
py -m pip install -r requirements.txt
py expense_analysis.py
```

## What the script does
1. Reads `data/expenses.csv`.
2. Standardizes text fields and converts dates and amounts to suitable data types.
3. Removes exact duplicate rows.
4. Removes rows with missing essential values and zero/negative expense amounts.
5. Saves the cleaned data.
6. Calculates total expenses by category.
7. Creates a bar chart and a text summary.

## Output files
- `outputs/cleaned_expenses.csv` – cleaned expense records.
- `outputs/category_totals.csv` – total amount spent in each category.
- `outputs/category_expenses.png` – category-wise expense chart.
- `outputs/analysis_summary.txt` – summary of cleaning and analysis.

## Dataset note
The included data is sample data created for learning and demonstration. It is not real personal financial information. You can replace it with your own properly formatted dataset, keeping the same column names.

## GitHub upload
Create a new public repository named `expense-data-cleaning-analysis`. Upload the project files and folders, but do not upload Python cache files such as `__pycache__` or `.pyc` files.
