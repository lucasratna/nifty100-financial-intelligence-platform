from pathlib import Path
import sqlite3
import pandas as pd

BASE_DIR = Path(__file__).resolve().parents[2]

DB = BASE_DIR / "nifty100.db"
OUTPUT = BASE_DIR / "output"

OUTPUT.mkdir(exist_ok=True)

conn = sqlite3.connect(DB)

cashflow = pd.read_sql(
    """
    SELECT *
    FROM cashflow
    ORDER BY company_id, year
    """,
    conn,
)

def classify(row):
    cfo = row["operating_activity"]
    cfi = row["investing_activity"]
    cff = row["financing_activity"]

    if cfo > 0 and cfi < 0 and cff < 0:
        return "Balanced"

    elif cfo > 0 and cfi < 0 and cff > 0:
        return "Growth"

    elif cfo < 0 and cff > 0:
        return "Distress"

    elif cfo > 0 and cfi > 0:
        return "Asset Light"

    else:
        return "Conservative"

cashflow["capital_allocation_label"] = cashflow.apply(classify, axis=1)

print(cashflow.head())
# -------------------------------------------------------
# Latest Year Per Company
# -------------------------------------------------------

latest = (
    cashflow
    .sort_values(["company_id", "year"])
    .groupby("company_id")
    .tail(1)
)

# -------------------------------------------------------
# Distribution
# -------------------------------------------------------

distribution = (
    latest["capital_allocation_label"]
    .value_counts()
    .reset_index()
)

distribution.columns = [
    "capital_allocation_label",
    "company_count",
]

distribution.to_csv(
    OUTPUT / "capital_allocation_distribution.csv",
    index=False,
)

print("\nCapital Allocation Distribution")

print(distribution)
# -------------------------------------------------------
# Pattern Changes
# -------------------------------------------------------

cashflow = cashflow.sort_values(
    ["company_id", "year"]
)

changes = []

for company, grp in cashflow.groupby("company_id"):

    if len(grp) < 2:
        continue

    previous = grp.iloc[-2]["capital_allocation_label"]
    current = grp.iloc[-1]["capital_allocation_label"]

    if previous != current:

        changes.append(
            {
                "company_id": company,
                "previous_pattern": previous,
                "current_pattern": current,
            }
        )

changes = pd.DataFrame(changes)

changes.to_csv(
    OUTPUT / "pattern_changes.csv",
    index=False,
)

print("\nPattern Changes")

print(changes.head())

# -------------------------------------------------------
# Update Cashflow Intelligence
# -------------------------------------------------------

excel_file = OUTPUT / "cashflow_intelligence.xlsx"

if excel_file.exists():

    intelligence = pd.read_excel(excel_file)

    intelligence = intelligence.merge(
        latest[
            [
                "company_id",
                "capital_allocation_label",
            ]
        ],
        on="company_id",
        how="left",
    )

    intelligence.to_excel(
        excel_file,
        index=False,
    )

    print("\nUpdated cashflow_intelligence.xlsx")

print("\n============================")
print("Day 32 Completed Successfully")
print("============================")

conn.close()