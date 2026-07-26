import streamlit as st
import pandas as pd

from utils.api import get_screener
from components.navbar import navbar
from components.sidebar import build_sidebar
from components.footer import footer

st.set_page_config(
    page_title="Stock Screener",
    page_icon="🔍",
    layout="wide"
)

navbar()
build_sidebar()

st.title("🔍 Advanced Stock Screener")
st.caption("Filter companies based on key financial metrics.")

st.sidebar.header("Filters")

min_roe = st.sidebar.slider(
    "Minimum ROE (%)",
    0,
    50,
    15
)

min_roce = st.sidebar.slider(
    "Minimum ROCE (%)",
    0,
    50,
    15
)

max_de = st.sidebar.slider(
    "Maximum Debt / Equity",
    0.0,
    5.0,
    1.0
)

with st.spinner("Running Screener..."):
    data = get_screener(
        min_roe=min_roe,
        min_roce=min_roce,
        max_de=max_de
    )

df = pd.DataFrame(data)

if df.empty:
    st.warning("No companies match your criteria.")
    footer()
    st.stop()

st.success(f"✅ {len(df)} companies found")

# ---------------- KPIs ----------------

c1, c2, c3 = st.columns(3)

c1.metric("Companies", len(df))
c2.metric("Average ROE", f"{round(df['roe_percentage'].mean(),2)}%")
c3.metric("Average ROCE", f"{round(df['roce_percentage'].mean(),2)}%")

st.divider()

# ---------------- Table ----------------

st.subheader("Matching Companies")

st.dataframe(
    df,
    width="stretch",
    hide_index=True
)

footer()