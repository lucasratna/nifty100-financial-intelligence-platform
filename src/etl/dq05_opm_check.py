import sqlite3
import pandas as pd

conn = sqlite3.connect("nifty100.db")

df = pd.read_sql("""
SELECT
company_id,
year,
sales,
operating_profit,
opm_percentage
FROM profitandloss
""", conn)

# Avoid division by zero
df = df[df["sales"] != 0]

df["calculated_opm"] = (
    df["operating_profit"] /
    df["sales"]
) * 100

df["difference"] = abs(
    df["calculated_opm"] -
    df["opm_percentage"]
)

failed = df[df["difference"] > 1]

print("\n========== DQ-05 ==========\n")
print("Failed Rows:", len(failed))
print(failed.head(20))

failed.to_csv(
    "output/dq05_opm_failures.csv",
    index=False
)

print("\n✅ dq05_opm_failures.csv created")

conn.close()