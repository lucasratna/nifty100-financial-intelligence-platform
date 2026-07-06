import os

import pandas as pd

from openpyxl.styles import PatternFill

from src.screener.engine import ScreenerEngine


OUTPUT_FOLDER = "output"

os.makedirs(OUTPUT_FOLDER, exist_ok=True)

OUTPUT_FILE = os.path.join(
    OUTPUT_FOLDER,
    "screener_output.xlsx"
)

engine = ScreenerEngine()

presets = [

    "quality_compounder",
    "value_pick",
    "growth_accelerator",
    "dividend_champion",
    "debt_free_bluechip",
    "turnaround_watch",

]

green = PatternFill(
    start_color="C6EFCE",
    end_color="C6EFCE",
    fill_type="solid",
)

with pd.ExcelWriter(
    OUTPUT_FILE,
    engine="openpyxl",
) as writer:

    for preset in presets:

        df = engine.apply_filters(preset)

        df.to_excel(
            writer,
            sheet_name=preset[:31],
            index=False,
        )

        worksheet = writer.sheets[preset[:31]]

        score_col = None

        for cell in worksheet[1]:

            if cell.value == "composite_quality_score":

                score_col = cell.column_letter
                break

        if score_col:

            for row in range(2, worksheet.max_row + 1):

                value = worksheet[f"{score_col}{row}"].value

                if value is not None and value >= 70:

                    worksheet[f"{score_col}{row}"].fill = green

engine.close()

print("\n=================================")
print(" screener_output.xlsx Created")
print("=================================")

print(f"\nLocation : {OUTPUT_FILE}")