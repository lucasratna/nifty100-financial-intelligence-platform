import sqlite3
import pandas as pd
import os

DATABASE = "nifty100.db"

conn = sqlite3.connect(DATABASE)

query = """
SELECT
    company_id,
    year,
    net_profit,
    eps
FROM profitandloss
"""

df = pd.read_sql(query, conn)

# -----------------------------
# DQ-10 Validation
# -----------------------------

failures = df[
    (
        (df["net_profit"] > 0) & (df["eps"] < 0)
    )
    |
    (
        (df["net_profit"] < 0) & (df["eps"] > 0)
    )
]

os.makedirs("output", exist_ok=True)

failures.to_csv(
    "output/dq10_eps_sign_failures.csv",
    index=False
)

print("\n========== DQ-10 EPS Sign Validation ==========\n")

print("Failed Rows:", len(failures))

if len(failures):

    print(failures.head(20))

else:

    print("No failures found.")

print("\n✅ dq10_eps_sign_failures.csv created.")

conn.close()