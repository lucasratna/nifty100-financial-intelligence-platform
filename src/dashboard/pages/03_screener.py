import streamlit as st
import pandas as pd

from utils.db import get_ratios

st.set_page_config(layout="wide")

st.title("🔍 Financial Screener")

df = get_ratios()

if df.empty:
    st.warning("No financial data found.")
    st.stop()

st.sidebar.header("Filters")
# ==========================================================
# CREATE MISSING COLUMNS (SAFE DEFAULTS)
# ==========================================================

defaults = {
    "return_on_equity_pct": 0,
    "debt_to_equity": 0,
    "free_cash_flow": 0,
    "revenue_cagr_5yr": 0,
    "pat_cagr_5yr": 0,
    "operating_profit_margin_pct": 0,
    "price_to_earnings": 0,
    "price_to_book": 0,
    "dividend_yield": 0,
    "interest_coverage": 0,
}

for col, default in defaults.items():

    if col not in df.columns:

        df[col] = default

df = df.fillna(0)


# ==========================================================
# PREPARE SLIDER RANGES
# ==========================================================

fcf_min = float(df["free_cash_flow"].min())
fcf_max = float(df["free_cash_flow"].max())

if fcf_min == fcf_max:
    fcf_max += 1

roe_min = 0.0
roe_max = max(50.0, float(df["return_on_equity_pct"].max()))

de_min = 0.0
de_max = max(5.0, float(df["debt_to_equity"].max()))

rev_min = min(-50.0, float(df["revenue_cagr_5yr"].min()))
rev_max = max(50.0, float(df["revenue_cagr_5yr"].max()))

pat_min = min(-50.0, float(df["pat_cagr_5yr"].min()))
pat_max = max(50.0, float(df["pat_cagr_5yr"].max()))

opm_min = min(-20.0, float(df["operating_profit_margin_pct"].min()))
opm_max = max(80.0, float(df["operating_profit_margin_pct"].max()))

pe_min = 0.0
pe_max = max(100.0, float(df["price_to_earnings"].max()))

pb_min = 0.0
pb_max = max(20.0, float(df["price_to_book"].max()))

div_min = 0.0
div_max = max(15.0, float(df["dividend_yield"].max()))

icr_min = 0.0
icr_max = max(50.0, float(df["interest_coverage"].max()))
# ==========================================================
# SIDEBAR FILTERS
# ==========================================================

roe = st.sidebar.slider(
    "Minimum ROE (%)",
    min_value=roe_min,
    max_value=roe_max,
    value=15.0,
    key="roe_slider",
)

de = st.sidebar.slider(
    "Maximum Debt to Equity",
    min_value=de_min,
    max_value=de_max,
    value=1.0,
    key="de_slider",
)

fcf = st.sidebar.slider(
    "Minimum Free Cash Flow",
    min_value=fcf_min,
    max_value=fcf_max,
    value=fcf_min,
    key="fcf_slider",
)

rev = st.sidebar.slider(
    "Minimum Revenue CAGR (%)",
    min_value=rev_min,
    max_value=rev_max,
    value=5.0,
    key="rev_slider",
)

pat = st.sidebar.slider(
    "Minimum PAT CAGR (%)",
    min_value=pat_min,
    max_value=pat_max,
    value=5.0,
    key="pat_slider",
)

opm = st.sidebar.slider(
    "Minimum Operating Profit Margin (%)",
    min_value=opm_min,
    max_value=opm_max,
    value=10.0,
    key="opm_slider",
)

pe = st.sidebar.slider(
    "Maximum P/E Ratio",
    min_value=pe_min,
    max_value=pe_max,
    value=40.0,
    key="pe_slider",
)

pb = st.sidebar.slider(
    "Maximum P/B Ratio",
    min_value=pb_min,
    max_value=pb_max,
    value=5.0,
    key="pb_slider",
)

div = st.sidebar.slider(
    "Minimum Dividend Yield (%)",
    min_value=div_min,
    max_value=div_max,
    value=0.0,
    key="div_slider",
)

icr = st.sidebar.slider(
    "Minimum Interest Coverage",
    min_value=icr_min,
    max_value=icr_max,
    value=2.0,
    key="icr_slider",
)
# ==========================================================
# APPLY FILTERS
# ==========================================================

filtered = df.copy()

filtered = filtered[
    (filtered["return_on_equity_pct"] >= roe)
    & (filtered["debt_to_equity"] <= de)
    & (filtered["free_cash_flow"] >= fcf)
    & (filtered["revenue_cagr_5yr"] >= rev)
    & (filtered["pat_cagr_5yr"] >= pat)
    & (filtered["operating_profit_margin_pct"] >= opm)
    & (filtered["price_to_earnings"] <= pe)
    & (filtered["price_to_book"] <= pb)
    & (filtered["dividend_yield"] >= div)
    & (filtered["interest_coverage"] >= icr)
]

# ==========================================================
# RESULTS
# ==========================================================

st.subheader(f"📊 Companies Matching Filters: {len(filtered)}")

if filtered.empty:
    st.warning("No companies match the selected filters.")
else:
    st.dataframe(filtered, width="stretch")

# ==========================================================
# DOWNLOAD CSV
# ==========================================================

csv = filtered.to_csv(index=False).encode("utf-8")

st.download_button(
    label="⬇ Download Results",
    data=csv,
    file_name="financial_screener.csv",
    mime="text/csv",
)