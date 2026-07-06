import sqlite3
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from pathlib import Path

DB = "nifty100.db"

OUTPUT_DIR = Path("reports/radar_charts")
OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

METRICS = [
    "return_on_equity_pct",
    "return_on_capital_employed_pct",
    "net_profit_margin_pct",
    "debt_to_equity",
    "free_cash_flow",
    "pat_cagr_5yr",
    "revenue_cagr_5yr",
    "overall_score",
]

conn = sqlite3.connect(DB)

peer = pd.read_sql(
    """
    SELECT company_id,
           peer_group_name
    FROM peer_groups
    """,
    conn,
)

scores = pd.read_sql(
    """
    SELECT *
    FROM company_score
    """,
    conn,
)

ratios = pd.read_sql(
    """
    SELECT *
    FROM financial_ratios_final
    """,
    conn,
)

conn.close()

# Merge Overall Score
df = ratios.merge(
    scores[
        [
            "company_id",
            "year",
            "overall_score",
        ]
    ],
    on=["company_id", "year"],
    how="left",
)

# Latest financial year for each company
latest = (
    df.sort_values("year")
      .groupby("company_id")
      .tail(1)
)

latest = latest.merge(peer, on="company_id", how="left")

for group in latest["peer_group_name"].dropna().unique():

    peer_df = latest[
        latest["peer_group_name"] == group
    ]

    if peer_df.empty:
        continue

    peer_avg = peer_df[METRICS].mean(numeric_only=True)

    for _, row in peer_df.iterrows():

        values = row[METRICS].fillna(0).astype(float).values
        avg = peer_avg.values

        labels = [
            "ROE",
            "ROCE",
            "NPM",
            "D/E",
            "FCF",
            "PAT CAGR",
            "Revenue CAGR",
            "Score",
        ]

        angles = np.linspace(
            0,
            2 * np.pi,
            len(labels),
            endpoint=False,
        )

        values = np.concatenate((values, [values[0]]))
        avg = np.concatenate((avg, [avg[0]]))
        angles = np.concatenate((angles, [angles[0]]))

        fig = plt.figure(figsize=(8, 8))
        ax = plt.subplot(111, polar=True)

        ax.plot(
            angles,
            values,
            linewidth=2,
            label=row["company_id"],
        )

        ax.fill(
            angles,
            values,
            alpha=0.25,
        )

        ax.plot(
            angles,
            avg,
            "--",
            linewidth=2,
            label="Peer Average",
        )

        ax.set_thetagrids(
            angles[:-1] * 180 / np.pi,
            labels,
        )

        plt.title(
            f"{row['company_id']} ({group})",
            fontsize=12,
        )

        plt.legend(loc="upper right")

        plt.savefig(
            OUTPUT_DIR /
            f"{row['company_id']}_radar.png",
            dpi=200,
            bbox_inches="tight",
        )

        plt.close()

print("\n================================")
print("Radar Charts Generated")
print("================================")

print(f"\nSaved to: {OUTPUT_DIR}")