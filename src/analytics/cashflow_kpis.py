from pathlib import Path
import sqlite3
import pandas as pd

# -------------------------------------------------------
# Paths
# -------------------------------------------------------

BASE_DIR = Path(__file__).resolve().parents[2]

DB = BASE_DIR / "nifty100.db"

OUTPUT = BASE_DIR / "output"

OUTPUT.mkdir(exist_ok=True)

# -------------------------------------------------------
# Connect Database
# -------------------------------------------------------

conn = sqlite3.connect(DB)

print("Connected to database.")

# -------------------------------------------------------
# Load Cashflow
# -------------------------------------------------------

cashflow = pd.read_sql(
    """
    SELECT *
    FROM cashflow
    ORDER BY company_id, year
    """,
    conn,
)

# -------------------------------------------------------
# Load Companies
# -------------------------------------------------------

companies = pd.read_sql(
    """
    SELECT
        c.id,
        c.company_name,
        MAX(s.broad_sector) AS broad_sector
    FROM companies c
    LEFT JOIN sectors s
        ON c.id = s.company_id
    GROUP BY c.id, c.company_name
    """,
    conn,
)

print(f"Cash Flow Rows : {len(cashflow)}")
print(f"Companies : {len(companies)}")

print("\n==============================")
print("Cashflow Columns")
print("==============================")

print(cashflow.columns.tolist())

print("\nFirst 5 Records")

print(cashflow.head())

# -------------------------------------------------------
# Load Financial Ratios
# -------------------------------------------------------

ratios = pd.read_sql(
    """
    SELECT
        company_id,
        year,
        debt_to_equity,
        return_on_equity_pct,
        return_on_capital_employed_pct
    FROM financial_ratios_final
    """,
    conn,
)

# -------------------------------------------------------
# Load Profit & Loss
# -------------------------------------------------------

pl = pd.read_sql(
    """
    SELECT
        company_id,
        year,
        sales,
        net_profit
    FROM profitandloss
    """,
    conn,
)

# -------------------------------------------------------
# Merge Data
# -------------------------------------------------------

df = (
    cashflow
    .merge(pl, on=["company_id", "year"], how="left")
    .merge(ratios, on=["company_id", "year"], how="left")
)

print("\nMerged Data")

print(df.head())

# -------------------------------------------------------
# KPI Calculations
# -------------------------------------------------------

df["cfo_quality"] = (
    df["operating_activity"] /
    df["net_profit"].replace(0, pd.NA)
)

df["capex_intensity"] = (
    abs(df["investing_activity"]) /
    df["sales"].replace(0, pd.NA)
) * 100

df["distress_flag"] = (
    (df["operating_activity"] < 0)
    &
    (df["financing_activity"] > 0)
)

df["deleveraging_flag"] = (
    df["financing_activity"] < 0
)

# -------------------------------------------------------
# Company Summary
# -------------------------------------------------------

summary = (
    df.groupby("company_id")
      .agg(
          cfo_quality_score=("cfo_quality", "mean"),
          capex_intensity_pct=("capex_intensity", "mean"),
          distress_flag=("distress_flag", "max"),
          deleveraging_flag=("deleveraging_flag", "max"),
      )
      .reset_index()
)

summary = summary.merge(
    companies,
    left_on="company_id",
    right_on="id",
    how="left",
)

summary.drop(columns="id", inplace=True)

print("\nSummary")

print(summary.head())

# -------------------------------------------------------
# Save Output
# -------------------------------------------------------

summary.to_excel(
    OUTPUT / "cashflow_intelligence.xlsx",
    index=False,
)

alerts = summary[
    summary["distress_flag"] == True
]

alerts.to_csv(
    OUTPUT / "distress_alerts.csv",
    index=False,
)

print("\n============================")
print("Day 31 Completed")
print("============================")

print("Companies :", len(summary))
print("Distress Alerts :", len(alerts))

conn.close()

print("\nDatabase connection closed.")