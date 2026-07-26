import sqlite3
import pandas as pd
from pathlib import Path

# ==========================================
# Project Paths
# ==========================================

BASE_DIR = Path(__file__).resolve().parents[2]

DB_PATH = BASE_DIR / "nifty100.db"

DATA_DIR = BASE_DIR / "data" / "raw"

# ==========================================
# Files to Import
# filename : (table_name, skip_rows)
# ==========================================

FILES = {
    "analysis.xlsx": ("analysis", 1),
    "balancesheet.xlsx": ("balancesheet", 1),
    "cashflow.xlsx": ("cashflow", 1),
    "companies.xlsx": ("companies", 1),
    "documents.xlsx": ("documents", 1),
    "financial_ratios.xlsx": ("financial_ratios", 0),
    "market_cap.xlsx": ("market_cap", 0),
    "peer_groups.xlsx": ("peer_groups", 0),
    "profitandloss.xlsx": ("profitandloss", 1),
    "prosandcons.xlsx": ("prosandcons", 1),
    "sectors.xlsx": ("sectors", 0),
    "stock_prices.xlsx": ("stock_prices", 0),
}

# ==========================================
# Connect Database
# ==========================================

conn = sqlite3.connect(DB_PATH)

print("=" * 60)
print("IMPORTING EXCEL FILES")
print("=" * 60)

for filename, (table_name, skiprows) in FILES.items():

    filepath = DATA_DIR / filename

    if not filepath.exists():
        print(f"[SKIPPED] {filename} not found")
        continue

    print(f"\nImporting {filename}")

    try:

        df = pd.read_excel(
            filepath,
            skiprows=skiprows
        )

        # Remove empty columns
        df = df.loc[:, ~df.columns.isna()]

        # Clean column names
        df.columns = [
            str(col)
            .strip()
            .lower()
            .replace(" ", "_")
            .replace("%", "_pct")
            .replace("/", "_")
            .replace("-", "_")
            .replace(".", "")
            .replace("(", "")
            .replace(")", "")
            for col in df.columns
        ]

        # Remove completely empty rows
        df = df.dropna(how="all")

        # Save to SQLite
        df.to_sql(
            table_name,
            conn,
            if_exists="replace",
            index=False
        )

        print(f"Imported {len(df)} rows")
        print("Columns:", list(df.columns))

    except Exception as e:
        print(f"Failed importing {filename}")
        print(e)

conn.close()

print("\n" + "=" * 60)
print("ALL IMPORTS COMPLETED")
print("=" * 60)