from fastapi import APIRouter
from src.api.database import execute_query

router = APIRouter(
    prefix="/sectors",
    tags=["Sectors"]
)


@router.get("/")
def sector_summary():

    summary = execute_query("""
    SELECT
        s.broad_sector,
        COUNT(*) AS companies,
        ROUND(AVG(c.roe_percentage),2) AS avg_roe,
        ROUND(AVG(c.roce_percentage),2) AS avg_roce
    FROM sectors s
    JOIN companies c
        ON s.company_id = c.id
    GROUP BY s.broad_sector
    ORDER BY companies DESC
    """)

    marketcap = execute_query("""
    SELECT
        market_cap_category,
        COUNT(*) AS companies
    FROM sectors
    GROUP BY market_cap_category
    """)

    return {
        "summary": summary,
        "market_cap": marketcap
    }