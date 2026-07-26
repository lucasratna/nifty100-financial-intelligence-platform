from fastapi import APIRouter, HTTPException

from src.api.database import (
    execute_query,
    execute_one,
    execute_commit
)

router = APIRouter(
    prefix="/watchlist",
    tags=["Watchlist"]
)


@router.get("/")
def get_watchlist():

    return execute_query("""
        SELECT
            w.id,
            c.id AS company_id,
            c.company_name,
            c.company_logo,
            c.roe_percentage,
            c.roce_percentage,
            w.added_on
        FROM watchlist w
        JOIN companies c
            ON w.company_id = c.id
        ORDER BY w.added_on DESC
    """)


@router.post("/{company_id}")
def add_watchlist(company_id: str):

    company = execute_one(
        """
        SELECT id
        FROM companies
        WHERE id=?
        """,
        (company_id,)
    )

    if not company:
        raise HTTPException(
            status_code=404,
            detail="Company not found"
        )

    execute_commit(
        """
        INSERT OR IGNORE INTO watchlist(company_id)
        VALUES(?)
        """,
        (company_id,)
    )

    return {
        "message": "Company added to watchlist"
    }


@router.delete("/{company_id}")
def remove_watchlist(company_id: str):

    execute_commit(
        """
        DELETE FROM watchlist
        WHERE company_id=?
        """,
        (company_id,)
    )

    return {
        "message": "Company removed from watchlist"
    }