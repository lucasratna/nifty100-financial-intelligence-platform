import pandas as pd


def normalize(series):
    """
    Normalize values to a 0–100 scale using min-max normalization.
    """

    series = series.fillna(0)

    minimum = series.min()
    maximum = series.max()

    if maximum == minimum:
        return pd.Series([50] * len(series), index=series.index)

    return ((series - minimum) / (maximum - minimum)) * 100


def calculate_quality_score(df):
    """
    Calculate Composite Quality Score.
    """

    df = df.copy()

    # Profitability (35%)

    roe = normalize(df["return_on_equity_pct"])
    roce = normalize(df["return_on_capital_employed_pct"])
    npm = normalize(df["net_profit_margin_pct"])

    profitability = (
        roe * 0.15
        + roce * 0.10
        + npm * 0.10
    )

    # Cash Flow (30%)

    fcf = normalize(df["free_cash_flow"])
    cash_quality = normalize(df["fcf_conversion"])
    positive_fcf = (df["free_cash_flow"] > 0).astype(int) * 100

    cash = (
        fcf * 0.15
        + cash_quality * 0.10
        + positive_fcf * 0.05
    )

    # Growth (20%)

    revenue = normalize(df["revenue_cagr_5yr"])
    pat = normalize(df["pat_cagr_5yr"])

    growth = (
        revenue * 0.10
        + pat * 0.10
    )

    # Leverage (15%)

    debt = 100 - normalize(df["debt_to_equity"])
    icr = normalize(df["interest_coverage"])

    leverage = (
        debt * 0.10
        + icr * 0.05
    )

    df["composite_quality_score"] = (
        profitability
        + cash
        + growth
        + leverage
    ).round(2)

    return df