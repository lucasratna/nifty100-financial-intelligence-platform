import streamlit as st
import pandas as pd
import plotly.express as px

from utils.db import (
    get_companies,
    get_ratios,
)

st.set_page_config(layout="wide")

st.title("💼 Portfolio Builder")

st.markdown("---")

companies = get_companies()
ratios = get_ratios()

if companies.empty or ratios.empty:
    st.warning("Portfolio data unavailable.")
    st.stop()
    # ==========================================================
# SELECT COMPANIES
# ==========================================================

company_col = (
    "company_name"
    if "company_name" in companies.columns
    else "company_id"
)

selected = st.multiselect(
    "Select Companies",
    companies[company_col].tolist(),
)

if len(selected) == 0:
    st.info("Please select one or more companies.")
    st.stop()

# Merge company master with ratios

if "company_id" not in companies.columns:
    companies = companies.rename(columns={"id": "company_id"})

portfolio = ratios.merge(
    companies,
    on="company_id",
    how="left",
)

portfolio = portfolio[
    portfolio[company_col].isin(selected)
]

st.subheader("📋 Selected Companies")

st.dataframe(
    portfolio,
    width="stretch",
)
# ==========================================================
# PORTFOLIO WEIGHTS
# ==========================================================

st.divider()

st.subheader("⚖ Equal Weight Allocation")

portfolio = portfolio.copy()

weight = round(100 / len(portfolio), 2)

portfolio["Weight (%)"] = weight

allocation = portfolio[
    [company_col, "Weight (%)"]
]

st.dataframe(
    allocation,
    width="stretch",
)

fig = px.pie(
    allocation,
    names=company_col,
    values="Weight (%)",
    hole=0.45,
)

fig.update_layout(
    title="Portfolio Allocation",
)

st.plotly_chart(
    fig,
    width="stretch",
)
# ==========================================================
# PORTFOLIO SUMMARY
# ==========================================================

st.divider()

st.subheader("📊 Portfolio Performance")

col1, col2, col3, col4 = st.columns(4)

with col1:
    if "return_on_equity_pct" in portfolio.columns:
        st.metric(
            "Average ROE",
            f"{portfolio['return_on_equity_pct'].mean():.2f}%"
        )
    else:
        st.metric("Average ROE", "-")

with col2:
    if "debt_to_equity" in portfolio.columns:
        st.metric(
            "Average Debt/Equity",
            f"{portfolio['debt_to_equity'].mean():.2f}"
        )
    else:
        st.metric("Average Debt/Equity", "-")

with col3:
    if "revenue_cagr_5yr" in portfolio.columns:
        st.metric(
            "Average Revenue CAGR",
            f"{portfolio['revenue_cagr_5yr'].mean():.2f}%"
        )
    else:
        st.metric("Revenue CAGR", "-")

with col4:
    if "net_profit_margin_pct" in portfolio.columns:
        st.metric(
            "Average Net Profit Margin",
            f"{portfolio['net_profit_margin_pct'].mean():.2f}%"
        )
    else:
        st.metric("Profit Margin", "-")
        # ==========================================================
# ROE COMPARISON
# ==========================================================

st.divider()

col1, col2 = st.columns(2)

with col1:

    if "return_on_equity_pct" in portfolio.columns:

        fig = px.bar(
            portfolio,
            x=company_col,
            y="return_on_equity_pct",
            color="return_on_equity_pct",
            text="return_on_equity_pct",
            title="ROE Comparison",
        )

        st.plotly_chart(fig, width="stretch")

with col2:

    if "debt_to_equity" in portfolio.columns:

        fig = px.bar(
            portfolio,
            x=company_col,
            y="debt_to_equity",
            color="debt_to_equity",
            text="debt_to_equity",
            title="Debt / Equity Comparison",
        )

        st.plotly_chart(fig, width="stretch")
        # ==========================================================
# DOWNLOAD
# ==========================================================

st.divider()

csv = portfolio.to_csv(index=False).encode("utf-8")

st.download_button(
    label="⬇ Download Portfolio Report",
    data=csv,
    file_name="portfolio_report.csv",
    mime="text/csv",
)