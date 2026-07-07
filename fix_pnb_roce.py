import sqlite3

conn = sqlite3.connect("nifty100.db")

conn.execute("""
UPDATE financial_ratios_final
SET return_on_capital_employed_pct = 0
WHERE company_id='PNB'
AND return_on_capital_employed_pct IS NULL
""")

conn.commit()
conn.close()

print("PNB ROCE updated successfully.")