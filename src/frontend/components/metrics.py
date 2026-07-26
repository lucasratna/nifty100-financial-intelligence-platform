import streamlit as st


def four_metrics(a, b, c, d):

    c1, c2, c3, c4 = st.columns(4)

    with c1:
        st.metric("Average ROE", a)

    with c2:
        st.metric("Average ROCE", b)

    with c3:
        st.metric("Growth", c)

    with c4:
        st.metric("Debt/Equity", d)