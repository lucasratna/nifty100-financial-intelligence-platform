import streamlit as st

st.set_page_config(
    page_title="Nifty100 Financial Intelligence Platform",
    page_icon="📈",
    layout="wide",
    initial_sidebar_state="expanded",
)

st.logo("https://streamlit.io/images/brand/streamlit-logo-secondary-colormark-darktext.png")

pg = st.navigation(
    [
        st.Page(
            "pages/01_home.py",
            title="Home",
            icon="🏠",
            default=True,
        ),
        st.Page(
            "pages/02_profile.py",
            title="Company Profile",
            icon="🏢",
        ),
        st.Page(
            "pages/03_screener.py",
            title="Financial Screener",
            icon="🔎",
        ),
        st.Page(
            "pages/04_peers.py",
            title="Peer Comparison",
            icon="📊",
        ),
        st.Page(
            "pages/05_trends.py",
            title="Trend Analysis",
            icon="📈",
        ),
        st.Page(
            "pages/06_sectors.py",
            title="Sector Analysis",
            icon="🏭",
        ),
        st.Page(
            "pages/07_capital.py",
            title="Capital Allocation",
            icon="💰",
        ),
        st.Page(
            "pages/08_reports.py",
            title="Annual Reports",
            icon="📄",
        ),
    ]
)

with st.sidebar:
    st.title("Nifty100")
    st.caption("Financial Intelligence Platform")

    st.divider()

    st.success("Sprint 4 Dashboard")

    st.markdown(
        """
### Available Modules

🏠 Home

🏢 Company Profile

🔎 Financial Screener

📊 Peer Comparison

📈 Trend Analysis

🏭 Sector Analysis

💰 Capital Allocation

📄 Annual Reports
"""
    )

    st.divider()

    st.caption("Built with Streamlit")

pg.run()