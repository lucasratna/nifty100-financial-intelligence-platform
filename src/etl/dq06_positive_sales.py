import sqlite3
import pandas as pd

conn = sqlite3.connect("nifty100.db")

df = pd.read_sql("""
SELECT
company_id,
year,
sales
FROM profitandloss
""", conn)

# Sales should be greater than 0
failed = df[df["sales"] <= 0]

print("\n========== DQ-06 ==========\n")

print("Failed Rows:", len(failed))

print(failed.head(20))

failed.to_csv(
    "output/dq06_sales_failures.csv",
    index=False
)

print("\n✅ dq06_sales_failures.csv created")

conn.close()