import io

import streamlit as st
import pandas as pd

from reportlab.platypus import (
    SimpleDocTemplate,
    Paragraph
)

from reportlab.lib.styles import getSampleStyleSheet

from utils.api import (
    get_companies,
    get_report
)

from components.navbar import navbar
from components.sidebar import build_sidebar
from components.footer import footer

st.set_page_config(
    page_title="Report Generator",
    page_icon="📝",
    layout="wide"
)

navbar()
build_sidebar()

st.title("📄 Company Report Generator")
st.caption("Generate downloadable company reports.")

# -----------------------------------
# Company Selection
# -----------------------------------

with st.spinner("Loading companies..."):
    companies = pd.DataFrame(get_companies())

selected = st.selectbox(
    "Select Company",
    companies["company_name"]
)

company_id = companies.loc[
    companies["company_name"] == selected,
    "id"
].iloc[0]

# -----------------------------------
# Fetch Report
# -----------------------------------

with st.spinner("Generating Report..."):
    report = get_report(company_id)

st.divider()

st.subheader(report["company_name"])

# -----------------------------------
# KPI Cards
# -----------------------------------

c1, c2, c3 = st.columns(3)

c1.metric(
    "ROE",
    f'{report["roe_percentage"]}%'
)

c2.metric(
    "ROCE",
    f'{report["roce_percentage"]}%'
)

c3.metric(
    "Current Price",
    report["current_price"]
)

c4, c5, c6 = st.columns(3)

c4.metric(
    "Book Value",
    report["book_value"]
)

c5.metric(
    "Face Value",
    report["face_value"]
)

c6.metric(
    "P/E Ratio",
    report["stock_pe"]
)

st.divider()

# -----------------------------------
# Company Details
# -----------------------------------

st.subheader("Company Overview")

st.write(f"**Market Cap:** {report['market_cap']}")
st.write(f"**Dividend Yield:** {report['dividend_yield']}%")

st.divider()

# -----------------------------------
# PDF Generation
# -----------------------------------

buffer = io.BytesIO()

doc = SimpleDocTemplate(buffer)

styles = getSampleStyleSheet()

story = []

story.append(
    Paragraph(
        "Nifty100 Financial Intelligence Platform",
        styles["Title"]
    )
)

story.append(
    Paragraph(
        f"<b>Company:</b> {report['company_name']}",
        styles["Heading2"]
    )
)

fields = [
    ("ROE", f"{report['roe_percentage']}%"),
    ("ROCE", f"{report['roce_percentage']}%"),
    ("Current Price", report["current_price"]),
    ("Book Value", report["book_value"]),
    ("Face Value", report["face_value"]),
    ("P/E Ratio", report["stock_pe"]),
    ("Market Cap", report["market_cap"]),
    ("Dividend Yield", f"{report['dividend_yield']}%"),
]

for label, value in fields:

    story.append(
        Paragraph(
            f"<b>{label}:</b> {value}",
            styles["Normal"]
        )
    )

doc.build(story)

buffer.seek(0)

st.download_button(
    label="📥 Download PDF Report",
    data=buffer,
    file_name=f"{report['company_name']}_Report.pdf",
    mime="application/pdf"
)

footer()