import sqlite3

conn = sqlite3.connect("nifty100.db")
cur = conn.cursor()

tables = [
    "companies",
    "financial_ratios",
    "company_score",
    "sectors"
]

for table in tables:
    print("\n" + "=" * 50)
    print(table)
    print("=" * 50)

    cur.execute(f"PRAGMA table_info({table});")

    for row in cur.fetchall():
        print(row)

conn.close()