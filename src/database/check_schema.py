import sqlite3

# ==========================================
# Connect Database
# ==========================================

conn = sqlite3.connect("nifty100.db")
cursor = conn.cursor()

# ==========================================
# Tables to Inspect
# ==========================================

tables = [
    "companies",
    "profitandloss",
    "balancesheet",
    "cashflow",
    "financial_ratios",
    "financial_cagr",
    "cashflow_kpis",
    "financial_ratios_final",
]

# ==========================================
# Print Schema
# ==========================================

for table in tables:

    print("\n" + "=" * 60)
    print(f"{table.upper()} TABLE")
    print("=" * 60)

    try:
        cursor.execute(f"PRAGMA table_info({table})")
        columns = cursor.fetchall()

        if not columns:
            print("❌ Table does not exist.")
            continue

        for column in columns:
            print(column)

        # -----------------------------
        # Row Count
        # -----------------------------

        cursor.execute(f"SELECT COUNT(*) FROM {table}")
        rows = cursor.fetchone()[0]

        print(f"\n✅ Total Rows : {rows}")

    except Exception as e:
        print(f"Error reading {table}:")
        print(e)

# ==========================================
# List All Tables
# ==========================================

print("\n" + "=" * 60)
print("ALL TABLES IN DATABASE")
print("=" * 60)

cursor.execute(
    "SELECT name FROM sqlite_master WHERE type='table' ORDER BY name"
)

for table in cursor.fetchall():
    print(table[0])

# ==========================================
# Close Connection
# ==========================================

conn.close()

print("\n✅ Database schema inspection completed.")