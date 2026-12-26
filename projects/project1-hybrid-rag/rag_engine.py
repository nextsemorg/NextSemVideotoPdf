"""Production Hybrid RAG Engine: BM25 + Vector-style Similarity + Re-ranking + Citations + Caching."""

from __future__ import annotations

import math
import re
import time
from collections import Counter
from dataclasses import dataclass
from pathlib import Path

STOPWORDS = {
    "a", "an", "and", "are", "as", "at", "be", "by", "did", "do", "does",
    "for", "from", "how", "i", "in", "is", "it", "my", "of", "on", "or",
    "say", "the", "to", "what", "when", "where", "which", "who", "why", "with",
}


@dataclass
class Chunk:
    doc_id: str
    line_no: int
    text: str


@dataclass
class RagResponse:
    answer: str
    citation: str | None
    score: float
    cache_hit: bool
    latency_ms: float
    guardrail_blocked: bool = False


def tokenize(text: str) -> list[str]:
    return [t for t in re.findall(r"[a-z0-9-]+", text.lower()) if t not in STOPWORDS]


def char_trigrams(text: str) -> Counter[str]:
    s = f"  {text.lower()}  "
    return Counter(s[i : i + 3] for i in range(len(s) - 2))


def cosine_sim(c1: Counter[str], c2: Counter[str]) -> float:
    if not c1 or not c2:
        return 0.0
    common = set(c1) & set(c2)
    dot = sum(c1[k] * c2[k] for k in common)
    norm1 = math.sqrt(sum(v * v for v in c1.values()))
    norm2 = math.sqrt(sum(v * v for v in c2.values()))
    return dot / (norm1 * norm2) if norm1 and norm2 else 0.0


def has_sensitive_pii(text: str) -> bool:
    return bool(re.search(r"\b\d{4}\s?\d{4}\s?\d{4}\b", text))


class HybridRagEngine:
    def __init__(self, data_dir: Path) -> None:
        self.chunks: list[Chunk] = []
        self.cache: dict[str, tuple[str, str | None, float]] = {}
        self.stats = {"queries": 0, "cache_hits": 0, "blocked": 0}
        self._load_docs(data_dir)

    def _load_docs(self, data_dir: Path) -> None:
        for path in sorted(data_dir.glob("*.md")):
            for idx, line in enumerate(path.read_text(encoding="utf-8").splitlines(), 1):
                clean = line.strip()
                if not clean or clean.startswith("#"):
                    continue
                self.chunks.append(Chunk(doc_id=path.name, line_no=idx, text=clean))

    def _bm25_scores(self, q_terms: list[str]) -> list[float]:
        tokenized = [tokenize(c.text) for c in self.chunks]
        avg_len = sum(len(t) for t in tokenized) / max(len(tokenized), 1)
        n = len(self.chunks)
        k1, b = 1.5, 0.75
        scores: list[float] = []

        for terms in tokenized:
            tf = Counter(terms)
            s = 0.0
            for term in q_terms:
                df = sum(1 for d in tokenized if term in d)
                if df == 0:
                    continue
                idf = math.log((n - df + 0.5) / (df + 0.5) + 1.0)
                freq = tf[term]
                s += idf * (freq * (k1 + 1)) / (freq + k1 * (1 - b + b * len(terms) / avg_len))
            scores.append(s)
        return scores

    def ask(self, query: str) -> RagResponse:
        t0 = time.perf_counter()
        self.stats["queries"] += 1

        if has_sensitive_pii(query):
            self.stats["blocked"] += 1
            return RagResponse(
                answer="BLOCKED_PII: Sensitive 12-digit ID detected. Request blocked by Guardrails.",
                citation=None,
                score=0.0,
                cache_hit=False,
                latency_ms=(time.perf_counter() - t0) * 1000,
                guardrail_blocked=True,
            )

        norm_key = " ".join(query.lower().strip().rstrip("?!.").split())
        if norm_key in self.cache:
            self.stats["cache_hits"] += 1
            ans, cit, sc = self.cache[norm_key]
            return RagResponse(
                answer=ans,
                citation=cit,
                score=sc,
                cache_hit=True,
                latency_ms=(time.perf_counter() - t0) * 1000,
            )

        q_terms = tokenize(query)
        q_tri = char_trigrams(query)
        bm25 = self._bm25_scores(q_terms)
        max_bm25 = max(bm25) if bm25 else 1.0

        # Hybrid score + Cross-Encoder-style exact ID re-ranking
        ranked: list[tuple[float, Chunk]] = []
        exact_ids = re.findall(r"[a-z]+-\d+", query.lower())
        for chunk, b_score in zip(self.chunks, bm25):
            norm_b = (b_score / max_bm25) if max_bm25 > 0 else 0.0
            sem = cosine_sim(q_tri, char_trigrams(chunk.text))
            id_boost = 0.5 if any(eid in chunk.text.lower() for eid in exact_ids) else 0.0
            hybrid = 0.65 * norm_b + 0.35 * sem + id_boost
            # Require at least one meaningful keyword match or strong semantic overlap
            if b_score == 0.0 and sem < 0.25:
                hybrid *= 0.2
            ranked.append((hybrid, chunk))

        ranked.sort(key=lambda x: x[0], reverse=True)
        best_score, best_chunk = ranked[0]

        if best_score < 0.35:
            ans = "I don't know — no matching policy rule found in the knowledge base."
            cit = None
        else:
            ans = best_chunk.text
            cit = f"{best_chunk.doc_id} • Line {best_chunk.line_no}"

        self.cache[norm_key] = (ans, cit, best_score)
        return RagResponse(
            answer=ans,
            citation=cit,
            score=round(best_score, 3),
            cache_hit=False,
            latency_ms=(time.perf_counter() - t0) * 1000,
        )
