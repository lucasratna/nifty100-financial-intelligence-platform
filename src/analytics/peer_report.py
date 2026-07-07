import sqlite3
from pathlib import Path

import pandas as pd

from openpyxl import Workbook
from openpyxl.styles import PatternFill, Font
from openpyxl.utils import get_column_letter

from src.screener.scoring import calculate_quality_score

DB = "nifty100.db"

OUTPUT_DIR = Path("output")
OUTPUT_DIR.mkdir(exist_ok=True)

OUTPUT_FILE = OUTPUT_DIR / "peer_comparison.xlsx"

# ----------------------------------------------------
# Connect Database
# ----------------------------------------------------

conn = sqlite3.connect(DB)

peer_groups = pd.read_sql(
    """
    SELECT *
    FROM peer_groups
    """,
    conn,
)

percentiles = pd.read_sql(
    """
    SELECT *
    FROM peer_percentiles
    """,
    conn,
)

financials = pd.read_sql(
    """
    SELECT *
    FROM financial_ratios_final
    """,
    conn,
)

companies = pd.read_sql(
    """
    SELECT
        id,
        company_name
    FROM companies
    """,
    conn,
)

conn.close()

# ----------------------------------------------------
# Keep Latest Financial Year
# ----------------------------------------------------

financials = (
    financials
    .sort_values("year")
    .groupby("company_id")
    .tail(1)
)

# ----------------------------------------------------
# Merge Company Name
# ----------------------------------------------------

financials = financials.merge(
    companies,
    left_on="company_id",
    right_on="id",
    how="left"
)

financials.drop(columns=["id"], inplace=True)

# ----------------------------------------------------
# Merge Peer Group
# ----------------------------------------------------

financials = financials.merge(
    peer_groups[
        [
            "company_id",
            "peer_group_name",
            "is_benchmark",
        ]
    ],
    on="company_id",
    how="left",
)

# ----------------------------------------------------
# Metrics
# ----------------------------------------------------

METRICS = [

    "composite_quality_score",

    "return_on_equity_pct",
    "return_on_capital_employed_pct",
    "net_profit_margin_pct",

    "debt_to_equity",

    "interest_coverage",

    "asset_turnover",

    "free_cash_flow",

    "revenue_cagr_5yr",

    "pat_cagr_5yr",

    "eps_cagr_5yr",

]

# ----------------------------------------------------
# Excel Formatting
# ----------------------------------------------------

GREEN = PatternFill(
    fill_type="solid",
    start_color="C6EFCE"
)

YELLOW = PatternFill(
    fill_type="solid",
    start_color="FFEB9C"
)

RED = PatternFill(
    fill_type="solid",
    start_color="FFC7CE"
)

GOLD = PatternFill(
    fill_type="solid",
    start_color="FFD966"
)

HEADER = PatternFill(
    fill_type="solid",
    start_color="4F81BD"
)

HEADER_FONT = Font(
    bold=True,
    color="FFFFFF"
)

# ----------------------------------------------------
# Workbook
# ----------------------------------------------------

wb = Workbook()

default = wb.active
wb.remove(default)

print("=" * 50)
print("Creating Peer Comparison Workbook")
print("=" * 50)
# ----------------------------------------------------
# Create one worksheet for each peer group
# ----------------------------------------------------

peer_group_names = sorted(
    peer_groups["peer_group_name"]
    .dropna()
    .unique()
)

for group in peer_group_names:

    print(f"Processing {group}...")

    ws = wb.create_sheet(title=group[:31])

    # ----------------------------------------
    # Header
    # ----------------------------------------

    headers = [
        "Company ID",
        "Company Name",
        "Benchmark",
    ]

    headers.extend(METRICS)

    headers.extend(
        [
            metric + "_percentile"
            for metric in METRICS
        ]
    )

    for col, header in enumerate(headers, start=1):

        cell = ws.cell(
            row=1,
            column=col,
            value=header,
        )

        cell.fill = HEADER
        cell.font = HEADER_FONT

      # ----------------------------------------
    # Companies in this peer group
    # ----------------------------------------

    group_df = financials[
        financials["peer_group_name"] == group
    ].copy()

    # ----------------------------------------
    # Calculate Composite Quality Score
    # ----------------------------------------

    group_df = calculate_quality_score(group_df)

    # ----------------------------------------
    # Sort by Composite Score
    # ----------------------------------------

    group_df = group_df.sort_values(
        "composite_quality_score",
        ascending=False,
        na_position="last",
    )

    # ----------------------------------------
    # Keep Benchmark Company on Top
    # ----------------------------------------

    benchmark = group_df[
        group_df["is_benchmark"] == 1
    ]

    others = group_df[
        group_df["is_benchmark"] != 1
    ]

    group_df = pd.concat(
        [benchmark, others],
        ignore_index=True,
    )

    row_num = 2

    for _, company in group_df.iterrows():

        ws.cell(row_num, 1).value = company["company_id"]

        ws.cell(row_num, 2).value = company["company_name"]

        ws.cell(row_num, 3).value = (
            "Yes"
            if company["is_benchmark"] == 1
            else ""
        )

        # -------------------------
        # Percentiles
        # -------------------------

        pct = percentiles[
            (
                percentiles["company_id"]
                == company["company_id"]
            )
            &
            (
                percentiles["peer_group_name"]
                == group
            )
            &
            (
                percentiles["year"]
                == company["year"]
            )
        ]

        pct_dict = (
            pct.set_index("metric")[
                "percentile_rank"
            ]
            .to_dict()
        )

        start_col = 4 + len(METRICS)

        for i, metric in enumerate(METRICS):

            ws.cell(
                row=row_num,
                column=start_col + i,
            ).value = round(
                pct_dict.get(metric, 0),
                2,
            )

        row_num += 1
    # ----------------------------------------------------
    # Conditional Formatting
    # ----------------------------------------------------

    percentile_start = 4 + len(METRICS)

    for row in range(2, row_num):

        # Highlight benchmark row
        if ws.cell(row, 3).value == "Yes":

            for col in range(1, len(headers) + 1):
                ws.cell(row, col).fill = GOLD

        # Colour percentile columns
        for col in range(
            percentile_start,
            percentile_start + len(METRICS),
        ):

            value = ws.cell(row, col).value

            if value is None:
                continue

            if value >= 75:
                ws.cell(row, col).fill = GREEN

            elif value <= 25:
                ws.cell(row, col).fill = RED

            else:
                ws.cell(row, col).fill = YELLOW

    # ----------------------------------------------------
    # Median Row
    # ----------------------------------------------------

    median_row = row_num + 1

    ws.cell(
        median_row,
        1,
        "Peer Median",
    )

    ws.cell(
        median_row,
        1,
    ).font = Font(bold=True)

    # Median for metrics
    for i, metric in enumerate(METRICS):

        median_value = group_df[metric].median()

        ws.cell(
            median_row,
            4 + i,
            round(median_value, 2)
            if pd.notna(median_value)
            else None,
        )

    # Median for percentile columns
    for i, metric in enumerate(METRICS):

        values = []

        for row in range(2, row_num):

            value = ws.cell(
                row,
                percentile_start + i,
            ).value

            if value is not None:
                values.append(value)

        if values:

            ws.cell(
                median_row,
                percentile_start + i,
                round(
                    float(pd.Series(values).median()),
                    2,
                ),
            )

    # ----------------------------------------------------
    # Auto Width
    # ----------------------------------------------------

    for column in ws.columns:

        max_length = 0

        column_letter = get_column_letter(
            column[0].column
        )

        for cell in column:

            try:

                if cell.value is not None:

                    max_length = max(
                        max_length,
                        len(str(cell.value)),
                    )

            except Exception:
                pass

        ws.column_dimensions[
            column_letter
        ].width = max_length + 3

    print(f"✓ {group} completed")
    # ----------------------------------------------------
# Save Workbook
# ----------------------------------------------------

OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

output_file = OUTPUT_DIR / "peer_comparison.xlsx"

wb.save(output_file)

print("\n======================================")
print(" Peer Comparison Report Generated")
print("======================================")

print(f"\nOutput File : {output_file}")

print(f"Sheets Created : {len(wb.sheetnames)}")

print("\nPeer Groups:")

for sheet in wb.sheetnames:
    print(f"  • {sheet}")

print("\nDone.")
