# Project 1: Production Hybrid RAG Assistant (With Automated Evals)

> Built following Layer 1, Layer 2 & Layer 4 of the **2027 AI Engineer Roadmap** — replacing generic "Chat with PDF" wrappers with Hybrid Search (BM25 + Semantic Similarity + Exact ID Re-ranking), Line Citations, Prompt Caching, PII Guardrails, and Automated Evals.

## Automated Eval Scoreboard (Verified)
| Metric | Score | Notes |
|---|---|---|
| **Overall Accuracy** | **10 / 10 (100.0%)** | Exact ID + Semantic + Anti-Hallucination + PII Guardrails |
| **Average Latency** | **0.41 ms** | Sub-millisecond local retrieval + `0.00 ms` cache hits |
| **Hallucination Rate** | **0.0%** | Strict `"I don't know"` fallback on out-of-scope queries |
| **Citation Grounding** | **100%** | Every valid answer returns `doc_id • Line #` |

## Architecture
- [`rag_engine.py`](./rag_engine.py) — Hybrid BM25 + Trigram Cosine + Exact-ID Re-ranker + Normalized Query Cache + PII Guardrail.
- [`data/policies.md`](./data/policies.md) — Line-numbered FinTech/Delivery refund policy rules.
- [`evals/run_evals.py`](./evals/run_evals.py) — 10-case automated evaluation suite (run anytime with `python evals/run_evals.py`).
- [`app.py`](./app.py) — Async **FastAPI + Pydantic** REST server (`/ask`, `/health`, `/stats`).

## Quick Start
```powershell
# 1. Run Automated Evals (no external packages needed)
python evals/run_evals.py

# 2. (Optional) Start FastAPI Production Server
pip install -r requirements.txt
uvicorn app:app --reload
```
