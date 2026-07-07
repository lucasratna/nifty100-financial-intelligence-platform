import sqlite3
from pathlib import Path
import pandas as pd

DB = "nifty100.db"

conn = sqlite3.connect(DB)

peer = pd.read_sql(
    "SELECT COUNT(*) AS total FROM peer_percentiles",
    conn,
)

ratios = pd.read_sql(
    "SELECT COUNT(*) AS total FROM financial_ratios_final",
    conn,
)

conn.close()

print("=" * 70)
print("NIFTY100 FINANCIAL INTELLIGENCE PLATFORM")
print("SPRINT 3 FINAL REPORT")
print("=" * 70)

print("\nCompleted Features")

features = [
    "Filter Engine",
    "6 Preset Screeners",
    "Composite Quality Score",
    "Screener Excel Export",
    "Peer Percentile Engine",
    "Peer Comparison Workbook",
    "Radar Charts",
    "SQLite Peer Percentiles",
]

for feature in features:
    print(f"✓ {feature}")

print("\nDeliverables")

deliverables = [
    ("output/screener_output.xlsx",
     Path("output/screener_output.xlsx").exists()),

    ("output/peer_comparison.xlsx",
     Path("output/peer_comparison.xlsx").exists()),

    ("reports/radar_charts",
     Path("reports/radar_charts").exists()),
]

for item, status in deliverables:

    print(
        f"{'✓' if status else '✗'} {item}"
    )

print("\nDatabase")

print(f"Financial Ratio Rows : {ratios.iloc[0,0]}")
print(f"Peer Percentiles     : {peer.iloc[0,0]}")

print("\nSprint Goal Check")

checks = [
    ("Peer workbook generated",
     Path("output/peer_comparison.xlsx").exists()),

    ("Screener workbook generated",
     Path("output/screener_output.xlsx").exists()),

    ("Radar charts generated",
     Path("reports/radar_charts").exists()),

    ("Peer percentiles populated",
     peer.iloc[0,0] > 0),
]

passed = 0

for name, status in checks:

    if status:
        passed += 1

    print(
        f"{'PASS' if status else 'FAIL'}  {name}"
    )

print("\n" + "=" * 70)

if passed == len(checks):

    print("SPRINT 3 STATUS : COMPLETE")

else:

    print("SPRINT 3 STATUS : NEEDS REVIEW")

print("=" * 70)