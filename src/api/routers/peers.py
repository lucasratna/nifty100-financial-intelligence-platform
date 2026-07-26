from fastapi import APIRouter
from src.api.database import execute_query

router = APIRouter(
    prefix="/peers",
    tags=["Peers"]
)


@router.get("/")
def peer_list():

    return execute_query("""
        SELECT
            id,
            company_name
        FROM companies
        ORDER BY company_name
    """)


@router.get("/{company_ids}")
def peer_compare(company_ids: str):

    ids = company_ids.split(",")

    placeholders = ",".join(["?"] * len(ids))

    query = f"""
    SELECT
        c.company_name,
        c.roe_percentage,
        c.roce_percentage,
        c.book_value,
        s.overall_score
    FROM companies c
    LEFT JOIN company_score s
        ON c.id = s.company_id
    WHERE c.id IN ({placeholders})
    """

    return execute_query(query, ids)