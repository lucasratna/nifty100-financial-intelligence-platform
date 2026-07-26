import streamlit as st
import pandas as pd

from utils.api import (
    get_companies,
    get_valuation
)

from components.navbar import navbar
from components.sidebar import build_sidebar
from components.footer import footer

st.set_page_config(
    page_title="Valuation",
    page_icon="💰",
    layout="wide"
)

navbar()
build_sidebar()

st.title("💰 Company Valuation")
st.caption("View key valuation metrics for any company.")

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

with st.spinner("Loading valuation..."):
    valuation = get_valuation(company_id)

st.divider()

# ---------------- Header ----------------

st.subheader(selected)

st.caption("Fundamental Valuation Overview")

st.divider()

# ---------------- KPI Cards ----------------

c1, c2, c3, c4 = st.columns(4)

c1.metric(
    "Book Value",
    valuation["book_value"]
)

c2.metric(
    "Face Value",
    valuation["face_value"]
)

c3.metric(
    "ROE",
    f'{valuation["roe_percentage"]}%'
)

c4.metric(
    "ROCE",
    f'{valuation["roce_percentage"]}%'
)

st.divider()

# ---------------- Company Rating ----------------

score = valuation.get("overall_score", 0)

st.subheader("Overall Rating")

st.progress(
    min(int(score), 100)
)

st.metric(
    "Company Score",
    score
)

if score >= 80:
    st.success("🟢 Strong Fundamentals")

elif score >= 60:
    st.info("🟡 Moderate Fundamentals")

else:
    st.warning("🔴 Weak Fundamentals")

st.divider()

# ---------------- Raw Data ----------------

with st.expander("View Complete Valuation Data"):

    st.json(valuation)

footer()