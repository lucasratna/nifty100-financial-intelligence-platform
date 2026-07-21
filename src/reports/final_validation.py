import sqlite3
from pathlib import Path
import pandas as pd

BASE_DIR = Path(__file__).resolve().parents[2]

DB = BASE_DIR / "nifty100.db"

conn = sqlite3.connect(DB)

print("=" * 60)
print("SPRINT 5 FINAL VALIDATION")
print("=" * 60)

# ---------------------------------------------------
# Companies
# ---------------------------------------------------

companies = pd.read_sql(
    "SELECT COUNT(*) AS n FROM companies",
    conn,
).iloc[0]["n"]

print(f"\nCompanies in Database : {companies}")

# ---------------------------------------------------
# Pros / Cons
# ---------------------------------------------------

pros_file = BASE_DIR / "output" / "pros_cons_generated.csv"

if pros_file.exists():

    pros = pd.read_csv(pros_file)

    print(f"Pros / Cons Records : {len(pros)}")

else:

    print("Pros / Cons File Missing")

# ---------------------------------------------------
# Cashflow Intelligence
# ---------------------------------------------------

cash_file = BASE_DIR / "output" / "cashflow_intelligence.xlsx"

if cash_file.exists():

    cash = pd.read_excel(cash_file)

    print(f"Cashflow Intelligence Rows : {len(cash)}")

else:

    print("Cashflow Intelligence Missing")

# ---------------------------------------------------
# Tearsheets
# ---------------------------------------------------

tear_dir = BASE_DIR / "reports" / "tearsheets"

tear_count = len(list(tear_dir.glob("*_tearsheet.pdf")))

print(f"Tearsheets Generated : {tear_count}")

# ---------------------------------------------------
# Sector Reports
# ---------------------------------------------------

sector_dir = BASE_DIR / "reports" / "sector"

sector_count = len(list(sector_dir.glob("*_report.pdf")))

print(f"Sector Reports Generated : {sector_count}")

# ---------------------------------------------------
# Portfolio Summary
# ---------------------------------------------------

portfolio = BASE_DIR / "reports" / "portfolio" / "portfolio_summary.pdf"

print(f"Portfolio Summary Exists : {portfolio.exists()}")

print("\n" + "=" * 60)

if (
    companies >= 92
    and tear_count >= 92
    and sector_count >= 10
    and portfolio.exists()
):
    print("SPRINT 5 COMPLETED SUCCESSFULLY")
else:
    print("SPRINT 5 NEEDS REVIEW")

print("=" * 60)

conn.close()