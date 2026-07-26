st.title("📊 Nifty100 Financial Intelligence Dashboard")
st.caption("Professional Stock Analysis Platform")

with st.spinner("Loading dashboard..."):
    data = get_dashboard()

# -------------------------
# KPI Section
# -------------------------

four_metrics(
    data["average_roe"],
    data["average_roce"],
    data["average_growth"],
    data["average_debt"],
)

st.divider()

# -------------------------
# Platform Summary
# -------------------------

left, right = st.columns([2,1])

with left:

    st.subheader("Platform Statistics")

    c1,c2 = st.columns(2)

    c1.metric(
        "Companies",
        data["total_companies"]
    )

    c2.metric(
        "Sectors",
        data["total_sectors"]
    )

with right:

    st.subheader("Market Health")

    if data["average_roe"] > 20:
        st.success("Excellent Fundamentals")

    elif data["average_roe"] > 15:
        st.info("Healthy Market")

    else:
        st.warning("Weak Fundamentals")

st.divider()

# -------------------------
# Tabs
# -------------------------

tab1, tab2 = st.tabs([
    "🏆 Top Companies",
    "📈 Market Summary"
])

with tab1:

    df = pd.DataFrame(data["top_companies"])

    if not df.empty:

        bar_chart(
            df,
            x="company_name",
            y="roe_percentage",
            title="Top Companies by ROE"
        )

        show_table(df)

with tab2:

    st.metric(
        "Average ROE",
        f'{data["average_roe"]}%'
    )

    st.metric(
        "Average ROCE",
        f'{data["average_roce"]}%'
    )

    st.metric(
        "Average Debt",
        data["average_debt"]
    )

footer()