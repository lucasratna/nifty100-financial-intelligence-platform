from fastapi import APIRouter, HTTPException

from src.api.database import execute_one

router = APIRouter(
    prefix="/report",
    tags=["Company Report"]
)


@router.get("/{company_id}")
def company_report(company_id: str):

    company = execute_one(
        """
        SELECT
            id,
            company_name,
            roe_percentage,
            roce_percentage,
            book_value,
            face_value,
            market_cap,
            current_price,
            stock_pe,
            dividend_yield
        FROM companies
        WHERE id = ?
        """,
        (company_id,)
    )

    if not company:
        raise HTTPException(
            status_code=404,
            detail="Company not found"
        )

    return company