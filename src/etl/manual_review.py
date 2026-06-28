import sqlite3
import pandas as pd
import os

DB_PATH = "nifty100.db"
RAW_FOLDER = "data/raw"
OUTPUT_FOLDER = "output"

companies_to_check = [
    "ABB",
    "TCS",
    "HDFCBANK",
    "RELIANCE",
    "INFY"
]

conn = sqlite3.connect(DB_PATH)

tables = [
    "profitandloss",
    "balancesheet",
    "cashflow",
    "financial_ratios",
    "stock_prices"
]

results = []

for table in tables:

    excel_file = os.path.join(RAW_FOLDER, f"{table}.xlsx")

    if not os.path.exists(excel_file):
        continue

    # Load Excel
    if table in [
        "financial_ratios",
        "market_cap",
        "peer_groups",
        "sectors",
        "stock_prices"
    ]:
        excel_df = pd.read_excel(excel_file)
    else:
        excel_df = pd.read_excel(excel_file, header=1)

    db_df = pd.read_sql(f"SELECT * FROM {table}", conn)

    for company in companies_to_check:

        excel_rows = len(excel_df[excel_df["company_id"] == company])
        db_rows = len(db_df[db_df["company_id"] == company])

        results.append({
            "Table": table,
            "Company": company,
            "Excel Rows": excel_rows,
            "Database Rows": db_rows,
            "Status": "PASS" if excel_rows == db_rows else "FAIL"
        })

result = pd.DataFrame(results)

os.makedirs(OUTPUT_FOLDER, exist_ok=True)

result.to_csv(
    os.path.join(OUTPUT_FOLDER, "manual_review.csv"),
    index=False
)

print(result)

conn.close()

print("\n✅ Manual Review Completed.")