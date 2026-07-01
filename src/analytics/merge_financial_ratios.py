import sqlite3
import pandas as pd

# ==========================================
# Connect Database
# ==========================================

conn = sqlite3.connect("nifty100.db")

# ==========================================
# Read Tables
# ==========================================

ratios = pd.read_sql("SELECT * FROM financial_ratios", conn)
cagr = pd.read_sql("SELECT * FROM financial_cagr", conn)
cashflow = pd.read_sql("SELECT * FROM cashflow_kpis", conn)

# ==========================================
# Merge Tables
# ==========================================

final_df = ratios.merge(
    cagr,
    on=["company_id", "year"],
    how="left"
)

final_df = final_df.merge(
    cashflow,
    on=["company_id", "year"],
    how="left"
)

# Remove duplicate columns if any
final_df = final_df.loc[:, ~final_df.columns.duplicated()]

# ==========================================
# Save Final Table
# ==========================================

final_df.to_sql(
    "financial_ratios_final",
    conn,
    if_exists="replace",
    index=False,
)

# ==========================================
# Verification
# ==========================================

rows = pd.read_sql(
    "SELECT COUNT(*) AS total_rows FROM financial_ratios_final",
    conn
)

print("\n====================================")
print(" Financial Ratios Final Created")
print("====================================\n")

print(rows)

print("\nTotal Columns:", len(final_df.columns))

print("\nFirst 10 Rows:\n")
print(final_df.head(10))

conn.close()

print("\n✅ financial_ratios_final created successfully.")