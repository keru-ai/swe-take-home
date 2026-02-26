import sqlite3

from fastapi import APIRouter, Depends, HTTPException

from app.db import get_db

router = APIRouter(tags=["chat"])


@router.post("/chat")
def chat(body: dict, db: sqlite3.Connection = Depends(get_db)):
    """Chat endpoint for conversational document research (Track B).

    This endpoint should:
    - accept a list of messages [{role: "user"|"assistant", content: str}, ...]
    - retrieve relevant documents/chunks from the database (e.g. via FTS5)
    - pass the retrieved context + conversation history to an LLM
    - return an assistant message grounded in real financial data
    - optionally include citations linking back to specific documents or chunks

    You'll need to bring your own LLM API key. Set it via environment variable
    and document the setup in your README.
    """
    raise HTTPException(status_code=501, detail="Chat not implemented")
