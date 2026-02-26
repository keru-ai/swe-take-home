const API_BASE = import.meta.env.VITE_API_URL ?? "http://localhost:8000";

export class ApiError extends Error {
  status: number;

  constructor(status: number, message: string) {
    super(message);
    this.name = "ApiError";
    this.status = status;
  }
}

async function request<T>(path: string, options?: RequestInit): Promise<T> {
  const url = `${API_BASE}${path}`;
  const res = await fetch(url, {
    headers: { "Content-Type": "application/json", ...options?.headers },
    ...options,
  });
  if (!res.ok) {
    const body = await res.json().catch(() => ({}));
    throw new ApiError(res.status, body.detail ?? res.statusText);
  }
  return res.json();
}

/**
 * Search for document chunks matching a query.
 */
export function searchDocuments(params: {
  q: string;
  source_type?: string;
  limit?: number;
  offset?: number;
}): Promise<unknown> /* TODO: replace with your search response type */ {
  const qs = new URLSearchParams();
  qs.set("q", params.q);
  if (params.source_type) qs.set("source_type", params.source_type);
  if (params.limit != null) qs.set("limit", String(params.limit));
  if (params.offset != null) qs.set("offset", String(params.offset));
  return request(`/search?${qs}`);
}

/**
 * Fetch a single document with its sections/chunks.
 */
export function getDocument(id: string): Promise<unknown> /* TODO: replace with your document response type */ {
  return request(`/documents/${encodeURIComponent(id)}`);
}

/**
 * Send a chat message (Track B).
 */
export function chat(
  messages: Array<{ role: string; content: string }>
): Promise<unknown> /* TODO: replace with your chat response type */ {
  return request("/chat", {
    method: "POST",
    body: JSON.stringify({ messages }),
  });
}
