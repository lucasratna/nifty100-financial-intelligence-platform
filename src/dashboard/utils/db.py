import sqlite3
from pathlib import Path

import pandas as pd
import streamlit as st

# ======================================================
# DATABASE
# ======================================================

BASE_DIR = Path(__file__).resolve().parents[3]
DB_PATH = BASE_DIR / "nifty100.db"


def get_connection():
    return sqlite3.connect(DB_PATH)


# ======================================================
# COMPANY MASTER
# ======================================================

@st.cache_data(ttl=600)
def get_companies():

    conn = get_connection()

    query = """
    SELECT
        c.id AS company_id,
        c.company_name,
        s.broad_sector,
        s.sub_sector,
        c.website,
        c.about_company,
        c.chart_link
    FROM companies c
    LEFT JOIN sectors s
        ON c.id = s.company_id
    ORDER BY c.company_name
    """

    df = pd.read_sql(query, conn)

    conn.close()

    return df


# ======================================================
# FINANCIAL RATIOS
# ======================================================

@st.cache_data(ttl=600)
def get_ratios(year="Mar 2024"):

    conn = get_connection()

    query = """
    SELECT

        f.company_id,

        c.company_name,

        s.broad_sector,

        f.return_on_equity_pct,

        f.return_on_capital_employed_pct,

        f.net_profit_margin_pct,

        f.debt_to_equity,

        f.revenue_cagr_5yr,

        f.free_cash_flow,

        f.interest_coverage,

        f.asset_turnover

    FROM financial_ratios_final f

    JOIN companies c
        ON f.company_id = c.id

    LEFT JOIN sectors s
        ON c.id = s.company_id

    WHERE f.year = ?
    """

    df = pd.read_sql(
        query,
        conn,
        params=[year],
    )

    conn.close()

    return df
    # ======================================================
# PROFIT & LOSS
# ======================================================

@st.cache_data(ttl=600)
def get_pl(ticker):

    conn = get_connection()

    query = """
    SELECT *
    FROM profitandloss
    WHERE company_id = ?
    ORDER BY year
    """

    df = pd.read_sql(query, conn, params=[ticker])

    conn.close()

    return df


# ======================================================
# BALANCE SHEET
# ======================================================

@st.cache_data(ttl=600)
def get_bs(ticker):

    conn = get_connection()

    query = """
    SELECT *
    FROM balancesheet
    WHERE company_id = ?
    ORDER BY year
    """

    df = pd.read_sql(query, conn, params=[ticker])

    conn.close()

    return df


# ======================================================
# CASH FLOW
# ======================================================

@st.cache_data(ttl=600)
def get_cf(ticker):

    conn = get_connection()

    query = """
    SELECT *
    FROM cashflow
    WHERE company_id = ?
    ORDER BY year
    """

    df = pd.read_sql(query, conn, params=[ticker])

    conn.close()

    return df


# ======================================================
# SECTORS
# ======================================================

@st.cache_data(ttl=600)
def get_sectors():

    conn = get_connection()

    query = """
    SELECT *
    FROM sectors
    ORDER BY broad_sector, company_id
    """

    df = pd.read_sql(query, conn)

    conn.close()

    return df


# ======================================================
# PEER GROUPS
# ======================================================

@st.cache_data(ttl=600)
def get_peers(group_name):

    conn = get_connection()

    query = """
    SELECT
        p.company_id,
        c.company_name,
        p.is_benchmark
    FROM peer_groups p
    JOIN companies c
        ON p.company_id = c.id
    WHERE p.peer_group_name = ?
    ORDER BY
        p.is_benchmark DESC,
        c.company_name
    """

    df = pd.read_sql(
        query,
        conn,
        params=[group_name],
    )

    conn.close()

    return df
    # ======================================================
# DASHBOARD SUMMARY
# ======================================================

@st.cache_data(ttl=600)
def get_dashboard_summary(year="Mar 2024"):

    conn = get_connection()

    query = """
    SELECT

        AVG(return_on_equity_pct) AS avg_roe,

        AVG(debt_to_equity) AS avg_de,

        AVG(revenue_cagr_5yr) AS avg_revenue_cagr,

        COUNT(company_id) AS total_companies,

        SUM(
            CASE
                WHEN debt_to_equity <= 0.10
                THEN 1
                ELSE 0
            END
        ) AS debt_free

    FROM financial_ratios_final

    WHERE year = ?
    """

    df = pd.read_sql(query, conn, params=[year])

    conn.close()

    return df.iloc[0]


# ======================================================
# SECTOR DISTRIBUTION
# ======================================================

@st.cache_data(ttl=600)
def get_sector_distribution():

    conn = get_connection()

    query = """
    SELECT

        broad_sector,

        COUNT(company_id) AS company_count

    FROM sectors

    GROUP BY broad_sector

    ORDER BY company_count DESC
    """

    df = pd.read_sql(query, conn)

    conn.close()

    return df


# ======================================================
# TOP QUALITY COMPANIES
# ======================================================

@st.cache_data(ttl=600)
def get_top_companies(limit=5):

    conn = get_connection()

    query = """
    SELECT

        cs.company_id,

        c.company_name,

        s.broad_sector,

        cs.overall_score,

        cs.rating

    FROM company_score cs

    JOIN companies c
        ON cs.company_id = c.id

    LEFT JOIN sectors s
        ON cs.company_id = s.company_id

    ORDER BY cs.overall_score DESC

    LIMIT ?
    """

    df = pd.read_sql(query, conn, params=[limit])

    conn.close()

    return df


# ======================================================
# VALUATION
# ======================================================

@st.cache_data(ttl=600)
def get_valuation(ticker):

    conn = get_connection()

    try:

        df = pd.read_sql(
            """
            SELECT *
            FROM valuation_summary
            WHERE company_id = ?
            """,
            conn,
            params=[ticker],
        )

    except Exception:

        df = pd.DataFrame()

    conn.close()

    return df