import sqlite3
import pandas as pd

conn = sqlite3.connect("nifty100.db")

try:
    df = pd.read_sql(
        "SELECT * FROM financial_ratios_final LIMIT 10",
        conn
    )

    print("\n====================================")
    print("financial_ratios_final")
    print("====================================\n")

    print(df)

    rows = pd.read_sql(
        "SELECT COUNT(*) AS total_rows FROM financial_ratios_final",
        conn
    )

    print("\nRow Count:\n")
    print(rows)

except Exception as e:
    print("\nError:", e)

conn.close()