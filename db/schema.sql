-- Kepler Take-Home Database Schema
-- This file documents the structure of kepler_takehome.sqlite

PRAGMA foreign_keys = ON;

-- ============================================================
-- Companies
-- ============================================================
CREATE TABLE companies (
    id      TEXT PRIMARY KEY,   -- e.g. 'nflx', 'mrna', 'jpm'
    name    TEXT NOT NULL,
    ticker  TEXT NOT NULL UNIQUE
);

-- ============================================================
-- Documents
-- One row per source document (10-K filing, transcript, press release)
-- ============================================================
CREATE TABLE documents (
    id            TEXT PRIMARY KEY,   -- e.g. 'nflx-10k-2024'
    company_id    TEXT NOT NULL REFERENCES companies(id),
    source_type   TEXT NOT NULL CHECK(source_type IN ('sec_10k', 'earnings_transcript', 'press_release')),
    title         TEXT NOT NULL,
    published_at  TEXT NOT NULL,      -- ISO 8601 date, e.g. '2025-01-27'
    source_url    TEXT
);

-- ============================================================
-- Sections (SEC 10-K filings only)
-- Each section is a named part of the filing (Risk Factors, MD&A, etc.)
-- ============================================================
CREATE TABLE sections (
    id            TEXT PRIMARY KEY,   -- e.g. 'nflx-10k-2024-risk_factors'
    document_id   TEXT NOT NULL REFERENCES documents(id),
    section_key   TEXT NOT NULL,      -- e.g. 'risk_factors', 'mda', 'business_overview'
    title         TEXT NOT NULL,
    content       TEXT NOT NULL,
    ordinal       INTEGER NOT NULL
);

-- ============================================================
-- Chunks (the search unit)
-- Every searchable piece of content is a chunk.
-- For 10-K sections: one chunk per section (source_kind = 'section')
-- For transcripts/press releases: paragraph-level chunks (source_kind = 'chunk')
-- ============================================================
CREATE TABLE chunks (
    id            TEXT PRIMARY KEY,   -- e.g. 'nflx-10k-2024-risk_factors-c0'
    document_id   TEXT NOT NULL REFERENCES documents(id),
    source_kind   TEXT NOT NULL CHECK(source_kind IN ('section', 'chunk')),
    source_ref_id TEXT,               -- references sections.id when source_kind = 'section'
    ordinal       INTEGER NOT NULL,
    content       TEXT NOT NULL
);

CREATE INDEX idx_chunks_document_id ON chunks(document_id);
CREATE INDEX idx_sections_document_id ON sections(document_id);
CREATE INDEX idx_documents_company_id ON documents(company_id);
CREATE INDEX idx_documents_source_type ON documents(source_type);

-- ============================================================
-- Full-Text Search index
-- Standalone FTS5 table with denormalized fields for easy querying.
-- source_type and title are indexed (searchable).
-- chunk_id, document_id, published_at are UNINDEXED (carried for result
-- rendering but not tokenized).
-- ============================================================
CREATE VIRTUAL TABLE chunks_fts USING fts5(
    chunk_id UNINDEXED,
    document_id UNINDEXED,
    source_type,
    title,
    published_at UNINDEXED,
    content,
    tokenize='porter unicode61'
);
