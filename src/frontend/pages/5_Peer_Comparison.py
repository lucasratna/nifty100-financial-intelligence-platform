import streamlit as st
import pandas as pd
import plotly.express as px

from utils.api import (
    get_peer_list,
    get_peer_compare
)

from components.navbar import navbar
from components.sidebar import build_sidebar
from components.footer import footer

st.set_page_config(
    page_title="Peer Comparison",
    page_icon="🤝",
    layout="wide"
)

navbar()
build_sidebar()

st.title("🤝 Peer Comparison")
st.caption("Compare financial performance across multiple companies.")

with st.spinner("Loading companies..."):
    companies = pd.DataFrame(get_peer_list())

selected = st.multiselect(
    "Select Companies",
    companies["company_name"].tolist()
)

if len(selected) < 2:
    st.info("Please select at least two companies.")
    footer()
    st.stop()

ids = companies[
    companies["company_name"].isin(selected)
]["id"].tolist()

with st.spinner("Comparing companies..."):
    data = pd.DataFrame(get_peer_compare(ids))

st.success(f"Comparing {len(data)} companies")

st.divider()

# ---------------- KPIs ----------------

c1, c2, c3 = st.columns(3)

c1.metric(
    "Highest ROE",
    f'{data["roe_percentage"].max():.2f}%'
)

c2.metric(
    "Highest ROCE",
    f'{data["roce_percentage"].max():.2f}%'
)

c3.metric(
    "Best Overall Score",
    round(data["overall_score"].max(), 2)
)

st.divider()

tab1, tab2 = st.tabs([
    "📊 Comparison",
    "📈 Charts"
])

with tab1:

    st.dataframe(
        data,
        width="stretch",
        hide_index=True
    )

with tab2:

    left, right = st.columns(2)

    with left:

        fig = px.bar(
            data,
            x="company_name",
            y="roe_percentage",
            color="roe_percentage",
            title="ROE Comparison"
        )

        st.plotly_chart(
            fig,
            width="stretch"
        )

    with right:

        fig = px.bar(
            data,
            x="company_name",
            y="roce_percentage",
            color="roce_percentage",
            title="ROCE Comparison"
        )

        st.plotly_chart(
            fig,
            width="stretch"
        )

    st.divider()

    fig = px.bar(
        data,
        x="company_name",
        y="overall_score",
        color="overall_score",
        title="Overall Company Score"
    )

    st.plotly_chart(
        fig,
        width="stretch"
    )

footer()