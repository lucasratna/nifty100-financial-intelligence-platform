import streamlit as st
import pandas as pd
import plotly.express as px

from utils.db import get_connection

st.set_page_config(layout="wide")

st.title("👥 Peer Group Comparison")
st.caption("Compare companies within the same peer group.")

conn = get_connection()

peer_df = pd.read_sql(
    """
    SELECT *
    FROM peer_groups
    ORDER BY peer_group_name
    """,
    conn,
)

companies = pd.read_sql(
    """
    SELECT
        id,
        company_name,
        roe_percentage,
        roce_percentage
    FROM companies
    """,
    conn,
)

conn.close()
# ==========================================================
# PEER GROUP SELECTION
# ==========================================================

peer_groups = sorted(peer_df["peer_group_name"].unique())

selected_group = st.selectbox(
    "Select Peer Group",
    peer_groups,
)

# Get selected group
group = peer_df[
    peer_df["peer_group_name"] == selected_group
].copy()

# Merge company details
group = group.merge(
    companies,
    left_on="company_id",
    right_on="id",
    how="left"
)

# Rename benchmark flag
group["Benchmark"] = group["is_benchmark"].map(
    {
        1: "⭐ Benchmark",
        0: ""
    }
)

st.subheader(f"Companies in {selected_group}")

st.dataframe(
    group[
        [
            "Benchmark",
            "company_id",
            "company_name",
            "roe_percentage",
            "roce_percentage",
        ]
    ],
    width="stretch",
)
# ==========================================================
# CHARTS
# ==========================================================

col1, col2 = st.columns(2)

with col1:

    st.subheader("📈 Return on Equity (ROE)")

    fig = px.bar(
        group,
        x="company_name",
        y="roe_percentage",
        color="Benchmark",
        text="roe_percentage",
        title="ROE Comparison",
    )

    fig.update_layout(
        xaxis_title="Company",
        yaxis_title="ROE (%)",
        xaxis_tickangle=-45,
    )

    st.plotly_chart(fig, width="stretch")

with col2:

    st.subheader("📈 Return on Capital Employed (ROCE)")

    fig = px.bar(
        group,
        x="company_name",
        y="roce_percentage",
        color="Benchmark",
        text="roce_percentage",
        title="ROCE Comparison",
    )

    fig.update_layout(
        xaxis_title="Company",
        yaxis_title="ROCE (%)",
        xaxis_tickangle=-45,
    )

    st.plotly_chart(fig, width="stretch")
    # ==========================================================
# PEER GROUP SUMMARY
# ==========================================================

st.divider()

st.subheader("📌 Peer Group Summary")

col1, col2, col3 = st.columns(3)

with col1:
    st.metric(
        "Companies",
        len(group)
    )

with col2:
    st.metric(
        "Average ROE",
        f"{group['roe_percentage'].mean():.2f}%"
    )

with col3:
    st.metric(
        "Average ROCE",
        f"{group['roce_percentage'].mean():.2f}%"
    )


# ==========================================================
# BENCHMARK COMPANY
# ==========================================================

benchmark = group[group["is_benchmark"] == 1]

if not benchmark.empty:

    st.divider()

    st.subheader("⭐ Benchmark Company")

    row = benchmark.iloc[0]

    c1, c2, c3 = st.columns(3)

    c1.metric("Company", row["company_name"])
    c2.metric("ROE", f"{row['roe_percentage']:.2f}%")
    c3.metric("ROCE", f"{row['roce_percentage']:.2f}%")

# ==========================================================
# DOWNLOAD
# ==========================================================

st.divider()

csv = group.to_csv(index=False).encode("utf-8")

st.download_button(
    label="⬇ Download Peer Comparison",
    data=csv,
    file_name=f"{selected_group}_peer_comparison.csv",
    mime="text/csv",
)