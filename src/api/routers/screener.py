from fastapi import APIRouter
from src.api.database import execute_query

router = APIRouter(
    prefix="/screener",
    tags=["Screener"]
)


@router.get("/")
def screener(
    min_roe: float = 0,
    max_de: float = 100,
    min_roce: float = 0
):
    query = """
    SELECT
        c.id,
        c.company_name,
        fr.return_on_equity_pct,
        fr.return_on_capital_employed_pct,
        fr.debt_to_equity
    FROM companies c
    JOIN financial_ratios fr
        ON c.id = fr.company_id
    WHERE
        fr.return_on_equity_pct >= ?
        AND fr.debt_to_equity <= ?
        AND fr.return_on_capital_employed_pct >= ?
    ORDER BY
        fr.return_on_equity_pct DESC
    """

    rows = execute_query(
        query,
        (
            min_roe,
            max_de,
            min_roce
        )
    )

    return rows