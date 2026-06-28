import sqlite3
import pandas as pd
import os

DATABASE = "nifty100.db"

conn = sqlite3.connect(DATABASE)

query = """
SELECT
    company_id,
    year,
    annual_report
FROM documents
"""

df = pd.read_sql(query, conn)

# Keep only invalid URLs
failed = df[
    (~df["annual_report"].astype(str).str.startswith("http://")) &
    (~df["annual_report"].astype(str).str.startswith("https://"))
]

os.makedirs("output", exist_ok=True)

failed.to_csv(
    "output/dq11_url_failures.csv",
    index=False
)

print("\n========== DQ-11 URL Validation ==========\n")

print("Failed Rows:", len(failed))

if len(failed):
    print(failed.head(20))
else:
    print("No failures found.")

print("\n✅ dq11_url_failures.csv created.")

conn.close()