import sqlite3
import pandas as pd

DATABASE = "nifty100.db"

conn = sqlite3.connect(DATABASE)

tables = [
    "companies",
    "analysis",
    "balancesheet",
    "cashflow",
    "documents",
    "financial_ratios",
    "market_cap",
    "peer_groups",
    "profitandloss",
    "prosandcons",
    "sectors",
    "stock_prices"
]

results = []

for table in tables:

    query = f"""
    SELECT COUNT(*) - COUNT(DISTINCT id)
    FROM {table}
    """

    duplicates = pd.read_sql(query, conn).iloc[0, 0]

    results.append({
        "Rule": "DQ-01",
        "Table": table,
        "Duplicate IDs": duplicates,
        "Status": "PASS" if duplicates == 0 else "FAIL"
    })

result_df = pd.DataFrame(results)

print("\n========== DQ-01 Primary Key Validation ==========\n")
print(result_df)

result_df.to_csv(
    "output/dq01_pk_validation.csv",
    index=False
)

print("\n✅ dq01_pk_validation.csv created.")

conn.close()