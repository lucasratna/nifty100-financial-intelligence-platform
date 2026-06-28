import sqlite3
import pandas as pd

conn = sqlite3.connect("nifty100.db")

df = pd.read_sql("""
SELECT *
FROM financial_ratios
WHERE company_id='ABB'
AND year='Mar 2014'
""", conn)

print(df)

conn.close()