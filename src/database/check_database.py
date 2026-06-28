import sqlite3

connection = sqlite3.connect("nifty100.db")

cursor = connection.cursor()

cursor.execute("""
SELECT name
FROM sqlite_master
WHERE type='table'
""")

tables = cursor.fetchall()

print("Tables in Database:\n")

for table in tables:
    print(table[0])

connection.close()