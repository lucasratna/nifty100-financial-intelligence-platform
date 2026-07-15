import streamlit as st
import pandas as pd
import plotly.express as px

from utils.db import (
    get_sectors,
    get_companies,
    get_ratios,
)

st.set_page_config(layout="wide")

st.title("🏭 Sector Analytics")

st.markdown("---")

companies = get_companies()
sectors = get_sectors()
ratios = get_ratios()

if companies.empty or sectors.empty or ratios.empty:
    st.warning("Required data not available.")
    st.stop()
    # ==========================================================
# MERGE DATA
# ==========================================================

# Company ID column
company_key = "company_id" if "company_id" in sectors.columns else "id"

companies_small = companies.copy()

if "company_id" not in companies_small.columns:
    companies_small = companies_small.rename(columns={"id": "company_id"})

merged = ratios.merge(
    companies_small,
    on="company_id",
    how="left",
)

if "company_id" in sectors.columns:

    merged = merged.merge(
        sectors,
        on="company_id",
        how="left",
        suffixes=("", "_sector"),
    )

elif "id" in sectors.columns:

    merged = merged.merge(
        sectors,
        left_on="company_id",
        right_on="id",
        how="left",
        suffixes=("", "_sector"),
    )

# Fill missing sector names

if "broad_sector" not in merged.columns:
    merged["broad_sector"] = "Unknown"

merged["broad_sector"] = merged["broad_sector"].fillna("Unknown")

# Company
# ==========================================================
# KPI CARDS
# ==========================================================

st.subheader("📊 Sector Overview")

col1, col2, col3, col4 = st.columns(4)

with col1:
    st.metric(
        "Total Companies",
        merged["company_id"].nunique()
    )

with col2:
    st.metric(
        "Total Sectors",
        merged["broad_sector"].nunique()
    )

with col3:
    if "return_on_equity_pct" in merged.columns:
        st.metric(
            "Average ROE",
            f"{merged['return_on_equity_pct'].mean():.2f}%"
        )
    else:
        st.metric("Average ROE", "-")

with col4:
    if "debt_to_equity" in merged.columns:
        st.metric(
            "Average Debt/Equity",
            f"{merged['debt_to_equity'].mean():.2f}"
        )
    else:
        st.metric("Average Debt/Equity", "-")
        # ==========================================================
# SECTOR DISTRIBUTION
# ==========================================================

st.divider()

st.subheader("🏭 Companies by Sector")

sector_count = (
    merged.groupby("broad_sector")["company_id"]
    .nunique()
    .reset_index(name="Companies")
)

fig = px.pie(
    sector_count,
    names="broad_sector",
    values="Companies",
    hole=0.45,
)

st.plotly_chart(fig, width="stretch")
# ==========================================================
# AVERAGE ROE BY SECTOR
# ==========================================================

st.divider()

st.subheader("📈 Average ROE by Sector")

if "return_on_equity_pct" in merged.columns:

    roe_sector = (
        merged.groupby("broad_sector")["return_on_equity_pct"]
        .mean()
        .reset_index()
        .sort_values("return_on_equity_pct", ascending=False)
    )

    fig = px.bar(
        roe_sector,
        x="broad_sector",
        y="return_on_equity_pct",
        color="return_on_equity_pct",
        title="Average Return on Equity",
    )

    fig.update_layout(xaxis_title="", yaxis_title="ROE (%)")

    st.plotly_chart(fig, width="stretch")
    # ==========================================================
# AVERAGE DEBT TO EQUITY
# ==========================================================

st.divider()

st.subheader("📉 Average Debt / Equity by Sector")

if "debt_to_equity" in merged.columns:

    debt_sector = (
        merged.groupby("broad_sector")["debt_to_equity"]
        .mean()
        .reset_index()
        .sort_values("debt_to_equity")
    )

    fig = px.bar(
        debt_sector,
        x="broad_sector",
        y="debt_to_equity",
        color="debt_to_equity",
        title="Average Debt / Equity",
    )

    fig.update_layout(
        xaxis_title="",
        yaxis_title="Debt / Equity",
    )

    st.plotly_chart(fig, width="stretch")
    # ==========================================================
# DOWNLOAD REPORT
# ==========================================================

st.divider()

csv = merged.to_csv(index=False).encode("utf-8")

st.download_button(
    "⬇ Download Sector Report",
    data=csv,
    file_name="sector_report.csv",
    mime="text/csv",
)