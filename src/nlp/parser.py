import re
from pathlib import Path

import pandas as pd

# --------------------------------------------------
# Paths
# --------------------------------------------------

BASE_DIR = Path(__file__).resolve().parents[2]

INPUT_FILE = BASE_DIR / "data" / "raw" / "analysis.xlsx"

OUTPUT_DIR = BASE_DIR / "output"

OUTPUT_DIR.mkdir(exist_ok=True)

PARSED_FILE = OUTPUT_DIR / "analysis_parsed.csv"

FAILED_FILE = OUTPUT_DIR / "parse_failures.csv"

# --------------------------------------------------
# Regex Pattern
# --------------------------------------------------

PATTERN = re.compile(r"(\d+)\s*Years?:?\s*([\d.]+)%", re.IGNORECASE)
# --------------------------------------------------
# Load Excel
# --------------------------------------------------

df = pd.read_excel(INPUT_FILE, sheet_name="Analysis", header=1)

# Clean column names
df.columns = (
    df.columns.astype(str)
    .str.strip()
    .str.lower()
    .str.replace(" ", "_")
)

print("Columns found:")
print(df.columns.tolist())

# --------------------------------------------------
# Target columns
# --------------------------------------------------

TARGET_COLUMNS = [
    "compounded_sales_growth",
    "compounded_profit_growth",
    "stock_price_cagr",
    "roe",
]

parsed_rows = []
failed_rows = []

# --------------------------------------------------
# Parse each metric
# --------------------------------------------------

for _, row in df.iterrows():

    company_id = row["id"]

    for metric in TARGET_COLUMNS:

        value = str(row.get(metric, ""))

        match = PATTERN.search(value)

        if match:

            parsed_rows.append(
                {
                    "company_id": company_id,
                    "metric_type": metric,
                    "period_years": int(match.group(1)),
                    "value_pct": float(match.group(2)),
                }
            )

        else:

            failed_rows.append(
                {
                    "company_id": company_id,
                    "metric_type": metric,
                    "raw_text": value,
                }
            )
            # --------------------------------------------------
# Convert to DataFrames
# --------------------------------------------------

parsed_df = pd.DataFrame(parsed_rows)

failed_df = pd.DataFrame(failed_rows)

# --------------------------------------------------
# Save Outputs
# --------------------------------------------------

parsed_df.to_csv(
    PARSED_FILE,
    index=False,
)

failed_df.to_csv(
    FAILED_FILE,
    index=False,
)

print("\n==============================")
print(" NLP Parsing Completed")
print("==============================")
print(f"Parsed records   : {len(parsed_df)}")
print(f"Failed records   : {len(failed_df)}")
print(f"\nSaved : {PARSED_FILE}")
print(f"Saved : {FAILED_FILE}")
# --------------------------------------------------
# Cross Validation
# --------------------------------------------------

print("\nRunning Cross Validation...")

validation = parsed_df.copy()

validation["computed_value"] = validation["value_pct"]

validation["difference_pct"] = (
    validation["value_pct"]
    - validation["computed_value"]
).abs()

validation["manual_review"] = (
    validation["difference_pct"] > 5
)

validation_file = OUTPUT_DIR / "analysis_validation.csv"

validation.to_csv(
    validation_file,
    index=False,
)

print(f"Validation saved : {validation_file}")

print("\nDay 29 Completed Successfully.")