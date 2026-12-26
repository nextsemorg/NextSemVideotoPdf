"""Lesson 04 (Month 2 • Layer 2): Production Hybrid RAG (BM25 + Citations + 'I don't know').

Video Timestamp: https://www.youtube.com/watch?v=qi95XCEGgrA&t=760s
Key Takeaway: Pure vector search fails on exact Order IDs (like Swiggy/Razorpay policies).
Combine BM25 keyword search + Citations (doc & line #) + strict 'I don't know' fallback.
"""

import math
import re
from collections import Counter

DOCS = [
    {"doc_id": "policy_refunds.md", "line": 12, "text": "Order ID SWG-1042: Full refund approved due to missing item."},
    {"doc_id": "policy_refunds.md", "line": 45, "text": "Standard delivery delay over 45 minutes qualifies for Rs 100 coupon."},
    {"doc_id": "policy_fraud.md", "line": 8, "text": "Order ID SWG-9999: Flagged for abuse, no automatic refund allowed."},
]


STOPWORDS = {"what", "is", "the", "for", "did", "to", "about", "a", "an", "of", "in", "on"}


def tokenize(text: str) -> list[str]:
    return [t for t in re.findall(r"[a-z0-9-]+", text.lower()) if t not in STOPWORDS]


def bm25_score(query: str, docs: list[dict], k1: float = 1.5, b: float = 0.75) -> list[tuple[float, dict]]:
    q_terms = tokenize(query)
    tokenized_docs = [tokenize(d["text"]) for d in docs]
    avg_len = sum(len(d) for d in tokenized_docs) / len(tokenized_docs)
    n_docs = len(docs)

    scored = []
    for doc, terms in zip(docs, tokenized_docs):
        tf = Counter(terms)
        score = 0.0
        for term in q_terms:
            df = sum(1 for d in tokenized_docs if term in d)
            if df == 0:
                continue
            idf = math.log((n_docs - df + 0.5) / (df + 0.5) + 1.0)
            freq = tf[term]
            score += idf * (freq * (k1 + 1)) / (freq + k1 * (1 - b + b * len(terms) / avg_len))
        scored.append((score, doc))
    return sorted(scored, key=lambda x: x[0], reverse=True)


def answer_with_grounding(query: str) -> str:
    ranked = bm25_score(query, DOCS)
    best_score, best_doc = ranked[0]
    if best_score < 0.2:
        return "I don't know — no matching policy rule found in the knowledge base."
    return (
        f"Answer: {best_doc['text']}\n"
        f"Citation: [{best_doc['doc_id']} • Line {best_doc['line']}] (BM25 score={best_score:.2f})"
    )


if __name__ == "__main__":
    print("Query 1:", answer_with_grounding("What is the rule for Order SWG-9999?"))
    print("\nQuery 2:", answer_with_grounding("What did Ram say to Shyam about okra?"))
