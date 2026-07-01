import sqlite3
import pandas as pd

from src.analytics.cagr import (
    revenue_cagr,
    pat_cagr,
    eps_cagr,
)

# ==========================================
# Connect Database
# ==========================================

conn = sqlite3.connect("nifty100.db")

# ==========================================
# Read Profit & Loss Data
# ==========================================

df = pd.read_sql(
    """
    SELECT
        company_id,
        year,
        sales,
        net_profit,
        eps
    FROM profitandloss
    """,
    conn,
)

# ==========================================
# Extract Year Safely
# ==========================================

df["year_num"] = (
    df["year"]
    .astype(str)
    .str.extract(r"(\d{4})")[0]
)

# Remove invalid years (TTM, blank, etc.)
df = df[df["year_num"].notna()].copy()

df["year_num"] = df["year_num"].astype(int)

# Sort company wise
df = df.sort_values(
    ["company_id", "year_num"]
)

records = []

# ==========================================
# CAGR Calculation
# ==========================================

for company, group in df.groupby("company_id"):

    group = group.reset_index(drop=True)

    for i in range(len(group)):

        current = group.iloc[i]

        revenue3 = revenue5 = None
        revenue_flag = "INSUFFICIENT"

        pat3 = pat5 = None
        pat_flag = "INSUFFICIENT"

        eps3 = eps5 = None
        eps_flag = "INSUFFICIENT"

        # --------------------------
        # 3 Year CAGR
        # --------------------------

        if i >= 3:

            previous = group.iloc[i - 3]

            revenue3, revenue_flag = revenue_cagr(
                previous["sales"],
                current["sales"],
                3,
            )

            pat3, pat_flag = pat_cagr(
                previous["net_profit"],
                current["net_profit"],
                3,
            )

            eps3, eps_flag = eps_cagr(
                previous["eps"],
                current["eps"],
                3,
            )

        # --------------------------
        # 5 Year CAGR
        # --------------------------

        if i >= 5:

            previous = group.iloc[i - 5]

            revenue5, _ = revenue_cagr(
                previous["sales"],
                current["sales"],
                5,
            )

            pat5, _ = pat_cagr(
                previous["net_profit"],
                current["net_profit"],
                5,
            )

            eps5, _ = eps_cagr(
                previous["eps"],
                current["eps"],
                5,
            )

        records.append({

            "company_id": current["company_id"],
            "year": current["year"],

            "revenue_cagr_3yr": revenue3,
            "revenue_cagr_5yr": revenue5,
            "revenue_flag": revenue_flag,

            "pat_cagr_3yr": pat3,
            "pat_cagr_5yr": pat5,
            "pat_flag": pat_flag,

            "eps_cagr_3yr": eps3,
            "eps_cagr_5yr": eps5,
            "eps_flag": eps_flag,

        })

# ==========================================
# Create DataFrame
# ==========================================

output = pd.DataFrame(records)

# ==========================================
# Save into SQLite
# ==========================================

output.to_sql(
    "financial_cagr",
    conn,
    if_exists="replace",
    index=False,
)

# ==========================================
# Row Count
# ==========================================

rows = pd.read_sql(
    "SELECT COUNT(*) AS total_rows FROM financial_cagr",
    conn,
)

print("\n===================================")
print(" financial_cagr table populated ")
print("===================================\n")

print(rows)

print("\nFirst 10 Rows:\n")

print(output.head(10))

conn.close()

print("\nDone.")