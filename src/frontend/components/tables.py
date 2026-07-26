import streamlit as st


def show_table(df):
    st.dataframe(
        df,
        width="stretch",
        hide_index=True
    )