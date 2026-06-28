import sqlite3
import pandas as pd
import os

DATABASE = "nifty100.db"

conn = sqlite3.connect(DATABASE)

# Load all company IDs (tickers) from companies table
companies = pd.read_sql(
    "SELECT id FROM companies",
    conn
)

tables = [
    "profitandloss",
    "balancesheet",
    "cashflow",
    "analysis",
    "financial_ratios",
    "market_cap",
    "documents",
    "prosandcons",
    "stock_prices",
    "peer_groups",
    "sectors"
]

results = []

for table in tables:

    # Get unique company IDs from each table
    df = pd.read_sql(
        f"SELECT DISTINCT company_id FROM {table}",
        conn
    )

    # Find companies missing from this table
    missing = companies[
        ~companies["id"].isin(df["company_id"])
    ]

    results.append({
        "Table": table,
        "Total Companies": len(companies),
        "Companies Present": len(df),
        "Missing Companies": len(missing),
        "Status": "PASS" if len(missing) == 0 else "FAIL"
    })

    if len(missing) > 0:
        print(f"\n========== {table.upper()} ==========")
        print(missing)

result_df = pd.DataFrame(results)

os.makedirs("output", exist_ok=True)

result_df.to_csv(
    "output/dq15_company_coverage.csv",
    index=False
)

print("\n========== DQ-15 Company Coverage ==========\n")
print(result_df)

print("\n✅ dq15_company_coverage.csv created.")

conn.close()