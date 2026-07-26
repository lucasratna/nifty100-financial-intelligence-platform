st.title("🏢 Company Profile")
st.caption("Comprehensive Financial Overview")

with st.spinner("Loading companies..."):
    companies = get_companies()

df = pd.DataFrame(companies)

search = st.text_input(
    "🔍 Search Company"
)

if search:

    filtered = df[
        df["company_name"].str.contains(
            search,
            case=False
        )
    ]

else:

    filtered = df

selected = st.selectbox(
    "Select Company",
    filtered["company_name"]
)

company_id = filtered.loc[
    filtered["company_name"]==selected,
    "id"
].iloc[0]

with st.spinner("Loading company profile..."):
    profile = get_company(company_id)

company = profile["company"]
ratios = pd.DataFrame(profile["ratios"])
score = profile["score"]
sector = profile["sector"]

st.divider()

# ------------------------------------
# Header
# ------------------------------------

left,right = st.columns([3,1])

with left:

    st.header(company["company_name"])

    st.caption(sector["broad_sector"])

with right:

    if st.button("⭐ Add to Watchlist"):

        add_watchlist(company_id)

        st.success("Added")

st.divider()

# ------------------------------------
# KPI Cards
# ------------------------------------

c1,c2,c3,c4 = st.columns(4)

c1.metric(
    "ROE",
    f'{company["roe_percentage"]}%'
)

c2.metric(
    "ROCE",
    f'{company["roce_percentage"]}%'
)

c3.metric(
    "Book Value",
    company["book_value"]
)

c4.metric(
    "Face Value",
    company["face_value"]
)

st.divider()

# ------------------------------------
# Tabs
# ------------------------------------

tab1,tab2,tab3 = st.tabs([
    "Overview",
    "Financial Ratios",
    "AI Score"
])

with tab1:

    st.subheader("About")

    st.write(company["about_company"])

    st.write("🌐",company["website"])

    st.write("Sector :",sector["broad_sector"])

with tab2:

    st.dataframe(
        ratios,
        width="stretch"
    )

with tab3:

    overall = score["overall_score"]

    st.metric(
        "Overall Score",
        overall
    )

    st.progress(
        min(int(overall),100)
    )

    if overall >= 80:
        st.success("Strong Company")

    elif overall >=60:
        st.info("Average Company")

    else:
        st.warning("Needs Attention")