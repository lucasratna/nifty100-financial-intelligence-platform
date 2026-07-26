import streamlit as st

from components.navbar import navbar
from components.sidebar import build_sidebar
from components.footer import footer

st.set_page_config(
    page_title="Nifty100 Financial Intelligence Platform",
    page_icon="📈",
    layout="wide"
)

navbar()
build_sidebar()

# -----------------------------
# HERO
# -----------------------------

st.title("📈 Nifty100 Financial Intelligence Platform")

st.markdown("""
### Professional Stock Analysis Dashboard

Analyze **Nifty100 companies** using financial ratios, valuation metrics,
sector analytics, AI-generated investment insights, portfolio tracking,
peer comparison, and downloadable company reports.

Built using **Python • FastAPI • SQLite • Streamlit • Plotly**
""")

st.divider()

# -----------------------------
# KPI CARDS
# -----------------------------

c1, c2, c3, c4 = st.columns(4)

with c1:
    st.metric("🏢 Companies", "92")

with c2:
    st.metric("🏭 Sectors", "11")

with c3:
    st.metric("📄 Reports", "1500+")

with c4:
    st.metric("⭐ Platform", "v1.0")

st.divider()

# -----------------------------
# FEATURES
# -----------------------------

st.subheader("🚀 Platform Features")

r1, r2 = st.columns(2)

with r1:

    st.info("""
### 📊 Financial Analytics

✔ Company Profiles

✔ Financial Ratios

✔ Sector Analytics

✔ Portfolio Dashboard

✔ Peer Comparison

✔ Stock Screener
""")

with r2:

    st.success("""
### 🤖 Intelligent Features

✔ AI Investment Insights

✔ Report Generator

✔ Company Documents

✔ Watchlist

✔ Interactive Charts

✔ Download Reports
""")

st.divider()

# -----------------------------
# WORKFLOW
# -----------------------------

st.subheader("📌 How to Use")

st.markdown("""
1️⃣ Select a company from **Companies**

2️⃣ Analyze financial ratios

3️⃣ Compare with peers

4️⃣ Read AI investment insights

5️⃣ Generate professional reports

6️⃣ Add companies to your Watchlist
""")

st.divider()

st.success("✅ Ready to analyze Nifty100 companies.")

footer()