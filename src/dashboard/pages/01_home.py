import streamlit as st
import plotly.express as px

from utils.db import (
    get_dashboard_summary,
    get_sector_distribution,
    get_top_companies,
)

st.set_page_config(page_title="Home", layout="wide")

st.title("📊 Nifty 100 Financial Intelligence Platform")

# ============================
# Sidebar
# ============================

year = st.sidebar.selectbox(
    "Financial Year",
    [
        "Mar 2024",
        "Mar 2023",
        "Mar 2022",
        "Mar 2021",
        "Mar 2020",
        "Mar 2019",
    ],
)

summary = get_dashboard_summary(year)

# ============================
# KPI CARDS
# ============================

c1, c2, c3 = st.columns(3)

with c1:
    st.metric(
        "Average ROE",
        f"{summary['avg_roe']:.2f}%"
        if summary["avg_roe"] is not None
        else "N/A",
    )

with c2:
    st.metric(
        "Average Revenue CAGR",
        f"{summary['avg_revenue_cagr']:.2f}%"
        if summary["avg_revenue_cagr"] is not None
        else "N/A",
    )

with c3:
    st.metric(
        "Debt Free Companies",
        int(summary["debt_free"])
        if summary["debt_free"] is not None
        else 0,
    )

c4, c5 = st.columns(2)

with c4:
    st.metric(
        "Total Companies",
        int(summary["total_companies"]),
    )

with c5:
    st.metric(
        "Average Debt/Equity",
        f"{summary['avg_de']:.2f}"
        if summary["avg_de"] is not None
        else "N/A",
    )

st.divider()

# ============================
# DONUT CHART
# ============================

sector_df = get_sector_distribution()

fig = px.pie(
    sector_df,
    names="broad_sector",
    values="company_count",
    hole=0.55,
    title="Sector Distribution",
)

st.plotly_chart(fig, use_container_width=True)

st.divider()

# ============================
# TOP COMPANIES
# ============================

st.subheader("🏆 Top Quality Companies")

top = get_top_companies()

st.dataframe(
    top,
    use_container_width=True,
    hide_index=True,
)