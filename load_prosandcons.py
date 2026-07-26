import sqlite3
import pandas as pd

# Load Excel
df = pd.read_excel("data/raw/prosandcons.xlsx")

conn = sqlite3.connect("nifty100.db")

df.to_sql(
    "prosandcons",
    conn,
    if_exists="replace",
    index=False
)

conn.close()

print("Pros & Cons loaded successfully!")