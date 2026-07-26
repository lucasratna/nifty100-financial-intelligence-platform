from fastapi import APIRouter, HTTPException

from src.api.database import execute_one

router = APIRouter(
    prefix="/valuation",
    tags=["Valuation"]
)


@router.get("/{company_id}")
def valuation(company_id: str):

    company = execute_one("""
        SELECT
            company_name,
            face_value,
            book_value,
            roe_percentage,
            roce_percentage
        FROM companies
        WHERE id = ?
    """, (company_id,))

    if not company:
        raise HTTPException(
            status_code=404,
            detail="Company not found"
        )

    return company