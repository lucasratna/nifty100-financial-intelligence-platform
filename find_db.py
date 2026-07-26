from pathlib import Path
import sqlite3

for db in Path(".").rglob("*.db"):
    print("=" * 60)
    print(db)

    conn = sqlite3.connect(db)
    cur = conn.cursor()

    cur.execute("SELECT name FROM sqlite_master WHERE type='table'")
    print(cur.fetchall())

    conn.close()