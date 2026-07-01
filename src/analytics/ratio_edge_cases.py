import sqlite3
import pandas as pd

# ---------------------------------------
# Connect Database
# ---------------------------------------

conn = sqlite3.connect("nifty100.db")

# ---------------------------------------
# Load computed ratios
# ---------------------------------------

financial_ratios = pd.read_sql(
    """
    SELECT
        company_id,
        year,
        return_on_equity_pct,
        return_on_capital_employed_pct
    FROM financial_ratios
    """,
    conn,
)

# ---------------------------------------
# Load companies table
# ---------------------------------------

companies = pd.read_sql(
    """
    SELECT
        id AS company_id,
        roce_percentage,
        roe_percentage
    FROM companies
    """,
    conn,
)

conn.close()

# ---------------------------------------
# Merge Tables
# ---------------------------------------

df = financial_ratios.merge(
    companies,
    on="company_id",
    how="left"
)

edge_cases = []

# ---------------------------------------
# Compare Ratios
# ---------------------------------------

for _, row in df.iterrows():

    # ROCE comparison

    if (
        pd.notna(row["return_on_capital_employed_pct"])
        and pd.notna(row["roce_percentage"])
    ):

        diff = abs(
            row["return_on_capital_employed_pct"]
            - row["roce_percentage"]
        )

        if diff > 5:

            edge_cases.append({

                "company_id": row["company_id"],
                "year": row["year"],
                "metric": "ROCE",

                "computed_value":
                    row["return_on_capital_employed_pct"],

                "source_value":
                    row["roce_percentage"],

                "difference":
                    round(diff, 2),

                "category":
                    "Formula Difference"

            })

    # ROE comparison

    if (
        pd.notna(row["return_on_equity_pct"])
        and pd.notna(row["roe_percentage"])
    ):

        diff = abs(
            row["return_on_equity_pct"]
            - row["roe_percentage"]
        )

        if diff > 5:

            edge_cases.append({

                "company_id": row["company_id"],
                "year": row["year"],
                "metric": "ROE",

                "computed_value":
                    row["return_on_equity_pct"],

                "source_value":
                    row["roe_percentage"],

                "difference":
                    round(diff, 2),

                "category":
                    "Source Data Issue"

            })

# ---------------------------------------
# Save Report
# ---------------------------------------

edge_df = pd.DataFrame(edge_cases)

edge_df.to_csv(
    "output/ratio_edge_cases.csv",
    index=False
)

print("\n===================================")
print(" Ratio Edge Case Report ")
print("===================================\n")

print(edge_df.head(20))

print("\nTotal Edge Cases :", len(edge_df))

print("\n✅ output/ratio_edge_cases.csv created successfully.")