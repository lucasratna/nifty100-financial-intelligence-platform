from pathlib import Path
import sqlite3
import pandas as pd

from rules import PRO_RULES, CON_RULES

BASE_DIR = Path(__file__).resolve().parents[2]

DB = BASE_DIR / "nifty100.db"

OUTPUT = BASE_DIR / "output"

OUTPUT.mkdir(exist_ok=True)

conn = sqlite3.connect(DB)
# -------------------------------------------------------
# Load Financial Data
# -------------------------------------------------------

query = """
SELECT *

FROM companies

ORDER BY id
"""

companies = pd.read_sql(query, conn)

print(f"Companies Loaded : {len(companies)}")

results = []

# -------------------------------------------------------
# Rule Engine
# -------------------------------------------------------

for _, row in companies.iterrows():

    company = row["id"]

    # ---------------- PRO 1 ----------------

    if row.get("roe_percentage", 0) >= 20:

        results.append(
            {
                "company_id": company,
                "type": "PRO",
                "rule_id": "PRO01",
                "text": PRO_RULES["PRO01"],
                "confidence_pct": 95,
            }
        )

    # ---------------- PRO 3 ----------------

    if row.get("debt_to_equity", 1) == 0:

        results.append(
            {
                "company_id": company,
                "type": "PRO",
                "rule_id": "PRO03",
                "text": PRO_RULES["PRO03"],
                "confidence_pct": 92,
            }
        )

    # ---------------- PRO 5 ----------------

    if row.get("opm_percentage", 0) >= 25:

        results.append(
            {
                "company_id": company,
                "type": "PRO",
                "rule_id": "PRO05",
                "text": PRO_RULES["PRO05"],
                "confidence_pct": 90,
            }
        )

    # ---------------- CON 1 ----------------

    if row.get("debt_to_equity", 0) > 2:

        results.append(
            {
                "company_id": company,
                "type": "CON",
                "rule_id": "CON01",
                "text": CON_RULES["CON01"],
                "confidence_pct": 95,
            }
        )

    # ---------------- CON 4 ----------------

    if row.get("net_profit", 1) < 0:

        results.append(
            {
                "company_id": company,
                "type": "CON",
                "rule_id": "CON04",
                "text": CON_RULES["CON04"],
                "confidence_pct": 93,
            }
        )

    # ---------------- CON 10 ----------------

    if row.get("roce_percentage", 100) < 10:

        results.append(
            {
                "company_id": company,
                "type": "CON",
                "rule_id": "CON10",
                "text": CON_RULES["CON10"],
                "confidence_pct": 90,
            }
        )
        # -------------------------------------------------------
# Convert to DataFrame
# -------------------------------------------------------

pros_cons = pd.DataFrame(results)

# -------------------------------------------------------
# Guarantee at least one PRO & CON
# -------------------------------------------------------

all_ids = companies["id"].tolist()

for cid in all_ids:

    company = pros_cons[pros_cons.company_id == cid]

    if "PRO" not in company["type"].values:

        pros_cons.loc[len(pros_cons)] = [
            cid,
            "PRO",
            "PRO12",
            PRO_RULES["PRO12"],
            65,
        ]

    if "CON" not in company["type"].values:

        pros_cons.loc[len(pros_cons)] = [
            cid,
            "CON",
            "CON12",
            CON_RULES["CON12"],
            65,
        ]

# -------------------------------------------------------
# Save
# -------------------------------------------------------

outfile = OUTPUT / "pros_cons_generated.csv"

pros_cons.to_csv(outfile, index=False)

print("--------------------------------")

print("Pros/Cons Generated Successfully")

print("--------------------------------")

print(f"Records : {len(pros_cons)}")

print(outfile)

conn.close()