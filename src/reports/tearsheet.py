import os
import sqlite3
import pandas as pd
import matplotlib.pyplot as plt

from pathlib import Path

from reportlab.platypus import (
    SimpleDocTemplate,
    Paragraph,
    Spacer,
    Image,
    Table,
    TableStyle,
    PageBreak
)

from reportlab.lib.styles import getSampleStyleSheet
from reportlab.lib.pagesizes import A4
from reportlab.lib.units import inch
from reportlab.lib import colors


# ==========================================
# PROJECT PATHS
# ==========================================

BASE_DIR = Path(__file__).resolve().parents[2]

DB_PATH = BASE_DIR / "nifty100.db"

REPORT_DIR = BASE_DIR / "reports" / "tearsheets"

CHART_DIR = BASE_DIR / "output" / "charts"


REPORT_DIR.mkdir(
    parents=True,
    exist_ok=True
)

if CHART_DIR.exists() and CHART_DIR.is_file():
    CHART_DIR.unlink()

CHART_DIR.mkdir(
    parents=True,
    exist_ok=True
)


# ==========================================
# DATABASE CONNECTION
# ==========================================

conn = sqlite3.connect(DB_PATH)


# ==========================================
# REPORT STYLE
# ==========================================

styles = getSampleStyleSheet()


print("="*50)
print("NIFTY100 TEARSHEET GENERATOR")
print("=" * 50)
# ==========================================
# CHART FUNCTIONS
# ==========================================

def create_revenue_chart(df, company):
    plt.figure(figsize=(6,3))

    plt.bar(
        df["year"],
        df["sales"],
    )

    plt.title("Revenue Trend")
    plt.xticks(rotation=45, fontsize=7)
    plt.tight_layout()

    file = CHART_DIR / f"{company}_revenue.png"

    plt.savefig(file)

    plt.close()

    return file


def create_profit_chart(df, company):

    plt.figure(figsize=(6,3))

    plt.bar(
        df["year"],
        df["net_profit"],
    )

    plt.title("Net Profit Trend")

    plt.xticks(rotation=45, fontsize=7)

    plt.tight_layout()

    file = CHART_DIR / f"{company}_profit.png"

    plt.savefig(file)

    plt.close()

    return file


def create_roe_chart(df, company):

    plt.figure(figsize=(6,3))

    plt.plot(
        df["year"],
        df["return_on_equity_pct"],
        marker="o",
        linewidth=2,
        label="ROE",
    )

    plt.plot(
        df["year"],
        df["return_on_capital_employed_pct"],
        marker="s",
        linewidth=2,
        label="ROCE",
    )

    plt.legend()

    plt.title("ROE vs ROCE")

    plt.xticks(rotation=45, fontsize=7)

    plt.tight_layout()

    file = CHART_DIR / f"{company}_roe.png"

    plt.savefig(file)

    plt.close()

    return file


# ==========================================
# KPI TABLE
# ==========================================

def build_kpi_table(latest):

    latest = latest.fillna(0)

    cards = [

        ["ROE", f"{latest['return_on_equity_pct']:.2f}%"],

        ["ROCE", f"{latest['return_on_capital_employed_pct']:.2f}%"],

        ["Debt / Equity", f"{latest['debt_to_equity']:.2f}"],

        ["Interest Coverage", f"{latest['interest_coverage']:.2f}"],

        ["Free Cash Flow", f"{latest['free_cash_flow']:.0f}"],

        ["Capital Pattern", latest["capital_pattern"]],

    ]

    table = Table(
        cards,
        colWidths=[2.8*inch,1.5*inch],
    )

    table.setStyle(

        TableStyle(

            [

                ("GRID",(0,0),(-1,-1),0.4,colors.grey),

                ("BACKGROUND",(0,0),(0,-1),colors.lightblue),

                ("BACKGROUND",(1,0),(1,-1),colors.whitesmoke),

                ("FONTNAME",(0,0),(-1,-1),"Helvetica-Bold"),

                ("BOTTOMPADDING",(0,0),(-1,-1),8),

                ("TOPPADDING",(0,0),(-1,-1),8),

            ]

        )

    )

    return table
    # ==========================================
# LOAD ALL COMPANIES
# ==========================================

companies = pd.read_sql(
    """
    SELECT
        id,
        company_name
    FROM companies
    ORDER BY id
    """,
    conn,
)

print()

print("="*60)

print("Companies Found :", len(companies))

print("="*60)

generated = 0

skipped = []

for _, company in companies.iterrows():

    COMPANY = company["id"]

    COMPANY_NAME = company["company_name"]

    print()

    print(f"Generating {COMPANY}")

    # -----------------------------
    # Load Ratios
    # -----------------------------

    ratios = pd.read_sql(

        f"""
        SELECT *
        FROM financial_ratios_final
        WHERE company_id='{COMPANY}'
        ORDER BY year
        """,

        conn,

    )

    # -----------------------------
    # Profit & Loss
    # -----------------------------

    pl = pd.read_sql(

        f"""
        SELECT *
        FROM profitandloss
        WHERE company_id='{COMPANY}'
        ORDER BY year
        """,

        conn,

    )

    # -----------------------------
    # Cashflow
    # -----------------------------

    cash = pd.read_sql(

        f"""
        SELECT *
        FROM cashflow
        WHERE company_id='{COMPANY}'
        ORDER BY year
        """,

        conn,

    )
    ratios = ratios.fillna(0)
    pl = pl.fillna(0)
    cash = cash.fillna(0)


    if len(ratios) < 3:

        skipped.append(COMPANY)

        print("Skipped")

        continue

    latest = ratios.iloc[-1]

    generated += 1
        # ==========================================
    # Generate Charts
    # ==========================================

    revenue_chart = create_revenue_chart(pl, COMPANY)

    profit_chart = create_profit_chart(pl, COMPANY)

    roe_chart = create_roe_chart(ratios, COMPANY)

    # ==========================================
    # PDF FILE
    # ==========================================

    pdf = REPORT_DIR / f"{COMPANY}_tearsheet.pdf"

    doc = SimpleDocTemplate(
        str(pdf),
        pagesize=A4,
    )

    story = []

    # ==========================================
    # Header
    # ==========================================

    header = Table(
        [
            [
                Paragraph(
                    f"<font color='white'><b>{COMPANY_NAME}</b></font>",
                    styles["Title"],
                )
            ]
        ],
        colWidths=[7.2 * inch],
    )

    header.setStyle(
        TableStyle(
            [
                ("BACKGROUND", (0, 0), (-1, -1), colors.darkblue),
                ("BOTTOMPADDING", (0, 0), (-1, -1), 12),
                ("TOPPADDING", (0, 0), (-1, -1), 12),
                ("LEFTPADDING", (0, 0), (-1, -1), 10),
            ]
        )
    )

    story.append(header)

    story.append(Spacer(1, 0.25 * inch))

    # ==========================================
    # KPI TABLE
    # ==========================================

    story.append(build_kpi_table(latest))

    story.append(Spacer(1, 0.3 * inch))

    # ==========================================
    # Revenue Chart
    # ==========================================

    story.append(
        Paragraph(
            "<b>Revenue Trend</b>",
            styles["Heading2"],
        )
    )

    story.append(
        Image(
            str(revenue_chart),
            width=6 * inch,
            height=3 * inch,
        )
    )

    story.append(Spacer(1, 0.25 * inch))

    # ==========================================
    # Net Profit
    # ==========================================

    story.append(
        Paragraph(
            "<b>Net Profit Trend</b>",
            styles["Heading2"],
        )
    )

    story.append(
        Image(
            str(profit_chart),
            width=6 * inch,
            height=3 * inch,
        )
    )

    story.append(Spacer(1, 0.25 * inch))

    # ==========================================
    # ROE
    # ==========================================

    story.append(
        Paragraph(
            "<b>ROE vs ROCE</b>",
            styles["Heading2"],
        )
    )

    story.append(
        Image(
            str(roe_chart),
            width=6 * inch,
            height=3 * inch,
        )
    )

    story.append(PageBreak())
        # ==========================================
    # Pros & Cons
    # ==========================================

    try:

        pros_cons = pd.read_csv(
            BASE_DIR / "output" / "pros_cons_generated.csv"
        )

        company_pc = pros_cons[
            pros_cons["company_id"] == COMPANY
        ]

        pros = company_pc[
            company_pc["type"] == "pro"
        ].head(5)

        cons = company_pc[
            company_pc["type"] == "con"
        ].head(5)

    except Exception:

        pros = pd.DataFrame()

        cons = pd.DataFrame()

    story.append(
        Paragraph(
            "<font color='green'><b>Pros</b></font>",
            styles["Heading2"],
        )
    )

    for _, row in pros.iterrows():

        story.append(
            Paragraph(
                "• " + str(row["text"]),
                styles["BodyText"],
            )
        )

    story.append(Spacer(1, 0.25 * inch))

    story.append(
        Paragraph(
            "<font color='red'><b>Cons</b></font>",
            styles["Heading2"],
        )
    )

    for _, row in cons.iterrows():

        story.append(
            Paragraph(
                "• " + str(row["text"]),
                styles["BodyText"],
            )
        )

    story.append(Spacer(1, 0.35 * inch))

    # ==========================================
    # Capital Allocation Badge
    # ==========================================

    badge = Table(
        [
            [
                Paragraph(
                    f"<b>Capital Allocation :</b> {latest['capital_pattern']}",
                    styles["Heading3"],
                )
            ]
        ],
        colWidths=[6.8 * inch],
    )

    badge.setStyle(
        TableStyle(
            [
                ("BACKGROUND", (0, 0), (-1, -1), colors.lightgrey),
                ("BOX", (0, 0), (-1, -1), 1, colors.black),
                ("BOTTOMPADDING", (0, 0), (-1, -1), 8),
                ("TOPPADDING", (0, 0), (-1, -1), 8),
                ("LEFTPADDING", (0, 0), (-1, -1), 8),
            ]
        )
    )

    story.append(badge)

    doc.build(story)

    print(f"Generated : {COMPANY}")
    # ==========================================
# SAVE SKIPPED COMPANIES
# ==========================================

if skipped:

    skipped_df = pd.DataFrame(
        {
            "company_id": skipped
        }
    )

    skipped_df.to_csv(
        BASE_DIR / "output" / "skipped_tearsheets.csv",
        index=False,
    )

else:

    pd.DataFrame(columns=["company_id"]).to_csv(
        BASE_DIR / "output" / "skipped_tearsheets.csv",
        index=False,
    )


print()

print("=" * 60)

print("BATCH PDF GENERATION COMPLETED")

print("=" * 60)

print(f"Generated : {generated}")

print(f"Skipped   : {len(skipped)}")

print(f"PDF Folder : {REPORT_DIR}")

print("=" * 60)
# ==========================================
# CLOSE DATABASE
# ==========================================

conn.close()

print()
print("Database connection closed.")

print()
print("Sprint 5 - Day 33 Completed Successfully")