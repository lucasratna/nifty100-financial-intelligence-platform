import streamlit as st

def metric_card(title, value, good=20, average=15):

    try:
        val = float(value)
    except:
        val = None

    if val is None:
        st.info(f"### {title}\n{value}")
        return

    if val >= good:
        st.success(f"### {title}\n{value}")

    elif val >= average:
        st.info(f"### {title}\n{value}")

    else:
        st.warning(f"### {title}\n{value}")