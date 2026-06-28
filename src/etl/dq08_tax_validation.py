import sqlite3
import pandas as pd

conn = sqlite3.connect("nifty100.db")

df = pd.read_sql("""
SELECT
company_id,
year,
tax_percentage
FROM profitandloss
""", conn)

# Tax percentage should be between 0 and 100
failed = df[
    (df["tax_percentage"] < 0) |
    (df["tax_percentage"] > 100)
]

print("\n========== DQ-08 ==========\n")

print("Failed Rows:", len(failed))

print(failed.head(20))

failed.to_csv(
    "output/dq08_tax_failures.csv",
    index=False
)

print("\n✅ dq08_tax_failures.csv created")

conn.close()