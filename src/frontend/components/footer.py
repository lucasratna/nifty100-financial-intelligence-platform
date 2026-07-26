import streamlit as st

def footer():

    st.divider()

    st.markdown(
        """
        <div style='text-align:center;color:gray'>

        <h4>Nifty100 Financial Intelligence Platform</h4>

        Version 1.0

        Developed by <b>Lucas Ratna Lauretta</b>

        © 2026

        </div>
        """,
        unsafe_allow_html=True
    )