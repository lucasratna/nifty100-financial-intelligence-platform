from fastapi import APIRouter, HTTPException

from src.api.database import execute_query, execute_one

router = APIRouter(
    prefix="/documents",
    tags=["Documents"]
)


@router.get("/")
def get_documents():
    """
    Returns all available annual reports.
    """
    return execute_query("""
        SELECT
            id,
            company_id,
            year,
            annual_report
        FROM documents
        ORDER BY year DESC
    """)


@router.get("/{document_id}")
def get_document(document_id: int):
    """
    Returns a single document by its ID.
    """

    doc = execute_one("""
        SELECT
            id,
            company_id,
            year,
            annual_report
        FROM documents
        WHERE id = ?
    """, (document_id,))

    if doc is None:
        raise HTTPException(
            status_code=404,
            detail="Document not found"
        )

    return doc