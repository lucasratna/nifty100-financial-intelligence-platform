import sqlite3
import pandas as pd

DB = "nifty100.db"

conn = sqlite3.connect(DB)

df = pd.read_sql(
    "SELECT * FROM financial_ratios_final",
    conn,
)

conn.close()

print("=" * 70)
print("SPRINT 3 DATA QUALITY TESTS")
print("=" * 70)

tests = []

# --------------------------------------------------
# DQ 1
# --------------------------------------------------

tests.append((
    "No duplicate Company-Year",
    df.groupby(["company_id", "year"]).size().max() == 1
))

# --------------------------------------------------
# DQ 2
# --------------------------------------------------

tests.append((
    "ROE not null",
    df["return_on_equity_pct"].notna().all()
))

# --------------------------------------------------
# DQ 3
# --------------------------------------------------

tests.append((
    "ROCE not null",
    df["return_on_capital_employed_pct"].notna().all()
))

# --------------------------------------------------
# DQ 4
# --------------------------------------------------

tests.append((
    "Debt Equity not null",
    df["debt_to_equity"].notna().all()
))

# --------------------------------------------------
# DQ 5
# --------------------------------------------------

tests.append((
    "Revenue CAGR available",
    df["revenue_cagr_5yr"].notna().sum() > 80
))

# --------------------------------------------------
# DQ 6
# --------------------------------------------------

tests.append((
    "PAT CAGR available",
    df["pat_cagr_5yr"].notna().sum() > 80
))

# --------------------------------------------------
# DQ 7
# --------------------------------------------------

tests.append((
    "FCF column exists",
    "free_cash_flow" in df.columns
))

# --------------------------------------------------
# DQ 8
# --------------------------------------------------

tests.append((
    "Interest Coverage exists",
    "interest_coverage" in df.columns
))

# --------------------------------------------------
# DQ 9
# --------------------------------------------------

tests.append((
    "Asset Turnover exists",
    "asset_turnover" in df.columns
))

# --------------------------------------------------
# DQ 10
# --------------------------------------------------

tests.append((
    "Net Profit Margin exists",
    "net_profit_margin_pct" in df.columns
))

# --------------------------------------------------
# DQ 11
# --------------------------------------------------

tests.append((
    "Rows > 90",
    len(df) > 90
))

# --------------------------------------------------
# DQ 12
# --------------------------------------------------

tests.append((
    "Years available",
    df["year"].nunique() >= 1
))

# --------------------------------------------------
# DQ 13
# --------------------------------------------------

tests.append((
    "Companies > 90",
    df["company_id"].nunique() > 90
))

# --------------------------------------------------
# DQ 14
# --------------------------------------------------

tests.append((
    "Table not empty",
    not df.empty
))

passed = 0

print()

for name, status in tests:

    if status:
        print(f"PASS  {name}")
        passed += 1
    else:
        print(f"FAIL  {name}")

print()

print("=" * 70)
print(f"Passed : {passed}/14")
print("=" * 70)

if passed == 14:
    print("ALL DATA QUALITY TESTS PASSED")
else:
    print("Some DQ tests failed")