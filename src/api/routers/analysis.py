from fastapi import APIRouter
import sqlite3
from pathlib import Path
import pandas as pd

router = APIRouter(
    prefix="/analysis",
    tags=["Analysis"]
)

BASE_DIR = Path(__file__).resolve().parents[3]
DB = BASE_DIR / "nifty100.db"


def get_conn():
    return sqlite3.connect(DB)


@router.get("/{company_id}")
def company_analysis(company_id: str):

    conn = get_conn()

    df = pd.read_sql(
        """
        SELECT *
        FROM analysis
        WHERE company_id=?
        """,
        conn,
        params=[company_id],
    )

    conn.close()

    if df.empty:
        return {"message": "No analysis found"}

    return df.iloc[0].to_dict()
    