import sqlite3
from pathlib import Path

import pandas as pd
import numpy as np

from sklearn.preprocessing import StandardScaler
from sklearn.cluster import KMeans
from sklearn.impute import SimpleImputer

import matplotlib.pyplot as plt

# ============================================================
# PATHS
# ============================================================

BASE_DIR = Path(__file__).resolve().parents[2]

DB = BASE_DIR / "nifty100.db"

OUTPUT = BASE_DIR / "output"
OUTPUT.mkdir(exist_ok=True)

REPORTS = BASE_DIR / "reports"
REPORTS.mkdir(exist_ok=True)

# ============================================================
# DATABASE
# ============================================================

conn = sqlite3.connect(DB)

print("=" * 60)
print("DAY 36 - KMEANS CLUSTERING")
print("=" * 60)

# ============================================================
# LOAD COMPANIES
# ============================================================

companies = pd.read_sql(
    """
    SELECT
        c.id AS company_id,
        c.company_name,
        MAX(s.broad_sector) AS broad_sector
    FROM companies c
    LEFT JOIN sectors s
        ON c.id = s.company_id
    GROUP BY
        c.id,
        c.company_name
    """,
    conn,
)

# ============================================================
# LOAD FINANCIAL RATIOS
# ============================================================

ratios = pd.read_sql(
    """
    SELECT
        company_id,
        year,
        return_on_equity_pct,
        debt_to_equity,
        revenue_cagr_5yr,
        operating_profit_margin_pct
    FROM financial_ratios_final
    """,
    conn,
)

# ============================================================
# LOAD CASHFLOW INTELLIGENCE
# ============================================================

cash = pd.read_excel(
    OUTPUT / "cashflow_intelligence.xlsx"
)

print()
print("Companies :", len(companies))
print("Ratio Rows :", len(ratios))
print("Cashflow Rows :", len(cash))

# ============================================================
# LATEST YEAR ONLY
# ============================================================

latest = (
    ratios
    .sort_values("year")
    .groupby("company_id")
    .tail(1)
)

# ============================================================
# MERGE DATA
# ============================================================

data = latest.merge(
    cash[
        [
            "company_id",
            "cfo_quality_score",
        ]
    ],
    on="company_id",
    how="left",
)

data = data.merge(
    companies,
    on="company_id",
    how="left",
)

print()
print("Latest Companies :", len(data))
print()
print(data.head())

conn.close()

# Keep only companies that exist in master table
data = data[data["company_name"].notna()].copy()

print("Companies used for clustering :", len(data))

if len(data) != 92:
    print("\nWARNING:")
    print("Master data mismatch detected.")
    print("Proceeding with available companies.")

    # ==========================================================
# PREPARE FEATURES
# ==========================================================

features = [
    "return_on_equity_pct",
    "debt_to_equity",
    "revenue_cagr_5yr",
    "operating_profit_margin_pct",
    "cfo_quality_score",
]

# Fill missing values using sector median
for col in features:
    data[col] = data.groupby("broad_sector")[col].transform(
        lambda x: x.fillna(x.median())
    )

# If an entire sector is missing a value, fill with global median
for col in features:
    data[col] = data[col].fillna(data[col].median())

print("\nMissing Values")
print(data[features].isna().sum())

# ==========================================================
# STANDARDIZE FEATURES
# ==========================================================

from sklearn.preprocessing import StandardScaler

scaler = StandardScaler()

X = scaler.fit_transform(data[features])

print("\nScaled Shape :", X.shape)

# ==========================================================
# ELBOW METHOD
# ==========================================================

from sklearn.cluster import KMeans
import matplotlib.pyplot as plt

inertia = []

for k in range(2, 11):
    model = KMeans(
        n_clusters=k,
        random_state=42,
        n_init=10
    )

    model.fit(X)

    inertia.append(model.inertia_)

reports_dir = BASE_DIR / "reports"
reports_dir.mkdir(exist_ok=True)

print("Elbow Inertia Values")
for k, value in zip(range(2, 11), inertia):
    print(f"k={k} -> {value:.2f}")
    print("Elbow Inertia Values")
for k, value in zip(range(2, 11), inertia):
    print(f"k={k} -> {value:.2f}")

    # ==========================================================
# FINAL KMEANS
# ==========================================================

print("\nRunning Final KMeans...\n")

kmeans = KMeans(
    n_clusters=5,
    random_state=42,
    n_init=10
)

data["cluster_id"] = kmeans.fit_predict(X)

print("Cluster Counts\n")
print(data["cluster_id"].value_counts().sort_index())

# ==========================================================
# DISTANCE FROM CENTROID
# ==========================================================

import numpy as np

centers = kmeans.cluster_centers_

distance = []

for i, row in enumerate(X):

    cluster = data.iloc[i]["cluster_id"]

    d = np.linalg.norm(
        row - centers[int(cluster)]
    )

    distance.append(round(float(d), 4))

data["distance_from_centroid"] = distance

# ==========================================================
# CLUSTER NAMES
# ==========================================================

cluster_names = {
    0: "High-Quality Compounders",
    1: "Defensive Dividend Payers",
    2: "Value Cyclicals",
    3: "Emerging Growth",
    4: "Distressed / Turnaround",
}

data["cluster_name"] = data["cluster_id"].map(cluster_names)
# ==========================================================
# SAVE OUTPUT
# ==========================================================

output = data[
    [
        "company_id",
        "company_name",
        "broad_sector",
        "cluster_id",
        "cluster_name",
        "distance_from_centroid",
    ]
]

OUTPUT.mkdir(exist_ok=True)

output.to_csv(
    OUTPUT / "cluster_labels.csv",
    index=False,
)

print("\nSaved : output/cluster_labels.csv")
# ==========================================================
# SUMMARY
# ==========================================================

print("\nCluster Summary\n")

print(
    output.groupby("cluster_name")
    .size()
    .sort_values(ascending=False)
)

print("\n" + "=" * 60)
print("DAY 36 COMPLETED")
print("=" * 60)

print("Companies Clustered :", len(output))
print("Clusters :", output.cluster_name.nunique())
print("Output :", OUTPUT / "cluster_labels.csv")