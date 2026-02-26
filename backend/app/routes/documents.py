import sqlite3

from fastapi import APIRouter, Depends, HTTPException

from app.db import get_db

router = APIRouter(tags=["documents"])


@router.get("/documents/{document_id}")
def get_document(document_id: str, db: sqlite3.Connection = Depends(get_db)):
    """Retrieve a single document with its content.

    See db/schema.sql for the full database schema.

    This endpoint should:
    - look up the document by ID and return 404 if not found
    - return document metadata (title, source_type, dates, etc.)
    - return the document's content items (sections for 10-K filings,
      chunks for transcripts), ordered by ordinal
    """
    raise HTTPException(status_code=501, detail="Document retrieval not implemented")
