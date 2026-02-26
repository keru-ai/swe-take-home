import sqlite3
from typing import Optional

from fastapi import APIRouter, Depends, HTTPException

from app.db import get_db

router = APIRouter(tags=["search"])


@router.get("/search")
def search(
    q: str = "",
    source_type: Optional[str] = None,
    limit: int = 20,
    offset: int = 0,
    db: sqlite3.Connection = Depends(get_db),
):
    """Search across document chunks.

    Use the chunks_fts table (FTS5) for full-text search.
    See db/schema.sql for the full database schema.

    This endpoint should:
    - search over the document chunks in the database
    - support pagination via limit/offset
    - optionally filter by source_type (sec_10k, earnings_transcript)
    - return relevant snippets and document metadata with each result

    Example FTS5 query:

        SELECT chunk_id, document_id, source_type, title, published_at,
               snippet(chunks_fts, 5, '<b>', '</b>', '...', 32) AS snippet,
               rank
        FROM chunks_fts
        WHERE chunks_fts MATCH 'revenue growth'
        ORDER BY rank
        LIMIT 20 OFFSET 0;
    """
    raise HTTPException(status_code=501, detail="Search not implemented")
