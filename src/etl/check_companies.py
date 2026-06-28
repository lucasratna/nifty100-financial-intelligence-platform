import pandas as pd

companies = pd.read_excel("data/raw/companies.xlsx", header=1)

companies.columns = (
    companies.columns.astype(str)
    .str.strip()
    .str.lower()
    .str.replace(" ", "_")
)

missing = [
    "AGTL",
    "ULTRACEMCO",
    "UNIONBANK",
    "UNITDSPR",
    "VBL",
    "VEDL",
    "WIPRO",
    "ZOMATO",
    "ZYDUSLIFE"
]

print("Checking companies.xlsx\n")

for company in missing:

    result = companies[companies["id"] == company]

    if result.empty:
        print(f"❌ {company} NOT FOUND")
    else:
        print(f"✅ {company} FOUND")