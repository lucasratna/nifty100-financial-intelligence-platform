import sqlite3
import pandas as pd

# ==========================================
# Connect Database
# ==========================================

conn = sqlite3.connect("nifty100.db")

# ==========================================
# Read Financial Ratios Final
# ==========================================

ratios = pd.read_sql("""
SELECT *
FROM financial_ratios_final
""", conn)

# ==========================================
# Read Peer Groups
# ==========================================

peers = pd.read_sql("""
SELECT
company_id,
peer_group_name,
is_benchmark
FROM peer_groups
""", conn)

# ==========================================
# Merge
# ==========================================

df = ratios.merge(
    peers,
    on="company_id",
    how="left"
)

# ==========================================
# Metrics
# ==========================================

metrics = [

    "return_on_equity_pct",

    "return_on_capital_employed_pct",

    "net_profit_margin_pct",

    "debt_to_equity",

    "free_cash_flow",

    "pat_cagr_5yr",

    "revenue_cagr_5yr",

    "eps_cagr_5yr",

    "interest_coverage",

    "asset_turnover",

]

records = []

# ==========================================
# Compute Percentiles
# ==========================================

for peer_group, group in df.groupby("peer_group_name"):

    if pd.isna(peer_group):
        continue

    for metric in metrics:

        temp = group.copy()

        temp = temp[temp[metric].notna()]

        if len(temp) == 0:
            continue

        ascending = metric == "debt_to_equity"

        temp["percentile_rank"] = temp[metric].rank(
            pct=True,
            ascending=ascending
        )

        if metric == "debt_to_equity":
            temp["percentile_rank"] = 1 - temp["percentile_rank"]

        for _, row in temp.iterrows():

            records.append({

                "company_id": row["company_id"],

                "peer_group_name": peer_group,

                "metric": metric,

                "value": row[metric],

                "percentile_rank": round(
                    row["percentile_rank"] * 100,
                    2
                ),

                "year": row["year"]

            })

# ==========================================
# Output
# ==========================================

output = pd.DataFrame(records)

# ==========================================
# Save SQLite
# ==========================================

output.to_sql(

    "peer_percentiles",

    conn,

    if_exists="replace",

    index=False

)

# ==========================================
# Report
# ==========================================

print("\n====================================")
print(" Peer Percentiles Created")
print("====================================\n")

rows = pd.read_sql(
    "SELECT COUNT(*) AS total_rows FROM peer_percentiles",
    conn,
)

print(rows)

print("\nUnique Peer Groups:\n")

print(output["peer_group_name"].unique())

print("\nFirst 20 Rows:\n")

print(output.head(20))

conn.close()

print("\nDone.")