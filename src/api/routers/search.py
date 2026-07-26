from fastapi import APIRouter
from src.api.database import execute_query

router = APIRouter(
    prefix="/search",
    tags=["Search"]
)


@router.get("/")
def search_company(q: str = ""):

    if q.strip() == "":
        return []

    rows = execute_query(
        """
        SELECT
            id,
            company_name,
            company_id
        FROM companies
        WHERE
            company_name LIKE ?
            OR company_id LIKE ?
        ORDER BY company_name
        LIMIT 20
        """,
        (f"%{q}%", f"%{q}%")
    )

    return rows