# Kepler SWE Take-Home

## Getting Started

**Please do not fork this repo or open pull requests against it.** Instead:

1. Clone this repo to your local machine
2. Create a **new, private repository** under your own GitHub account
3. Push the code there and do all your work in your repo
4. Share a link to your repo (or a zip) when you submit

---

## Overview

In this take-home, you'll work with a pre-built dataset of company financial documents and build a **searchable research experience**.

You will:

- Implement backend APIs for search and document viewing
- Define API schemas and types (Pydantic + TypeScript)
- Choose **one** extension track: a Search UI, or a Chat / Agent experience

This assignment is designed to take **~3 hours**. You may not finish everything — that's completely fine. Focus on the areas that best showcase your skills and prioritize accordingly. We value clarity and intentional tradeoffs over completeness.

---

## What's Provided

- A pre-seeded **SQLite database** with documents for ~100 public companies (10-K filings, earnings transcripts)
- A **FastAPI backend** skeleton with a working `/health` endpoint
- A **React + TypeScript frontend** skeleton with routing, a layout, and an API client
- A full-text search index (FTS5) already built into the database

You **do not** need to ingest any data. See `db/schema.sql` for the full database schema.

---

## Quick Start

### Requirements

- Python 3.11+
- Node 18+

### Backend

```bash
cd backend
python3 -m venv .venv
source .venv/bin/activate
pip3 install -r requirements.txt
uvicorn app.main:app --reload
```

Verify: `GET http://localhost:8000/health` should return `{"status": "ok", "companies": 107}`

The auto-generated API docs are at `http://localhost:8000/docs`.

### Frontend

```bash
cd frontend
npm install
npm run dev
```

Open `http://localhost:5173` — you should see the app shell with navigation.

---

## Your Tasks

### Part 1 — Core (required)

#### 1) Search endpoint

Implement `GET /search` to search across document chunks in the database.

It should:

- Accept a search query and return matching results
- Support pagination
- Optionally filter by document type (`sec_10k`, `earnings_transcript`)
- Return enough information to render a useful results list (titles, snippets, metadata)

The FTS5 virtual table `chunks_fts` is available for full-text search. Ranking can be simple — explain your approach in `DESIGN.md`.

#### 2) Document retrieval endpoint

Implement `GET /documents/{document_id}` to fetch a single document with its content.

It should:

- Return document metadata (title, type, date, etc.)
- Return the document's content items (sections for 10-K filings, chunks for transcripts), ordered correctly
- Return 404 for unknown IDs

#### 3) API schemas and types

- Define Pydantic models for your request/response shapes
- Define corresponding TypeScript types in the frontend

---

### Part 2 — Choose one track (required)

Pick **one**.

#### Track A — Search App (UI)

Wire up a search interface:

- Connect the search page to your `GET /search` endpoint
- Display results in a usable list
- Clicking a result should open the document viewer page
- Support pagination and filtering

Focus on functionality and correctness, not styling.

#### Track B — Agent / Chat App

Implement a `POST /chat` endpoint backed by an LLM and wire it to the chat page.

Bring your own API key (OpenAI, Anthropic, or another provider).

Your endpoint should:

- Accept a conversation history (list of role/content pairs)
- Retrieve relevant documents from the database and use them to ground the LLM's response (RAG)
- Return an assistant message that references real financial data — not generic or hallucinated answers
- Handle multi-turn conversation (the user may ask follow-ups)

Things we'll look at:

- How you construct the LLM prompt and manage context
- How you retrieve and select relevant documents for the query
- How the system handles conversation history as it grows
- Whether responses are grounded in actual data from the database

**Citations are optional (bonus).** If included, link back to specific documents or chunks so a user could verify the answer.

---

## Extensions (optional)

If you finish the core work and want to go further, here are some ideas. Pick whatever interests you — there's no expected order:

- Search relevance improvements (ranking, highlighting, query expansion)
- Faceted search or aggregations (counts by type, date filtering)
- Streaming chat responses
- Semantic search with embeddings
- Testing strategy (unit, integration, or e2e)
- Keyboard shortcuts, URL-driven search state
- Caching or performance optimizations
- Error handling and loading states
- Anything else you think a financial analyst doing company research would find valuable

---

## DESIGN.md (required)

Fill out the provided `DESIGN.md` template (1–2 pages). This is an important part of your submission — it's where you explain your thinking.

---

## What We Look For

- Clean, well-typed API design
- Correct search and pagination behavior
- Clear system boundaries between frontend and backend
- A working full-stack slice
- Thoughtful tradeoffs explained in DESIGN.md

## What We Don't Look For

- Perfect UI or CSS polish
- Full feature coverage
- Complex infrastructure

## AI Tools

You're welcome to use AI tools (Copilot, ChatGPT, Claude, etc.) — we encourage it. Be creative with how you use them. The only requirement is that you can explain any code in your submission. If we ask "why did you do it this way?", you should have a clear answer.

---

## Submission

When you're done, share a link to your **private repo** (or a zip). Do **not** open a pull request against this repo.

Please include:

- Any setup notes beyond what's in this README (e.g. environment variables for an LLM API key)
- Known limitations or things you'd do differently with more time
