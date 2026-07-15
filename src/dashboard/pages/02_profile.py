import streamlit as st
import plotly.express as px

from utils.db import (
    get_companies,
    get_ratios,
    get_pl,
)

st.title("🏢 Company Profile")

companies = get_companies()

company = st.selectbox(
    "Select Company",
    companies["company_name"]
)

row = companies[companies["company_name"] == company].iloc[0]

ticker = row["company_id"]

st.divider()

left, right = st.columns([2, 1])

with left:

    st.subheader(company)

    st.write("**Ticker:**", ticker)

    st.write("**Sector:**", row["broad_sector"])

    st.write("**Sub Sector:**", row["sub_sector"])

ratios = get_ratios(ticker)

if not ratios.empty:

    latest = ratios.iloc[-1]

    with right:

        st.metric(
            "ROE",
            f"{latest['return_on_equity_pct']:.2f}%"
        )

        st.metric(
            "ROCE",
            f"{latest['return_on_capital_employed_pct']:.2f}%"
        )

        st.metric(
            "Debt/Equity",
            f"{latest['debt_to_equity']:.2f}"
        )

st.divider()

if not ratios.empty:

    c1, c2, c3 = st.columns(3)

    c1.metric(
        "Net Profit Margin",
        f"{latest['net_profit_margin_pct']:.2f}%"
    )

    c2.metric(
        "Revenue CAGR 5Y",
        f"{latest['revenue_cagr_5yr']:.2f}%"
    )

    c3.metric(
        "Free Cash Flow",
        f"{latest['free_cash_flow']:,.0f}"
    )

st.divider()

pl = get_pl(ticker)

if not pl.empty:

    print(pl.columns)

    revenue_col = None
    profit_col = None

    for col in pl.columns:

        lower = col.lower()

        if "sales" in lower or "revenue" in lower:

            revenue_col = col

        if (
            "net_profit" in lower
            or "pat" in lower
            or "profit_after_tax" in lower
        ):

            profit_col = col

    if revenue_col:

        fig = px.bar(
            pl,
            x="year",
            y=revenue_col,
            title="Revenue"
        )

        st.plotly_chart(
            fig,
            width="stretch"
        )

    if profit_col:

        fig = px.bar(
            pl,
            x="year",
            y=profit_col,
            title="Net Profit"
        )

        st.plotly_chart(
            fig,
            width="stretch"
        )

if not ratios.empty:

    fig = px.line(
        ratios,
        x="year",
        y=[
            "return_on_equity_pct",
            "return_on_capital_employed_pct",
        ],
        markers=True,
        title="ROE vs ROCE"
    )

    st.plotly_chart(
        fig,
        width="stretch"
    )