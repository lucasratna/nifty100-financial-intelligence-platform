import sqlite3
import pandas as pd

conn = sqlite3.connect("nifty100.db")

df = pd.read_sql("""
SELECT
company_id,
year,
operating_activity,
investing_activity,
financing_activity,
net_cash_flow
FROM cashflow
""", conn)

# Calculate expected net cash flow
df["calculated_net_cash"] = (
    df["operating_activity"] +
    df["investing_activity"] +
    df["financing_activity"]
)

# Difference
df["difference"] = abs(
    df["calculated_net_cash"] -
    df["net_cash_flow"]
)

# Allow small rounding difference
failed = df[df["difference"] > 1]

print("\n========== DQ-07 ==========\n")
print("Failed Rows:", len(failed))
print(failed.head(20))

failed.to_csv(
    "output/dq07_net_cash_failures.csv",
    index=False
)

print("\n✅ dq07_net_cash_failures.csv created")

conn.close()