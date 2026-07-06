import sqlite3

DB = "nifty100.db"

TABLES = [
    "profitandloss",
    "balancesheet",
    "cashflow",
    "financial_ratios",
    "financial_cagr",
    "cashflow_kpis",
    "financial_ratios_final",
    "company_score",
]

conn = sqlite3.connect(DB)
cur = conn.cursor()

for table in TABLES:

    print("=" * 50)
    print(f"Cleaning {table}")

    cur.execute(f"""
        CREATE TABLE {table}_temp AS
        SELECT *
        FROM {table}
        GROUP BY company_id, year
    """)

    cur.execute(f"DROP TABLE {table}")

    cur.execute(f"ALTER TABLE {table}_temp RENAME TO {table}")

    conn.commit()

    count = cur.execute(f"SELECT COUNT(*) FROM {table}").fetchone()[0]

    print(f"Remaining rows : {count}")

conn.close()

print("\nDatabase cleaned successfully.")