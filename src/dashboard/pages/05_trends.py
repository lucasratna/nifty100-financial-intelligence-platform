import streamlit as st
import pandas as pd
import plotly.express as px

from utils.db import (
    get_companies,
    get_pl,
    get_ratios,
)

st.set_page_config(layout="wide")

st.title("📈 Company Financial Trends")

companies = get_companies()

company = st.selectbox(
    "Select Company",
    companies["company_name"]
)

ticker = companies.loc[
    companies["company_name"] == company,
    "company_id",
].iloc[0]

pl = get_pl(ticker)
ratios = get_ratios(ticker)

if pl.empty:
    st.warning("No Profit & Loss data available.")
    st.stop()

st.success(f"Showing trends for **{company}**")
# ==========================================================
# REVENUE TREND
# ==========================================================

st.divider()

st.subheader("📈 Revenue Trend")

fig = px.line(
    pl,
    x="year",
    y="sales",
    markers=True,
    title="Revenue Over Time",
)

fig.update_layout(
    xaxis_title="Year",
    yaxis_title="Revenue",
)

st.plotly_chart(fig, width="stretch")


# ==========================================================
# NET PROFIT TREND
# ==========================================================

st.subheader("💰 Net Profit Trend")

fig = px.line(
    pl,
    x="year",
    y="net_profit",
    markers=True,
    title="Net Profit Over Time",
)

fig.update_layout(
    xaxis_title="Year",
    yaxis_title="Net Profit",
)

st.plotly_chart(fig, width="stretch")
# ==========================================================
# EPS TREND
# ==========================================================

st.divider()

st.subheader("📊 Earnings Per Share (EPS)")

fig = px.line(
    pl,
    x="year",
    y="eps",
    markers=True,
    title="EPS Trend",
)

fig.update_layout(
    xaxis_title="Year",
    yaxis_title="EPS",
)

st.plotly_chart(fig, width="stretch")


# ==========================================================
# OPERATING PROFIT
# ==========================================================

st.subheader("🏭 Operating Profit")

fig = px.bar(
    pl,
    x="year",
    y="operating_profit",
    text="operating_profit",
    title="Operating Profit",
)

fig.update_layout(
    xaxis_title="Year",
    yaxis_title="Operating Profit",
)

st.plotly_chart(fig, width="stretch")


# ==========================================================
# OPERATING PROFIT MARGIN
# ==========================================================

st.subheader("📈 Operating Profit Margin")

fig = px.line(
    pl,
    x="year",
    y="opm_percentage",
    markers=True,
    title="Operating Profit Margin (%)",
)

fig.update_layout(
    xaxis_title="Year",
    yaxis_title="OPM %",
)

st.plotly_chart(fig, width="stretch")
# ==========================================================
# FINANCIAL RATIOS
# ==========================================================

if not ratios.empty:

    st.divider()

    st.subheader("📊 Financial Ratios Trend")

    col1, col2 = st.columns(2)

    with col1:

        fig = px.line(
            ratios,
            x="year",
            y="return_on_equity_pct",
            markers=True,
            title="Return on Equity (ROE)",
        )

        fig.update_layout(
            xaxis_title="Year",
            yaxis_title="ROE (%)",
        )

        st.plotly_chart(fig, width="stretch")

    with col2:

        fig = px.line(
            ratios,
            x="year",
            y="return_on_capital_employed_pct",
            markers=True,
            title="Return on Capital Employed (ROCE)",
        )

        fig.update_layout(
            xaxis_title="Year",
            yaxis_title="ROCE (%)",
        )

        st.plotly_chart(fig, width="stretch")

    st.divider()

    col1, col2 = st.columns(2)

    with col1:

        fig = px.bar(
            ratios,
            x="year",
            y="revenue_cagr_5yr",
            text="revenue_cagr_5yr",
            title="Revenue CAGR (5Y)",
        )

        fig.update_layout(
            xaxis_title="Year",
            yaxis_title="Revenue CAGR (%)",
        )

        st.plotly_chart(fig, width="stretch")

    with col2:

        fig = px.bar(
            ratios,
            x="year",
            y="pat_cagr_5yr",
            text="pat_cagr_5yr",
            title="PAT CAGR (5Y)",
        )

        fig.update_layout(
            xaxis_title="Year",
            yaxis_title="PAT CAGR (%)",
        )

        st.plotly_chart(fig, width="stretch")


# ==========================================================
# DOWNLOAD DATA
# ==========================================================

st.divider()

csv = pl.to_csv(index=False).encode("utf-8")

st.download_button(
    label="⬇ Download Financial History",
    data=csv,
    file_name=f"{ticker}_financial_history.csv",
    mime="text/csv",
)