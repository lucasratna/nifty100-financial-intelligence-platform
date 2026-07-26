import sqlite3

conn = sqlite3.connect("nifty100.db")
cur = conn.cursor()

cur.execute("""
CREATE TABLE IF NOT EXISTS prosandcons (
    company_id TEXT PRIMARY KEY,
    pros TEXT,
    cons TEXT
)
""")

conn.commit()
conn.close()

print("prosandcons table created.")
