from fastapi import APIRouter

from src.api.database import execute_query

router = APIRouter(
    prefix="/portfolio",
    tags=["Portfolio"]
)


@router.get("/")
def portfolio():

    return execute_query("""
        SELECT
            c.company_name,
            c.roe_percentage,
            c.roce_percentage,
            c.book_value,
            s.overall_score
        FROM companies c
        LEFT JOIN company_score s
            ON c.id = s.company_id
        ORDER BY s.overall_score DESC
        LIMIT 20
    """)