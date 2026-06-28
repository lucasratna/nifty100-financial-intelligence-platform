import sqlite3
import pandas as pd
import os

DATABASE = "nifty100.db"

conn = sqlite3.connect(DATABASE)

checks = [

    ("profitandloss", "sales", "sales < 0"),

    ("balancesheet", "total_assets", "total_assets < 0"),

    ("balancesheet", "total_liabilities", "total_liabilities < 0"),

    ("stock_prices", "close_price", "close_price <= 0"),

    ("stock_prices", "volume", "volume < 0"),

]

results = []

for table, column, condition in checks:

    query = f"""
    SELECT *
    FROM {table}
    WHERE {condition}
    """

    df = pd.read_sql(query, conn)

    results.append({

        "Rule": "DQ-14",

        "Table": table,

        "Column": column,

        "Failed Rows": len(df),

        "Status": "PASS" if len(df) == 0 else "FAIL"

    })

pd.DataFrame(results).to_csv(
    "output/dq14_numeric_ranges.csv",
    index=False
)

print(pd.DataFrame(results))

conn.close()