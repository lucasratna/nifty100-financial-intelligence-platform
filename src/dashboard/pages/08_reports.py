import streamlit as st
import pandas as pd

from utils.db import (
    get_companies,
    get_ratios,
    get_pl,
    get_bs,
    get_cf,
)

st.set_page_config(layout="wide")

st.title("📄 Reports Center")

st.markdown("---")

companies = get_companies()

company_col = (
    "company_name"
    if "company_name" in companies.columns
    else "company_id"
)

selected_company = st.selectbox(
    "Select Company",
    companies[company_col]
)

company_id = companies.loc[
    companies[company_col] == selected_company,
    "company_id"
].iloc[0]
# ==========================================================
# LOAD REPORTS
# ==========================================================

ratios = get_ratios(company_id)
pl = get_pl(company_id)
bs = get_bs(company_id)
cf = get_cf(company_id)
# ==========================================================
# FINANCIAL RATIOS
# ==========================================================

st.divider()

st.subheader("📊 Financial Ratios")

if ratios.empty:
    st.info("No Financial Ratios Available")
else:

    st.dataframe(
        ratios,
        width="stretch",
    )

    csv = ratios.to_csv(index=False).encode("utf-8")

    st.download_button(
        "⬇ Download Financial Ratios",
        csv,
        file_name="financial_ratios.csv",
        mime="text/csv",
        key="ratio_download",
    )
    # ==========================================================
# PROFIT & LOSS
# ==========================================================

st.divider()

st.subheader("💰 Profit & Loss")

if pl.empty:

    st.info("No Profit & Loss Data")

else:

    st.dataframe(
        pl,
        width="stretch",
    )

    csv = pl.to_csv(index=False).encode("utf-8")

    st.download_button(
        "⬇ Download Profit & Loss",
        csv,
        file_name="profit_loss.csv",
        mime="text/csv",
        key="pl_download",
    )
    # ==========================================================
# BALANCE SHEET
# ==========================================================

st.divider()

st.subheader("🏦 Balance Sheet")

if bs.empty:

    st.info("No Balance Sheet Data")

else:

    st.dataframe(
        bs,
        width="stretch",
    )

    csv = bs.to_csv(index=False).encode("utf-8")

    st.download_button(
        "⬇ Download Balance Sheet",
        csv,
        file_name="balance_sheet.csv",
        mime="text/csv",
        key="bs_download",
    )
    # ==========================================================
# CASH FLOW
# ==========================================================

st.divider()

st.subheader("💵 Cash Flow")

if cf.empty:

    st.info("No Cash Flow Data")

else:

    st.dataframe(
        cf,
        width="stretch",
    )

    csv = cf.to_csv(index=False).encode("utf-8")

    st.download_button(
        "⬇ Download Cash Flow",
        csv,
        file_name="cash_flow.csv",
        mime="text/csv",
        key="cf_download",
    )