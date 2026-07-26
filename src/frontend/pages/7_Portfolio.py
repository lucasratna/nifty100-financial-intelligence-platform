import streamlit as st
import pandas as pd
import plotly.express as px

from utils.api import get_portfolio

from components.navbar import navbar
from components.sidebar import build_sidebar
from components.footer import footer

st.set_page_config(
    page_title="Portfolio",
    page_icon="📈",
    layout="wide"
)

navbar()
build_sidebar()

st.title("📈 Portfolio Dashboard")
st.caption("Portfolio performance and company score analysis.")

with st.spinner("Loading portfolio..."):
    portfolio = pd.DataFrame(get_portfolio())

if portfolio.empty:
    st.warning("No portfolio data available.")
    footer()
    st.stop()

# ==============================
# Clean numeric columns
# ==============================

numeric_cols = [
    "book_value",
    "roce_percentage",
    "roe_percentage",
    "overall_score"
]

for col in numeric_cols:
    portfolio[col] = pd.to_numeric(
        portfolio[col],
        errors="coerce"
    )

portfolio = portfolio.dropna(subset=numeric_cols)

# ==============================
# KPI Section
# ==============================

c1, c2, c3 = st.columns(3)

c1.metric(
    "Companies",
    len(portfolio)
)

c2.metric(
    "Average ROE",
    f"{portfolio['roe_percentage'].mean():.2f}%"
)

c3.metric(
    "Average Score",
    f"{portfolio['overall_score'].mean():.2f}"
)

st.divider()

# ==============================
# Portfolio Table
# ==============================

st.subheader("Portfolio Holdings")

st.dataframe(
    portfolio,
    width="stretch",
    hide_index=True
)

st.divider()

# ==============================
# Charts
# ==============================

tab1, tab2 = st.tabs([
    "📊 Scores",
    "📈 Analytics"
])

with tab1:

    left, right = st.columns(2)

    with left:

        fig = px.bar(
            portfolio,
            x="company_name",
            y="overall_score",
            color="overall_score",
            title="Overall Company Score"
        )

        st.plotly_chart(
            fig,
            width="stretch"
        )

    with right:

        fig = px.bar(
            portfolio,
            x="company_name",
            y="roe_percentage",
            color="roe_percentage",
            title="ROE Comparison"
        )

        st.plotly_chart(
            fig,
            width="stretch"
        )

with tab2:

    fig = px.scatter(
        portfolio,
        x="book_value",
        y="roce_percentage",
        color="overall_score",
        hover_name="company_name",
        title="Book Value vs ROCE"
    )

    st.plotly_chart(
        fig,
        width="stretch"
    )

footer()