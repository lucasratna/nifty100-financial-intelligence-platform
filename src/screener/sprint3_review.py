import sqlite3
import pandas as pd

from src.screener.engine import ScreenerEngine

print("=" * 70)
print("SPRINT 3 VALIDATION")
print("=" * 70)

engine = ScreenerEngine()

# -------------------------------------------------------
# Validate all presets
# -------------------------------------------------------

presets = [
    "quality_compounder",
    "value_pick",
    "growth_accelerator",
    "dividend_champion",
    "debt_free_bluechip",
    "turnaround_watch",
]

print("\nPreset Validation\n")

for preset in presets:

    df = engine.run_preset(preset)

    print(f"{preset:25} -> {len(df)} companies")

engine.close()

# -------------------------------------------------------
# Peer Groups
# -------------------------------------------------------

conn = sqlite3.connect("nifty100.db")

peer = pd.read_sql(
    """
    SELECT DISTINCT peer_group_name
    FROM peer_groups
    ORDER BY peer_group_name
    """,
    conn,
)

print("\nPeer Groups\n")

for g in peer["peer_group_name"]:
    print("•", g)

# -------------------------------------------------------
# Radar Charts
# -------------------------------------------------------

from pathlib import Path

radar = Path("reports/radar_charts")

count = len(list(radar.glob("*.png")))

print("\nRadar Charts Generated :", count)

# -------------------------------------------------------
# Peer Workbook
# -------------------------------------------------------

peer_file = Path("output/peer_comparison.xlsx")

print("Peer Workbook Exists :", peer_file.exists())

# -------------------------------------------------------
# Screener Workbook
# -------------------------------------------------------

screen_file = Path("output/screener_output.xlsx")

print("Screener Workbook Exists :", screen_file.exists())

# -------------------------------------------------------
# Peer Percentiles
# -------------------------------------------------------

percentiles = pd.read_sql(
    """
    SELECT COUNT(*) total
    FROM peer_percentiles
    """,
    conn,
)

print("\nPeer Percentile Rows")

print(percentiles)

conn.close()

print("\n" + "=" * 70)
print("SPRINT 3 REVIEW COMPLETED")
print("=" * 70)