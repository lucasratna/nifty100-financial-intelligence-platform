import streamlit as st
import pandas as pd

from utils.api import search_company

from components.navbar import navbar
from components.sidebar import build_sidebar
from components.footer import footer

st.set_page_config(
    page_title="Search",
    page_icon="🔍",
    layout="wide"
)

navbar()
build_sidebar()

st.title("🔍 Search Companies")
st.caption("Search companies by name or ticker.")

query = st.text_input(
    "Enter Company Name / Symbol"
)

if query:

    with st.spinner("Searching..."):

        results = search_company(query)

    if not results:

        st.warning("No companies found.")

    else:

        df = pd.DataFrame(results)

        st.success(f"{len(df)} companies found")

        st.dataframe(
            df,
            width="stretch",
            hide_index=True
        )

footer()