import streamlit as st
import pandas as pd
import plotly.express as px

from utils.api import get_sector
from components.navbar import navbar
from components.sidebar import build_sidebar
from components.footer import footer

st.set_page_config(
    page_title="Sector Analytics",
    page_icon="📊",
    layout="wide"
)

navbar()
build_sidebar()

st.title("📊 Sector Analytics")
st.caption("Analyze sector-wise performance of Nifty100 companies.")

with st.spinner("Loading Sector Analytics..."):
    data = get_sector()

summary = pd.DataFrame(data["summary"])
market = pd.DataFrame(data["market_cap"])

if summary.empty:
    st.warning("No sector data available.")
    footer()
    st.stop()

# ---------------- KPIs ----------------

c1, c2, c3, c4 = st.columns(4)

c1.metric(
    "Sectors",
    summary.shape[0]
)

c2.metric(
    "Companies",
    summary["companies"].sum()
)

c3.metric(
    "Average ROE",
    f'{round(summary["avg_roe"].mean(),2)}%'
)

c4.metric(
    "Average ROCE",
    f'{round(summary["avg_roce"].mean(),2)}%'
)

st.divider()

# ---------------- Charts ----------------

tab1, tab2 = st.tabs(
    ["📈 Performance", "📊 Market Cap"]
)

with tab1:

    left, right = st.columns(2)

    with left:

        fig = px.bar(
            summary,
            x="broad_sector",
            y="avg_roe",
            color="avg_roe",
            title="Average ROE by Sector"
        )

        st.plotly_chart(
            fig,
            width="stretch"
        )

    with right:

        fig = px.bar(
            summary,
            x="broad_sector",
            y="avg_roce",
            color="avg_roce",
            title="Average ROCE by Sector"
        )

        st.plotly_chart(
            fig,
            width="stretch"
        )

with tab2:

    left, right = st.columns(2)

    with left:

        fig = px.bar(
            summary,
            x="broad_sector",
            y="companies",
            color="companies",
            title="Companies per Sector"
        )

        st.plotly_chart(
            fig,
            width="stretch"
        )

    with right:

        fig = px.pie(
            market,
            names="market_cap_category",
            values="companies",
            hole=0.45,
            title="Market Cap Distribution"
        )

        st.plotly_chart(
            fig,
            width="stretch"
        )

st.divider()

st.subheader("Sector Summary")

st.dataframe(
    summary,
    width="stretch",
    hide_index=True
)

footer()