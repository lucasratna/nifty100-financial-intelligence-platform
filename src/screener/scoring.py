import pandas as pd
import numpy as np


# ==========================================================
# Normalize Metric (P10/P90 Winsorisation)
# ==========================================================

def normalize(series, higher_is_better=True):

    s = pd.to_numeric(series, errors="coerce")

    s = s.fillna(s.median())

    p10 = s.quantile(0.10)
    p90 = s.quantile(0.90)

    if p90 == p10:
        return pd.Series(50.0, index=s.index)

    s = s.clip(lower=p10, upper=p90)

    score = ((s - p10) / (p90 - p10)) * 100

    if not higher_is_better:
        score = 100 - score

    return score.clip(0, 100)


# ==========================================================
# Composite Quality Score
# ==========================================================

def calculate_quality_score(df):

    df = df.copy()

    # ------------------------------------------------------
    # Profitability (35%)
    # ------------------------------------------------------

    roe = normalize(df["return_on_equity_pct"])
    roce = normalize(df["return_on_capital_employed_pct"])
    npm = normalize(df["net_profit_margin_pct"])

    profitability = (
        roe * 0.15
        + roce * 0.10
        + npm * 0.10
    )

    # ------------------------------------------------------
    # Cash Quality (30%)
    # ------------------------------------------------------

    fcf = normalize(df["free_cash_flow"])

    if "cfo_quality" in df.columns:

        cfo_mapping = {
            "Weak": 25,
            "Moderate": 50,
            "Strong": 75,
            "Excellent": 100,
        }

        cfo = (
            df["cfo_quality"]
            .map(cfo_mapping)
            .fillna(50)
            .astype(float)
        )

    else:

        cfo = pd.Series(50.0, index=df.index)

    positive_fcf = (
        (pd.to_numeric(df["free_cash_flow"], errors="coerce") > 0)
        .astype(int)
        * 100
    )

    cash_quality = (
        fcf * 0.15
        + cfo * 0.10
        + positive_fcf * 0.05
    )

    # ------------------------------------------------------
    # Growth (20%)
    # ------------------------------------------------------

    revenue = normalize(df["revenue_cagr_5yr"])
    pat = normalize(df["pat_cagr_5yr"])

    growth = (
        revenue * 0.10
        + pat * 0.10
    )

    # ------------------------------------------------------
    # Leverage (15%)
    # ------------------------------------------------------

    debt = normalize(
        df["debt_to_equity"],
        higher_is_better=False,
    )

    if "interest_coverage" in df.columns:

        icr = normalize(df["interest_coverage"])

    else:

        icr = pd.Series(50.0, index=df.index)

    leverage = (
        debt * 0.10
        + icr * 0.05
    )

    # ------------------------------------------------------
    # Final Composite Score
    # ------------------------------------------------------

    df["composite_quality_score"] = (
        profitability
        + cash_quality
        + growth
        + leverage
    ).round(2)

    df["composite_quality_score"] = (
        df["composite_quality_score"]
        .fillna(0)
    )

    return df