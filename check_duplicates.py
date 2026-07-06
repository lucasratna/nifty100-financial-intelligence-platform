import sqlite3
import pandas as pd

conn = sqlite3.connect("nifty100.db")

query = """
SELECT *
FROM financial_ratios_final
WHERE company_id = 'ADANIPORTS'
AND year = 'Mar 2024'
"""

df = pd.read_sql(query, conn)

conn.close()

print("=" * 60)
print(df)
print("=" * 60)
print("Shape:", df.shape)