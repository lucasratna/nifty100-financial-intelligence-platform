import sqlite3
import pandas as pd

from src.analytics.company_score import (
    profitability_score,
    growth_score,
    financial_strength_score,
    overall_score,
    company_rating,
)

# ==========================================
# Connect Database
# ==========================================

conn = sqlite3.connect("nifty100.db")

# ==========================================
# Read Final Financial Ratios
# ==========================================

df = pd.read_sql(
    """
    SELECT *
    FROM financial_ratios_final
    """,
    conn,
)

records = []

# ==========================================
# Calculate Scores
# ==========================================

for _, row in df.iterrows():

    p_score = profitability_score(
        row["return_on_equity_pct"],
        row["return_on_capital_employed_pct"],
        row["net_profit_margin_pct"],
    )

    g_score = growth_score(
        row["revenue_cagr_3yr"],
        row["pat_cagr_3yr"],
    )

    f_score = financial_strength_score(
        row["debt_to_equity"],
        row["interest_coverage"],
        row["cfo_quality"],
    )

    total = overall_score(
        p_score,
        g_score,
        f_score,
    )

    rating = company_rating(total)

    records.append({

        "company_id": row["company_id"],
        "year": row["year"],

        "profitability_score": p_score,
        "growth_score": g_score,
        "financial_strength_score": f_score,

        "overall_score": total,
        "rating": rating,

    })

# ==========================================
# Create DataFrame
# ==========================================

output = pd.DataFrame(records)

# ==========================================
# Save to SQLite
# ==========================================

output.to_sql(
    "company_score",
    conn,
    if_exists="replace",
    index=False,
)

# ==========================================
# Verification
# ==========================================

rows = pd.read_sql(
    "SELECT COUNT(*) AS total_rows FROM company_score",
    conn,
)

print("\n====================================")
print(" Company Score Table Created")
print("====================================\n")

print(rows)

print("\nFirst 10 Rows:\n")

print(output.head(10))

conn.close()

print("\n✅ company_score table created successfully.")