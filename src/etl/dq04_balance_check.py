import sqlite3
import pandas as pd

conn = sqlite3.connect("nifty100.db")

df = pd.read_sql("""
SELECT
company_id,
year,
total_assets,
total_liabilities
FROM balancesheet
""", conn)

df["difference"] = abs(df["total_assets"] - df["total_liabilities"])

df["difference_pct"] = (
    df["difference"] / df["total_assets"] * 100
)

failed = df[df["difference_pct"] > 1]

print("\n========== DQ-04 ==========\n")

print("Failed Rows:", len(failed))

print(failed.head(20))

failed.to_csv(
    "output/dq04_balance_failures.csv",
    index=False
)

print("\n✅ dq04_balance_failures.csv created")

conn.close()