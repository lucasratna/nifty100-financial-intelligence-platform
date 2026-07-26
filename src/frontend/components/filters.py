import streamlit as st


def company_filter(companies):

    return st.selectbox(
        "Select Company",
        companies
    )