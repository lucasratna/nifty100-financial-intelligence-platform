import streamlit as st


def metric_card(title, value, delta=None):
    with st.container(border=True):
        st.subheader(title)
        st.metric(
            label="",
            value=value,
            delta=delta
        )