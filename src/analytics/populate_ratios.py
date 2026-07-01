import sqlite3
import pandas as pd

from src.analytics.ratios import (
    net_profit_margin,
    operating_profit_margin,
    return_on_equity,
    return_on_capital_employed,
    return_on_assets,
    debt_to_equity,
    interest_coverage_ratio,
    asset_turnover,
    net_debt,
)

# -------------------------
# Connect Database
# -------------------------

conn = sqlite3.connect("nifty100.db")

profit = pd.read_sql("SELECT * FROM profitandloss", conn)
balance = pd.read_sql("SELECT * FROM balancesheet", conn)

# -------------------------
# Merge Tables
# -------------------------

df = pd.merge(
    profit,
    balance,
    on=["company_id", "year"],
    how="inner"
)

# -------------------------
# Calculate KPIs
# -------------------------

df["net_profit_margin_pct"] = df.apply(
    lambda x: net_profit_margin(
        x["net_profit"],
        x["sales"]
    ),
    axis=1
)

df["operating_profit_margin_pct"] = df.apply(
    lambda x: operating_profit_margin(
        x["operating_profit"],
        x["sales"]
    ),
    axis=1
)

df["return_on_equity_pct"] = df.apply(
    lambda x: return_on_equity(
        x["net_profit"],
        x["equity_capital"],
        x["reserves"]
    ),
    axis=1
)

df["return_on_capital_employed_pct"] = df.apply(
    lambda x: return_on_capital_employed(
        x["operating_profit"],
        x["equity_capital"],
        x["reserves"],
        x["borrowings"]
    ),
    axis=1
)

df["return_on_assets_pct"] = df.apply(
    lambda x: return_on_assets(
        x["net_profit"],
        x["total_assets"]
    ),
    axis=1
)

df["debt_to_equity"] = df.apply(
    lambda x: debt_to_equity(
        x["borrowings"],
        x["equity_capital"],
        x["reserves"]
    ),
    axis=1
)

df["interest_coverage"] = df.apply(
    lambda x: interest_coverage_ratio(
        x["operating_profit"],
        x["other_income"],
        x["interest"]
    ),
    axis=1
)

df["asset_turnover"] = df.apply(
    lambda x: asset_turnover(
        x["sales"],
        x["total_assets"]
    ),
    axis=1
)

df["net_debt"] = df.apply(
    lambda x: net_debt(
        x["borrowings"],
        x["investments"]
    ),
    axis=1
)

# -------------------------
# Save into SQLite
# -------------------------

output = df[
    [
        "company_id",
        "year",
        "net_profit_margin_pct",
        "operating_profit_margin_pct",
        "return_on_equity_pct",
        "return_on_capital_employed_pct",
        "return_on_assets_pct",
        "debt_to_equity",
        "interest_coverage",
        "asset_turnover",
        "net_debt"
    ]
]

output.to_sql(
    "financial_ratios",
    conn,
    if_exists="replace",
    index=False
)

print("\n===================================")
print(" financial_ratios table populated ")
print("===================================\n")

rows = pd.read_sql(
    "SELECT COUNT(*) AS total_rows FROM financial_ratios",
    conn
)

print(rows)

print("\nFirst 10 Rows:\n")

preview = pd.read_sql(
    "SELECT * FROM financial_ratios LIMIT 10",
    conn
)

print(preview)

conn.close()

print("\nDone.")