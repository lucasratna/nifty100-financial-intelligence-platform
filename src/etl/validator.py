import sqlite3
import pandas as pd

conn = sqlite3.connect("nifty100.db")

tables = [
    "analysis",
    "balancesheet",
    "cashflow",
    "documents",
    "financial_ratios",
    "profitandloss",
    "prosandcons"
]

failures = []

for table in tables:

    query = f"""
    SELECT DISTINCT company_id
    FROM {table}
    WHERE company_id NOT IN (
        SELECT id FROM companies
    )
    """

    df = pd.read_sql(query, conn)

    for company in df["company_id"]:

        failures.append({
            "Rule": "DQ-03",
            "Table": table,
            "Company": company,
            "Issue": "Foreign Key Missing",
            "Severity": "CRITICAL"
        })

failure_df = pd.DataFrame(failures)

failure_df.to_csv(
    "output/validation_failures.csv",
    index=False
)

print(failure_df)

conn.close()

print("\n✅ validation_failures.csv created successfully.")