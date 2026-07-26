import sqlite3
from pathlib import Path

import numpy as np
import pandas as pd
import seaborn as sns

import matplotlib
matplotlib.use("Agg")

import matplotlib.pyplot as plt

# ============================================================
# PATHS
# ============================================================

BASE_DIR = Path(__file__).resolve().parents[2]

DB = BASE_DIR / "nifty100.db"

OUTPUT = BASE_DIR / "output"
REPORTS = BASE_DIR / "reports"

OUTPUT.mkdir(exist_ok=True)
REPORTS.mkdir(exist_ok=True)

# ============================================================
# LOAD DATA
# ============================================================

conn = sqlite3.connect(DB)

print("=" * 60)
print("DAY 37 - CLUSTER PROFILING & STATISTICS")
print("=" * 60)

clusters = pd.read_csv(
    OUTPUT / "cluster_labels.csv"
)

ratios = pd.read_sql(
    """
    SELECT *
    FROM financial_ratios_final
    """,
    conn,
)

companies = pd.read_sql(
    """
    SELECT
        id AS company_id,
        company_name
    FROM companies
    """,
    conn,
)

conn.close()

print(
    f"\nClusters Loaded : {len(clusters)}"
)

print(
    f"Financial Ratio Rows : {len(ratios)}"
)

# ============================================================
# LATEST YEAR DATA
# ============================================================

latest = (
    ratios
    .sort_values("year")
    .groupby("company_id")
    .tail(1)
)

latest = latest.merge(
    clusters,
    on="company_id",
    how="inner",
)

print(
    f"Latest Company Rows : {len(latest)}"
)

# ============================================================
# KPI COLUMNS
# ============================================================

kpis = [
    "return_on_equity_pct",
    "return_on_capital_employed_pct",
    "debt_to_equity",
    "revenue_cagr_5yr",
    "pat_cagr_5yr",
    "operating_profit_margin_pct",
    "interest_coverage",
    "asset_turnover",
    "free_cash_flow",
    "fcf_conversion",
]

# Ensure numeric
for col in kpis:
    latest[col] = pd.to_numeric(
        latest[col],
        errors="coerce",
    )

print(
    "\nKPI Columns Ready"
)
print(kpis)
# ============================================================
# CLUSTER PROFILING
# ============================================================

print("\nCalculating Cluster Profiles...\n")

cluster_profile = (
    latest
    .groupby("cluster_name")[kpis]
    .agg(["mean", "median"])
    .round(2)
)

print(cluster_profile)

cluster_profile.to_csv(
    OUTPUT / "cluster_profile.csv"
)

# ============================================================
# CLUSTER SUMMARY
# ============================================================

summary = (
    latest
    .groupby("cluster_name")
    .agg(
        company_count=("company_id", "count"),
        avg_roe=("return_on_equity_pct", "mean"),
        avg_roce=("return_on_capital_employed_pct", "mean"),
        avg_de=("debt_to_equity", "mean"),
        avg_rev_cagr=("revenue_cagr_5yr", "mean"),
        avg_pat_cagr=("pat_cagr_5yr", "mean"),
        avg_opm=("operating_profit_margin_pct", "mean"),
        avg_fcf=("free_cash_flow", "mean"),
    )
    .round(2)
)

print("\nCluster Summary\n")
print(summary)

summary.to_csv(
    OUTPUT / "cluster_summary.csv"
)

# ============================================================
# PORTFOLIO STATISTICS
# ============================================================

print("\nGenerating Portfolio Statistics...")

portfolio_stats = []

for metric in kpis:

    s = latest[metric].dropna()

    portfolio_stats.append({

        "metric": metric,

        "P10": round(s.quantile(0.10), 2),

        "P25": round(s.quantile(0.25), 2),

        "P50": round(s.quantile(0.50), 2),

        "P75": round(s.quantile(0.75), 2),

        "P90": round(s.quantile(0.90), 2),

        "Mean": round(s.mean(), 2),

        "Std": round(s.std(), 2),

        "Minimum": round(s.min(), 2),

        "Maximum": round(s.max(), 2),

    })

portfolio_stats = pd.DataFrame(portfolio_stats)

portfolio_stats.to_csv(
    OUTPUT / "portfolio_stats.csv",
    index=False,
)

print("\nPortfolio Statistics Generated")

print(portfolio_stats.head())
# ============================================================
# OUTLIER DETECTION (Z-SCORE)
# ============================================================

print("\nRunning Outlier Detection...")

outliers = []

for sector in latest["broad_sector"].dropna().unique():

    sector_df = latest[latest["broad_sector"] == sector].copy()

    if len(sector_df) < 3:
        continue

    for metric in kpis:

        mean = sector_df[metric].mean()
        std = sector_df[metric].std()

        if pd.isna(std) or std == 0:
            continue

        sector_df["z"] = (sector_df[metric] - mean) / std

        flagged = sector_df[sector_df["z"].abs() > 3]

        for _, row in flagged.iterrows():

            outliers.append({

                "company_id": row["company_id"],
                "company_name": row["company_name"],
                "sector": sector,
                "metric": metric,
                "value": round(row[metric], 2),
                "z_score": round(row["z"], 2),

            })

outliers = pd.DataFrame(outliers)

outlier_file = OUTPUT / "outlier_report.csv"

outliers.to_csv(
    outlier_file,
    index=False,
)

print(f"Outliers Found : {len(outliers)}")
print(f"Saved : {outlier_file}")

# ============================================================
# CORRELATION MATRIX
# ============================================================

print("\nGenerating Correlation Matrix...")

corr = latest[kpis].corr(method="pearson")

corr.to_csv(
    OUTPUT / "correlation_matrix.csv"
)

plt.figure(figsize=(12, 10))

sns.heatmap(
    corr,
    annot=True,
    cmap="RdYlGn",
    fmt=".2f",
    linewidths=0.5,
)

plt.title("Financial KPI Correlation Matrix")

plt.tight_layout()

heatmap = REPORTS / "correlation_heatmap.png"

plt.savefig(
    heatmap,
    dpi=300,
)

plt.close()

print(f"Heatmap Saved : {heatmap}")

# ============================================================
# CLUSTER DISTRIBUTION
# ============================================================

distribution = (
    latest["cluster_name"]
    .value_counts()
    .rename_axis("cluster_name")
    .reset_index(name="company_count")
)

distribution.to_csv(
    OUTPUT / "cluster_distribution.csv",
    index=False,
)

print("\nCluster Distribution")

print(distribution)
# ============================================================
# PORTFOLIO STATISTICS
# ============================================================

print("\nGenerating Portfolio Statistics...")

stats = []

for metric in kpis:

    s = latest[metric].dropna()

    stats.append({

        "metric": metric,

        "P10": round(s.quantile(0.10), 2),
        "P25": round(s.quantile(0.25), 2),
        "P50": round(s.quantile(0.50), 2),
        "P75": round(s.quantile(0.75), 2),
        "P90": round(s.quantile(0.90), 2),

        "Mean": round(s.mean(), 2),
        "Median": round(s.median(), 2),
        "Std": round(s.std(), 2),
        "Min": round(s.min(), 2),
        "Max": round(s.max(), 2),

    })

portfolio_stats = pd.DataFrame(stats)

portfolio_file = OUTPUT / "portfolio_stats.csv"

portfolio_stats.to_csv(
    portfolio_file,
    index=False,
)

print(f"\nPortfolio Statistics Saved : {portfolio_file}")
# ============================================================
# FINAL SUMMARY
# ============================================================

print("\n" + "=" * 60)
print("DAY 37 COMPLETED")
print("=" * 60)

print(f"Companies Profiled      : {len(latest)}")
print(f"Clusters               : {latest['cluster_id'].nunique()}")
print(f"Outliers Found         : {len(outliers)}")

print("\nGenerated Files")

print("-------------------------------------------")

print("✓ output/cluster_statistics.csv")
print("✓ output/portfolio_stats.csv")
print("✓ output/outlier_report.csv")
print("✓ output/cluster_distribution.csv")
print("✓ output/correlation_matrix.csv")
print("✓ reports/correlation_heatmap.png")

print("\nSprint 6 - Day 37 Completed Successfully.")
print("=" * 60)