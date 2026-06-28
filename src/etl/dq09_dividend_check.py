import sqlite3
import pandas as pd
import os

DATABASE = "nifty100.db"

conn = sqlite3.connect(DATABASE)

query = """
SELECT
    company_id,
    year,
    dividend_payout
FROM profitandloss
WHERE dividend_payout > 100
   OR dividend_payout < 0
"""

df = pd.read_sql(query, conn)

if not os.path.exists("output"):
    os.makedirs("output")

df.to_csv(
    "output/dq09_dividend_failures.csv",
    index=False
)

print("\n========== DQ-09 Dividend Validation ==========\n")
print(f"Failed Rows: {len(df)}")

if len(df) > 0:
    print(df.head(20))
else:
    print("No failures found.")

print("\n✅ dq09_dividend_failures.csv created.")

conn.close()