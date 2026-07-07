import os
from openpyxl import load_workbook
from openpyxl.styles import PatternFill, Font, Alignment
from openpyxl.utils import get_column_letter
import pandas as pd

from src.screener.engine import ScreenerEngine

OUTPUT_FILE = "output/screener_output.xlsx"

os.makedirs("output", exist_ok=True)

engine = ScreenerEngine()

PRESETS = [
    "quality_compounder",
    "value_pick",
    "growth_accelerator",
    "dividend_champion",
    "debt_free_bluechip",
    "turnaround_watch",
]

# ==========================================================
# Export Workbook
# ==========================================================

with pd.ExcelWriter(
    OUTPUT_FILE,
    engine="openpyxl",
) as writer:

    for preset in PRESETS:

        df = engine.run_preset(preset)

        df.to_excel(
            writer,
            sheet_name=preset[:31],
            index=False,
        )

engine.close()

# ==========================================================
# Formatting
# ==========================================================

wb = load_workbook(OUTPUT_FILE)

header_fill = PatternFill(
    fill_type="solid",
    start_color="4F81BD",
    end_color="4F81BD",
)

header_font = Font(
    color="FFFFFF",
    bold=True,
)

green_fill = PatternFill(
    fill_type="solid",
    start_color="C6EFCE",
    end_color="C6EFCE",
)

red_fill = PatternFill(
    fill_type="solid",
    start_color="FFC7CE",
    end_color="FFC7CE",
)

for sheet in wb.worksheets:

    # ----------------------------
    # Header
    # ----------------------------

    for cell in sheet[1]:

        cell.fill = header_fill
        cell.font = header_font
        cell.alignment = Alignment(
            horizontal="center",
            vertical="center",
        )

    # ----------------------------
    # Freeze
    # ----------------------------

    sheet.freeze_panes = "A2"

    # ----------------------------
    # Filters
    # ----------------------------

    sheet.auto_filter.ref = sheet.dimensions

    # ----------------------------
    # Auto Width
    # ----------------------------

    for column in sheet.columns:

        max_length = 0

        letter = get_column_letter(column[0].column)

        for cell in column:

            try:

                if len(str(cell.value)) > max_length:
                    max_length = len(str(cell.value))

            except:

                pass

        sheet.column_dimensions[
            letter
        ].width = min(max_length + 2, 25)

    # ======================================================
    # Highlight Composite Score
    # ======================================================

    headers = [
        c.value
        for c in sheet[1]
    ]

    if "composite_quality_score" in headers:

        score_col = headers.index(
            "composite_quality_score"
        ) + 1

        for row in range(2, sheet.max_row + 1):

            value = sheet.cell(
                row=row,
                column=score_col,
            ).value

            if value is None:
                continue

            if value >= 70:

                sheet.cell(
                    row=row,
                    column=score_col,
                ).fill = green_fill

            elif value < 40:

                sheet.cell(
                    row=row,
                    column=score_col,
                ).fill = red_fill

wb.save(OUTPUT_FILE)

print("=" * 50)
print("SCREENER OUTPUT GENERATED")
print("=" * 50)
print(OUTPUT_FILE)