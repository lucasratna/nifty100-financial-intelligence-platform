import sqlite3
import pandas as pd

conn = sqlite3.connect("nifty100.db")

query = """
SELECT company_id,
       year,
       COUNT(*) AS c
FROM financial_ratios_final
GROUP BY company_id, year
HAVING COUNT(*) > 1
"""

df = pd.read_sql(query, conn)

conn.close()

print(df.head(30))
print("\nTotal duplicate groups:", len(df))