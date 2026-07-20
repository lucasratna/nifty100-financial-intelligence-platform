import sqlite3

conn = sqlite3.connect("nifty100.db")

cursor = conn.execute(
    "SELECT name FROM sqlite_master WHERE type='table';"
)

print("\nDatabase Tables\n")

for table in cursor.fetchall():
    print(table[0])

conn.close()