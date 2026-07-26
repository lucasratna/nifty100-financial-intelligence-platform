import streamlit as st
import pandas as pd

from utils.api import (
    get_watchlist,
    remove_watchlist
)

from components.navbar import navbar
from components.sidebar import build_sidebar
from components.footer import footer

st.set_page_config(
    page_title="Watchlist",
    page_icon="⭐",
    layout="wide"
)

navbar()
build_sidebar()

st.title("⭐ My Watchlist")
st.caption("Track your favourite companies.")

with st.spinner("Loading Watchlist..."):
    watchlist = get_watchlist()

if not watchlist:
    st.info("Your watchlist is empty.")
    footer()
    st.stop()

df = pd.DataFrame(watchlist)

# ---------------- KPIs ----------------

c1, c2, c3 = st.columns(3)

c1.metric(
    "Companies",
    len(df)
)

c2.metric(
    "Average ROE",
    f'{df["roe_percentage"].mean():.2f}%'
)

c3.metric(
    "Average ROCE",
    f'{df["roce_percentage"].mean():.2f}%'
)

st.divider()

for _, row in df.iterrows():

    with st.container():

        c1, c2, c3, c4, c5 = st.columns([4, 2, 2, 2, 2])

        with c1:
            st.subheader(row["company_name"])

        with c2:
            st.metric(
                "ROE",
                f'{row["roe_percentage"]}%'
            )

        with c3:
            st.metric(
                "ROCE",
                f'{row["roce_percentage"]}%'
            )

        with c4:
            st.caption("Added On")
            st.write(row["added_on"])

        with c5:

            if st.button(
                "🗑 Remove",
                key=row["company_id"]
            ):

                remove_watchlist(
                    row["company_id"]
                )

                st.success("Removed Successfully")
                st.rerun()

        st.divider()

footer()