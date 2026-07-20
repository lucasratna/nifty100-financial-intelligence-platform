import sqlite3
from pathlib import Path

import pandas as pd

from reportlab.lib import colors
from reportlab.lib.styles import getSampleStyleSheet
from reportlab.lib.units import inch
from reportlab.platypus import (
    SimpleDocTemplate,
    Paragraph,
    Spacer,
    Table,
    TableStyle,
)

# ==========================================
# PATHS
# ==========================================

BASE_DIR = Path(__file__).resolve().parents[2]

DB = BASE_DIR / "nifty100.db"

REPORT_DIR = BASE_DIR / "reports" / "sector"

REPORT_DIR.mkdir(parents=True, exist_ok=True)

styles = getSampleStyleSheet()

# ==========================================
# DATABASE
# ==========================================

conn = sqlite3.connect(DB)

print("=" * 60)
print("SECTOR REPORT GENERATOR")
print("=" * 60)

companies = pd.read_sql(
    """
    SELECT
        c.id,
        c.company_name,
        MAX(s.broad_sector) AS broad_sector
    FROM companies c
    LEFT JOIN sectors s
        ON c.id = s.company_id
    GROUP BY c.id, c.company_name
    ORDER BY c.company_name
    """,
    conn,
)
ratios = pd.read_sql(
    """
    SELECT *
    FROM financial_ratios_final
    """,
    conn,
)

companies = companies.fillna("Unknown")
ratios = ratios.fillna(0)

print()

print("Companies :", len(companies))

print("Financial Ratio Rows :", len(ratios))

print()

print("Sectors")

print(companies["broad_sector"].unique())
# ==========================================
# BUILD KPI TABLE
# ==========================================

def build_sector_table(df):

    latest = (
        df.sort_values("year")
          .groupby("company_id")
          .tail(1)
          .copy()
    )

    cols = [
        "company_id",
        "return_on_equity_pct",
        "return_on_capital_employed_pct",
        "debt_to_equity",
        "free_cash_flow",
        "capital_pattern",
    ]

    latest = latest[cols].fillna(0)

    table_data = [[
        "Company",
        "ROE",
        "ROCE",
        "Debt/Equity",
        "FCF",
        "Capital Pattern",
    ]]

    for _, row in latest.iterrows():

        table_data.append([
            row["company_id"],
            f"{row['return_on_equity_pct']:.2f}",
            f"{row['return_on_capital_employed_pct']:.2f}",
            f"{row['debt_to_equity']:.2f}",
            f"{row['free_cash_flow']:.0f}",
            str(row["capital_pattern"]),
        ])

    table = Table(table_data, repeatRows=1)

    table.setStyle(
        TableStyle([
            ("BACKGROUND", (0, 0), (-1, 0), colors.darkblue),
            ("TEXTCOLOR", (0, 0), (-1, 0), colors.white),
            ("GRID", (0, 0), (-1, -1), 0.5, colors.grey),
            ("FONTNAME", (0, 0), (-1, 0), "Helvetica-Bold"),
            ("FONTSIZE", (0, 0), (-1, -1), 8),
            ("BOTTOMPADDING", (0, 0), (-1, 0), 8),
        ])
    )

    return table
    # ==========================================
# GENERATE REPORTS
# ==========================================

print()
print("=" * 60)
print("Generating Sector Reports...")
print("=" * 60)

sector_count = 0

for sector in sorted(companies["broad_sector"].dropna().unique()):

    print(f"Generating {sector}")

    sector_companies = companies.loc[
        companies["broad_sector"] == sector,
        "id",
    ]

    sector_ratios = ratios.loc[
        ratios["company_id"].isin(sector_companies)
    ].copy()

    if sector_ratios.empty:
        print("Skipped")
        continue

    pdf_path = REPORT_DIR / f"{sector}_report.pdf"

    doc = SimpleDocTemplate(
        str(pdf_path),
        pagesize=(8.27 * inch, 11.69 * inch),
    )

    story = []

    story.append(
        Paragraph(
            f"<b>{sector} Sector Report</b>",
            styles["Title"],
        )
    )

    story.append(Spacer(1, 0.2 * inch))

    latest = (
        sector_ratios.sort_values("year")
                     .groupby("company_id")
                     .tail(1)
    )

    story.append(
        Paragraph(
            f"Companies : {len(latest)}",
            styles["Normal"],
        )
    )

    story.append(
        Paragraph(
            f"Median ROE : {latest['return_on_equity_pct'].median():.2f}%",
            styles["Normal"],
        )
    )

    story.append(
        Paragraph(
            f"Median ROCE : {latest['return_on_capital_employed_pct'].median():.2f}%",
            styles["Normal"],
        )
    )

    story.append(Spacer(1, 0.2 * inch))

    story.append(build_sector_table(sector_ratios))

    doc.build(story)

    sector_count += 1

    print(f"Generated : {pdf_path.name}")
    # ==========================================
# FINISH
# ==========================================

conn.close()

print()
print("=" * 60)
print("DAY 34 COMPLETED")
print("=" * 60)

print(f"Sector Reports Generated : {sector_count}")

print(f"Output Folder : {REPORT_DIR}")

print()

print("Database connection closed.")