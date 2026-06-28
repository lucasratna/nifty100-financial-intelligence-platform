import sqlite3
import pandas as pd
import os

DATABASE = "nifty100.db"

conn = sqlite3.connect(DATABASE)

checks = {
    "companies": [
        "company_name"
    ],

    "profitandloss": [
        "company_id",
        "year",
        "sales",
        "net_profit"
    ],

    "balancesheet": [
        "company_id",
        "year",
        "total_assets",
        "total_liabilities"
    ],

    "cashflow": [
        "company_id",
        "year",
        "net_cash_flow"
    ],

    "stock_prices": [
        "company_id",
        "date",
        "close_price"
    ]
}

results = []

for table, cols in checks.items():

    df = pd.read_sql(f"SELECT * FROM {table}", conn)

    for col in cols:

        missing = df[col].isna().sum()

        results.append({
            "Table": table,
            "Column": col,
            "Missing": missing,
            "Status": "PASS" if missing == 0 else "FAIL"
        })

result_df = pd.DataFrame(results)

os.makedirs("output", exist_ok=True)

result_df.to_csv(
    "output/dq13_missing_values.csv",
    index=False
)

print("\n========== DQ-13 Missing Values ==========\n")
print(result_df)

print("\n✅ dq13_missing_values.csv created.")

conn.close()