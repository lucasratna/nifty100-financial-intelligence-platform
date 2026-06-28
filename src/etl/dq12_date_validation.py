import sqlite3
import pandas as pd
import os

DATABASE = "nifty100.db"

conn = sqlite3.connect(DATABASE)

df = pd.read_sql(
    """
    SELECT company_id, date
    FROM stock_prices
    """,
    conn
)

# Convert to datetime
dates = pd.to_datetime(df["date"], errors="coerce")

failed = df[dates.isna()]

os.makedirs("output", exist_ok=True)

failed.to_csv(
    "output/dq12_invalid_dates.csv",
    index=False
)

print("\n========== DQ-12 Date Validation ==========\n")

print("Failed Rows:", len(failed))

if len(failed):
    print(failed.head(20))
else:
    print("No invalid dates found.")

print("\n✅ dq12_invalid_dates.csv created.")

conn.close()