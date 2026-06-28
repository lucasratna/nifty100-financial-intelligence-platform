import os
import pandas as pd

OUTPUT_FOLDER = "output"

summary = []

# Read every DQ CSV file
for file in sorted(os.listdir(OUTPUT_FOLDER)):

    if file.startswith("dq") and file.endswith(".csv"):

        path = os.path.join(OUTPUT_FOLDER, file)

        df = pd.read_csv(path)

        summary.append({

            "Validation File": file,
            "Rows in Report": len(df),
            "Columns": len(df.columns)

        })

summary_df = pd.DataFrame(summary)

print("\n========== DQ-16 Summary ==========\n")
print(summary_df)

summary_df.to_csv(
    os.path.join(OUTPUT_FOLDER, "dq16_summary.csv"),
    index=False
)

print("\n✅ dq16_summary.csv created successfully.")