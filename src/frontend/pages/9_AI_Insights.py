import streamlit as st
import pandas as pd

from utils.api import (
    get_companies,
    get_ai
)

from components.navbar import navbar
from components.sidebar import build_sidebar
from components.footer import footer

st.set_page_config(
    page_title="AI Insights",
    page_icon="🤖",
    layout="wide"
)

navbar()
build_sidebar()

st.title("🤖 AI Investment Insights")
st.caption("AI-generated investment summary based on company fundamentals.")

# -----------------------------------
# Load Companies
# -----------------------------------

with st.spinner("Loading companies..."):
    companies = pd.DataFrame(get_companies())

selected = st.selectbox(
    "Select Company",
    companies["company_name"]
)

company_id = companies.loc[
    companies["company_name"] == selected,
    "id"
].iloc[0]

# -----------------------------------
# Load AI Insights
# -----------------------------------

with st.spinner("Generating AI Insights..."):
    insights = get_ai(company_id)

st.divider()

st.subheader(selected)

# -----------------------------------
# Summary Card
# -----------------------------------

st.info(insights["summary"])

st.divider()

# -----------------------------------
# Pros / Cons
# -----------------------------------

col1, col2 = st.columns(2)

with col1:

    st.success("✅ Strengths")

    if insights.get("pros"):

        for item in insights["pros"]:
            st.markdown(f"- {item}")

    else:
        st.info("No strengths available.")

with col2:

    st.error("❌ Weaknesses")

    if insights.get("cons"):

        for item in insights["cons"]:
            st.markdown(f"- {item}")

    else:
        st.info("No weaknesses available.")

st.divider()

# -----------------------------------
# Recommendation
# -----------------------------------

score = insights.get("overall_score", 0)

st.subheader("AI Recommendation")

st.progress(min(int(score), 100))

if score >= 80:

    st.success("🟢 Strong Buy")

elif score >= 60:

    st.info("🟡 Hold")

else:

    st.warning("🔴 Risky Investment")

footer()