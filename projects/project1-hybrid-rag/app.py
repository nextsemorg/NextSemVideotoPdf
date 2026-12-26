"""FastAPI + Pydantic Production Server for Project 1 (Hybrid RAG)."""

from __future__ import annotations

from pathlib import Path
from fastapi import FastAPI
from pydantic import BaseModel

from rag_engine import HybridRagEngine

app = FastAPI(title="NextSem Production Hybrid RAG API", version="1.0.0")
engine = HybridRagEngine(Path(__file__).resolve().parent / "data")


class AskRequest(BaseModel):
    query: str


class AskResponse(BaseModel):
    answer: str
    citation: str | None
    score: float
    cache_hit: bool
    latency_ms: float
    guardrail_blocked: bool


@app.get("/health")
async def health() -> dict[str, str]:
    return {"status": "ok"}


@app.get("/stats")
async def stats() -> dict[str, int]:
    return engine.stats


@app.post("/ask", response_model=AskResponse)
async def ask(req: AskRequest) -> AskResponse:
    res = engine.ask(req.query)
    return AskResponse(**res.__dict__)
