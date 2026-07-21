import sqlite3
from pathlib import Path

import pandas as pd

from reportlab.lib import colors
from reportlab.lib.styles import getSampleStyleSheet
from reportlab.platypus import (
    SimpleDocTemplate,
    Paragraph,
    Spacer,
    Table,
    TableStyle,
    PageBreak,
)

BASE_DIR = Path(__file__).resolve().parents[2]

DB = BASE_DIR / "nifty100.db"

OUTPUT_DIR = BASE_DIR / "reports" / "portfolio"
OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

PDF_FILE = OUTPUT_DIR / "portfolio_summary.pdf"

styles = getSampleStyleSheet()

conn = sqlite3.connect(DB)

# ---------------------------------------------------
# Load Data
# ---------------------------------------------------

companies = pd.read_sql(
    """
    SELECT
        id,
        company_name
    FROM companies
    ORDER BY company_name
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

pros = pd.read_csv(
    BASE_DIR / "output" / "pros_cons_generated.csv"
)

cash = pd.read_excel(
    BASE_DIR / "output" / "cashflow_intelligence.xlsx"
)

print("Companies :", len(companies))

doc = SimpleDocTemplate(
    str(PDF_FILE),
    rightMargin=25,
    leftMargin=25,
    topMargin=25,
    bottomMargin=25,
)

story = []

print("\nGenerating Portfolio Summary...\n")
# ---------------------------------------------------
# Helper Functions
# ---------------------------------------------------

def trend_arrow(series):

    series = series.dropna()

    if len(series) < 2:
        return "→"

    prev = series.iloc[-2]
    curr = series.iloc[-1]

    if prev == 0:
        return "→"

    change = ((curr - prev) / abs(prev)) * 100

    if change > 2:
        return "↑"
    elif change < -2:
        return "↓"
    else:
        return "→"


def latest_ratios(company):

    df = ratios[ratios.company_id == company]

    if df.empty:
        return None

    return df.sort_values("year").iloc[-1]


def latest_cash(company):

    df = cash[cash.company_id == company]

    if df.empty:
        return None

    return df.iloc[0]


def top_pro(company):

    p = pros[
        (pros.company_id == company)
        &
        (pros.type == "pro")
    ]

    if p.empty:
        return "No major strengths detected."

    return p.iloc[0]["text"]


def top_con(company):

    c = pros[
        (pros.company_id == company)
        &
        (pros.type == "con")
    ]

    if c.empty:
        return "No major risks detected."

    return c.iloc[0]["text"]
    # ---------------------------------------------------
# KPI Table
# ---------------------------------------------------

def build_table(cid, latest, cash_info):

    sector = "N/A"

    if cash_info is not None:

        sector = cash_info.get("broad_sector", "N/A")

    table_data = [

        ["Metric", "Value"],

        [
            "Sector",
            sector,
        ],

        [
            "ROE",
            f"{latest['return_on_equity_pct']:.2f}% "
            + trend_arrow(
                ratios[
                    ratios.company_id == cid
                ]
                .sort_values("year")
                ["return_on_equity_pct"]
            ),
        ],

        [
            "ROCE",
            f"{latest['return_on_capital_employed_pct']:.2f}% "
            + trend_arrow(
                ratios[
                    ratios.company_id == cid
                ]
                .sort_values("year")
                ["return_on_capital_employed_pct"]
            ),
        ],

        [
            "Debt / Equity",
            f"{latest['debt_to_equity']:.2f}",
        ],

        [
            "Interest Coverage",
            f"{latest['interest_coverage']:.2f}",
        ],

        [
            "Revenue CAGR",
            f"{latest['revenue_cagr_5yr']:.2f}%",
        ],

        [
            "PAT CAGR",
            f"{latest['pat_cagr_5yr']:.2f}%",
        ],
    ]

    table = Table(table_data, colWidths=[220, 250])

    table.setStyle(

        TableStyle(

            [

                ("BACKGROUND", (0,0), (-1,0), colors.darkblue),

                ("TEXTCOLOR",(0,0),(-1,0),colors.white),

                ("GRID",(0,0),(-1,-1),0.30,colors.grey),

                ("BACKGROUND",(0,1),(-1,-1),colors.beige),

                ("BOTTOMPADDING",(0,0),(-1,0),8),

                ("WORDWRAP",(0,0),(-1,-1),True),

            ]

        )

    )

    return table
    # ---------------------------------------------------
# Generate Portfolio
# ---------------------------------------------------

for _, company in companies.iterrows():

    cid = company["id"]

    name = company["company_name"]

    latest = latest_ratios(cid)

    cash_info = latest_cash(cid)

    if latest is None:
        continue

    story.append(

        Paragraph(

            f"<b><font size=18>{name}</font></b>",

            styles["Title"],

        )

    )

    story.append(Spacer(1,12))

    story.append(

        build_table(

            cid,

            latest,

            cash_info,

        )

    )

    story.append(Spacer(1, 15))
    # ---------------------------------------------------
# Cash Flow Intelligence
# ---------------------------------------------------

    if cash_info is not None:

        story.append(
            Paragraph(
                "<b>Cash Flow Intelligence</b>",
                styles["Heading2"],
            )
        )

        cash_table = Table(
            [
                ["Metric", "Value"],
                [
                    "CFO Quality",
                    str(cash_info.get("cfo_quality_label", "N/A")),
                ],
                [
                    "CapEx Intensity",
                    f"{float(cash_info.get('capex_intensity_pct',0)):.2f}%",
                ],
                [
                    "Capital Allocation",
                    str(cash_info.get("capital_allocation_label", "N/A")),
                ],
                [
                    "Distress Flag",
                    str(cash_info.get("distress_flag", False)),
                ],
                [
                    "Deleveraging",
                    str(cash_info.get("deleveraging_flag", False)),
                ],
            ],
            colWidths=[220,250],
        )

        cash_table.setStyle(
            TableStyle(
                [
                    ("BACKGROUND",(0,0),(-1,0),colors.darkgreen),
                    ("TEXTCOLOR",(0,0),(-1,0),colors.white),
                    ("GRID",(0,0),(-1,-1),0.25,colors.grey),
                    ("BACKGROUND",(0,1),(-1,-1),colors.whitesmoke),
                    ("BOTTOMPADDING",(0,0),(-1,0),8),
                ]
            )
        )

        story.append(cash_table)

    story.append(Spacer(1, 15))
    # ---------------------------------------------------
# Strengths
# ---------------------------------------------------

    story.append(
        Paragraph(
            "<font color='green'><b>Top Strength</b></font>",
            styles["Heading2"],
        )
    )

    story.append(
        Paragraph(
            top_pro(cid),
            styles["BodyText"],
        )
    )

    story.append(Spacer(1,10))

# ---------------------------------------------------
# Risks
# ---------------------------------------------------

    story.append(
        Paragraph(
            "<font color='red'><b>Top Risk</b></font>",
            styles["Heading2"],
        )
    )

    story.append(
        Paragraph(
            top_con(cid),
            styles["BodyText"],
        )
    )

    story.append(PageBreak())
    # ---------------------------------------------------
# Build PDF
# ---------------------------------------------------

doc.build(story)

conn.close()

print("\n" + "=" * 60)
print("DAY 35 COMPLETED")
print("=" * 60)

print(f"Companies Processed : {len(companies)}")
print(f"Portfolio PDF : {PDF_FILE}")

print("\nSprint 5 Portfolio Summary Generated Successfully.")