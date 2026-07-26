from fastapi import APIRouter

from src.api.database import execute_query, execute_one

router = APIRouter(
    prefix="/dashboard",
    tags=["Dashboard"]
)


@router.get("/")
def dashboard():

    stats = execute_one("""
        SELECT
            COUNT(*) AS total_companies,
            COUNT(DISTINCT sector) AS total_sectors,
            ROUND(AVG(roe_percentage),2) AS average_roe,
            ROUND(AVG(roce_percentage),2) AS average_roce,
            ROUND(AVG(debt_to_equity),2) AS average_debt,
            ROUND(AVG(revenue_growth),2) AS average_growth
        FROM companies
    """)

    top_companies = execute_query("""
        SELECT
            company_name,
            roe_percentage
        FROM companies
        ORDER BY roe_percentage DESC
        LIMIT 10
    """)

    return {
        **stats,
        "top_companies": top_companies
    }