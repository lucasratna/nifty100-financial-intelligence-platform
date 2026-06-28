import sqlite3
import pandas as pd
import os

DATABASE = "nifty100.db"
RAW_FOLDER = "data/raw"
AUDIT_FILE = "output/load_audit.csv"

connection = sqlite3.connect(DATABASE)

header_row_0 = {
    "financial_ratios.xlsx",
    "market_cap.xlsx",
    "peer_groups.xlsx",
    "sectors.xlsx",
    "stock_prices.xlsx"
}

audit = []

for file in os.listdir(RAW_FOLDER):

    if not file.endswith(".xlsx"):
        continue

    table = os.path.splitext(file)[0]

    print(f"Loading {table}...")

    filepath = os.path.join(RAW_FOLDER, file)

    if file in header_row_0:
        df = pd.read_excel(filepath)
    else:
        df = pd.read_excel(filepath, header=1)

    df.columns = (
        df.columns.astype(str)
        .str.strip()
        .str.lower()
        .str.replace(" ", "_")
    )

    # Replace table contents every time
    df.to_sql(
        table,
        connection,
        if_exists="replace",
        index=False
    )

    audit.append({
        "table_name": table,
        "rows_loaded": len(df),
        "status": "Success"
    })

audit_df = pd.DataFrame(audit)
audit_df.to_csv(AUDIT_FILE, index=False)

connection.commit()
connection.close()

print("\n✅ All tables loaded successfully.")
print("✅ load_audit.csv generated.")