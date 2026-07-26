import streamlit as st

from components.navbar import navbar
from components.sidebar import build_sidebar
from components.footer import footer

st.set_page_config(
    page_title="Settings",
    page_icon="⚙️",
    layout="wide"
)

navbar()
build_sidebar()

st.title("⚙ Settings")

st.subheader("Application Settings")

dark = st.toggle("Dark Mode")

notification = st.toggle("Notifications", value=True)

currency = st.selectbox(
    "Currency",
    ["INR", "USD", "EUR"]
)

st.divider()

st.subheader("Watchlist")

if st.button("🗑 Clear Watchlist"):
    st.success("Watchlist Cleared (Demo)")

st.divider()

st.subheader("About")

st.info(
    """
    Nifty100 Financial Intelligence Platform

    Version 1.0

    Developed using

    • FastAPI

    • SQLite

    • Streamlit

    • Plotly
    """
)

footer()