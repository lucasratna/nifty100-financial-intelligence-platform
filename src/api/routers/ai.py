from fastapi import APIRouter, HTTPException
from src.api.database import execute_query

router = APIRouter(
    prefix="/ai",
    tags=["AI Insights"]
)

@router.get("/{company_id}")
def ai_insights(company_id: str):
    try:
        rows = execute_query(
            """
            SELECT pros, cons
            FROM prosandcons
            WHERE company_id = ?
            """,
            (company_id,)
        )

        print(rows)

        if not rows:
            return {
                "company_id": company_id,
                "pros": [],
                "cons": [],
                "summary": "No AI insights available."
            }

        pros = []
        cons = []

        for row in rows:
            if row["pros"]:
                pros.append(row["pros"])

            if row["cons"]:
                cons.append(row["cons"])

        summary = (
            "Overall the company appears fundamentally strong."
            if len(pros) >= len(cons)
            else "The company has several weaknesses. Invest carefully."
        )

        return {
            "company_id": company_id,
            "pros": pros,
            "cons": cons,
            "summary": summary,
        }

    except Exception as e:
        print("AI ERROR:", e)
        raise HTTPException(status_code=500, detail=str(e))