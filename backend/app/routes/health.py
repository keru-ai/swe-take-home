import sqlite3

from fastapi import APIRouter, Depends

from app.db import get_db

router = APIRouter(tags=["health"])


@router.get("/health")
def health(db: sqlite3.Connection = Depends(get_db)):
    """Health check that verifies the database is accessible."""
    row = db.execute("SELECT COUNT(*) as count FROM companies").fetchone()
    return {
        "status": "ok",
        "companies": row["count"],
    }
