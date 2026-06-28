import sqlite3
import pandas as pd

DATABASE = "nifty100.db"

conn = sqlite3.connect(DATABASE)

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
        SELECT id
        FROM companies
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

print("\n========== DQ-03 Foreign Key Validation ==========\n")
print(failure_df)

failure_df.to_csv(
    "output/dq03_fk_validation.csv",
    index=False
)

print("\n✅ dq03_fk_validation.csv created.")

conn.close()