import streamlit as st
import pandas as pd

from utils.api import (
    get_companies,
    get_news
)

from components.navbar import navbar
from components.sidebar import build_sidebar
from components.footer import footer

st.set_page_config(
    page_title="Company News",
    page_icon="📰",
    layout="wide"
)

navbar()
build_sidebar()

st.title("📰 Latest Company News")
st.caption("Recent financial news and sentiment analysis.")

with st.spinner("Loading companies..."):

    companies = pd.DataFrame(
        get_companies()
    )

selected = st.selectbox(
    "Select Company",
    companies["company_name"]
)

company_id = companies.loc[
    companies["company_name"] == selected,
    "id"
].iloc[0]

with st.spinner("Fetching latest news..."):

    news = get_news(company_id)

if not news:

    st.warning("No news available.")

    footer()

    st.stop()

st.success(f"{len(news)} articles found")

st.divider()

for article in news:

    with st.container():

        st.subheader(article["title"])

        c1, c2 = st.columns(2)

        with c1:
            st.write("**Source:**", article["source"])

        with c2:
            st.write("**Date:**", article["date"])

        sentiment = article["sentiment"]

        if sentiment == "Positive":

            st.success("🟢 Positive")

        elif sentiment == "Negative":

            st.error("🔴 Negative")

        else:

            st.warning("🟡 Neutral")

        st.link_button(
            "Read Full Article",
            article["url"]
        )

        st.divider()

footer()