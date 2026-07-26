from fastapi import APIRouter, HTTPException

from src.api.database import execute_query, execute_one

router = APIRouter(
    prefix="/companies",
    tags=["Companies"]
)


@router.get("/")
def get_companies():

    return execute_query("""
        SELECT
            id,
            company_name,
            company_logo,
            roce_percentage,
            roe_percentage
        FROM companies
        ORDER BY company_name
    """)


@router.get("/{company_id}")
def company_profile(company_id: str):

    company = execute_one("""
        SELECT *
        FROM companies
        WHERE id=?
    """, (company_id,))

    if not company:
        raise HTTPException(404, "Company not found")

    ratios = execute_query("""
        SELECT *
        FROM financial_ratios
        WHERE company_id=?
        ORDER BY year
    """, (company_id,))

    score = execute_one("""
        SELECT *
        FROM company_score
        WHERE company_id=?
        ORDER BY year DESC
        LIMIT 1
    """, (company_id,))

    sector = execute_one("""
        SELECT *
        FROM sectors
        WHERE company_id=?
    """, (company_id,))

    return {
        "company": company,
        "ratios": ratios,
        "score": score,
        "sector": sector
    }


@router.get("/{company_id}/financials")
def financials(company_id: str):

    return execute_query("""
        SELECT *
        FROM financial_ratios
        WHERE company_id=?
        ORDER BY year
    """, (company_id,))