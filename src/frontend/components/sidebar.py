import streamlit as st


def build_sidebar():

    with st.sidebar:

        st.image(
            "https://img.icons8.com/color/96/combo-chart.png",
            width=70
        )

        st.title("Nifty100")

        st.caption("Financial Intelligence Platform")

        st.divider()

        st.page_link(
            "pages/1_Dashboard.py",
            label="Dashboard",
            icon="📊"
        )

        st.page_link(
            "pages/2_Companies.py",
            label="Companies",
            icon="🏢"
        )

        st.page_link(
            "pages/3_Screener.py",
            label="Stock Screener",
            icon="🔍"
        )

        st.page_link(
            "pages/4_Sector_Analytics.py",
            label="Sector Analytics",
            icon="📈"
        )

        st.page_link(
            "pages/5_Peer_Comparison.py",
            label="Peer Comparison",
            icon="🤝"
        )

        st.page_link(
            "pages/6_Valuation.py",
            label="Valuation",
            icon="💰"
        )

        st.page_link(
            "pages/7_Portfolio.py",
            label="Portfolio",
            icon="📂"
        )

        st.page_link(
            "pages/8_Documents.py",
            label="Documents",
            icon="📄"
        )

        st.page_link(
            "pages/9_AI_Insights.py",
            label="AI Insights",
            icon="🤖"
        )

        st.page_link(
            "pages/10_Report_Generator.py",
            label="Reports",
            icon="📝"
        )

        st.page_link(
            "pages/11_Watchlist.py",
            label="Watchlist",
            icon="⭐"
        )

        st.page_link(
            "pages/12_Search.py",
            label="Search",
            icon="🔎"
        )

        st.page_link(
            "pages/13_News.py",
            label="News",
            icon="📰"
        )

        st.page_link(
            "pages/14_Settings.py",
            label="Settings",
            icon="⚙️"
        )

        st.divider()

        st.success("API Status : Online")

        st.info("Database : Connected")

        st.caption("Version 1.0")