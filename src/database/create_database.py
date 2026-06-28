import sqlite3

connection = sqlite3.connect("nifty100.db")

with open("db/schema.sql", "r") as file:
    schema = file.read()

connection.executescript(schema)

connection.commit()
connection.close()

print("Database created successfully.")