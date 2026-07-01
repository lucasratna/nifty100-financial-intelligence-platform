import sqlite3
import pandas as pd

from src.analytics.cashflow_kpis import (
    free_cash_flow,
    cfo_quality_score,
    capex_intensity,
    capex_label,
    fcf_conversion_rate,
    capital_allocation_pattern,
)

# ==========================================
# Connect Database
# ==========================================

conn = sqlite3.connect("nifty100.db")

cashflow = pd.read_sql(
    """
    SELECT *
    FROM cashflow
    """,
    conn,
)

profit = pd.read_sql(
    """
    SELECT
        company_id,
        year,
        sales,
        operating_profit,
        net_profit
    FROM profitandloss
    """,
    conn,
)

# Merge
df = cashflow.merge(
    profit,
    on=["company_id", "year"],
    how="left"
)

# ==========================================
# KPI Calculations
# ==========================================

df["free_cash_flow"] = df.apply(
    lambda x: free_cash_flow(
        x["operating_activity"],
        x["investing_activity"],
    ),
    axis=1,
)

df["cfo_quality"] = df.apply(
    lambda x: cfo_quality_score(
        x["operating_activity"],
        x["net_profit"],
    ),
    axis=1,
)

df["capex_intensity"] = df.apply(
    lambda x: capex_intensity(
        x["investing_activity"],
        x["sales"],
    ),
    axis=1,
)

df["capex_label"] = df["capex_intensity"].apply(capex_label)

df["fcf_conversion"] = df.apply(
    lambda x: fcf_conversion_rate(
        x["free_cash_flow"],
        x["operating_profit"],
    ),
    axis=1,
)

df["capital_pattern"] = df.apply(
    lambda x: capital_allocation_pattern(
        x["operating_activity"],
        x["investing_activity"],
        x["financing_activity"],
    ),
    axis=1,
)

# ==========================================
# Save SQLite Table
# ==========================================

output = df[
    [
        "company_id",
        "year",
        "free_cash_flow",
        "cfo_quality",
        "capex_intensity",
        "capex_label",
        "fcf_conversion",
        "capital_pattern",
    ]
]

output.to_sql(
    "cashflow_kpis",
    conn,
    if_exists="replace",
    index=False,
)

# ==========================================
# Export CSV
# ==========================================

import os

os.makedirs("output", exist_ok=True)

output.to_csv(
    "output/capital_allocation.csv",
    index=False,
)

rows = pd.read_sql(
    "SELECT COUNT(*) AS total_rows FROM cashflow_kpis",
    conn,
)

print("\n===================================")
print(" Cash Flow KPI Table Created")
print("===================================\n")

print(rows)

print("\nFirst 10 Rows:\n")
print(output.head(10))

conn.close()

print("\n✅ output/capital_allocation.csv created")