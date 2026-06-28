import sqlite3
import pandas as pd

DATABASE = "nifty100.db"

conn = sqlite3.connect(DATABASE)

tables = [
    "profitandloss",
    "balancesheet",
    "cashflow",
    "financial_ratios",
    "market_cap"
]

results = []

for table in tables:

    df = pd.read_sql(f"SELECT * FROM {table}", conn)

    duplicates = df.duplicated(
        subset=["company_id", "year"],
        keep=False
    ).sum()

    results.append({
        "Rule": "DQ-02",
        "Table": table,
        "Duplicate (company_id, year)": duplicates,
        "Status": "PASS" if duplicates == 0 else "FAIL"
    })

result_df = pd.DataFrame(results)

print("\n========== DQ-02 Duplicate Validation ==========\n")
print(result_df)

result_df.to_csv(
    "output/dq02_duplicate_validation.csv",
    index=False
)

print("\n✅ dq02_duplicate_validation.csv created.")

conn.close()