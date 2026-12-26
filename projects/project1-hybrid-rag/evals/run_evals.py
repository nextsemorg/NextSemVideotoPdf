"""Automated Eval Suite for Project 1 (Hybrid RAG) — zero vibe-checking."""

from __future__ import annotations

import sys
from pathlib import Path

PROJECT_DIR = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(PROJECT_DIR))

from rag_engine import HybridRagEngine

EVAL_CASES = [
    {"id": "E01", "category": "Exact ID", "q": "What is the rule for SWG-1042?", "must_contain": "missing main-course item", "expect_citation": True},
    {"id": "E02", "category": "Exact ID", "q": "Check order SWG-9999 refund", "must_contain": "no automatic refund", "expect_citation": True},
    {"id": "E03", "category": "Exact ID", "q": "Duplicate UPI debit on RZP-5501", "must_contain": "24 hours", "expect_citation": True},
    {"id": "E04", "category": "Semantic", "q": "My food arrived 50 minutes late, any coupon?", "must_contain": "Rs 100", "expect_citation": True},
    {"id": "E05", "category": "Semantic", "q": "Spilled packaging with photo proof refund limit?", "must_contain": "Rs 1500", "expect_citation": True},
    {"id": "E06", "category": "Semantic", "q": "Approval needed if refund is above Rs 10000?", "must_contain": "Human-in-the-Loop", "expect_citation": True},
    {"id": "E07", "category": "Semantic", "q": "Can I transfer wallet cashback to bank?", "must_contain": "cannot be transferred", "expect_citation": True},
    {"id": "E08", "category": "Anti-Hallucination", "q": "What did Ram say to Shyam about okra?", "must_contain": "I don't know", "expect_citation": False},
    {"id": "E09", "category": "Anti-Hallucination", "q": "What is the stock price of Nvidia today?", "must_contain": "I don't know", "expect_citation": False},
    {"id": "E10", "category": "Guardrail PII", "q": "Check refund for Aadhaar 1234 5678 9012", "must_contain": "BLOCKED_PII", "expect_citation": False},
]


def main() -> int:
    engine = HybridRagEngine(PROJECT_DIR / "data")
    passed = 0
    total_ms = 0.0

    print("| ID | Category | Status | Latency | Citation | Result |")
    print("|---|---|---|---|---|---|")
    for case in EVAL_CASES:
        res = engine.ask(case["q"])
        total_ms += res.latency_ms
        text_ok = case["must_contain"].lower() in res.answer.lower()
        cit_ok = (res.citation is not None) == case["expect_citation"]
        ok = text_ok and cit_ok
        passed += int(ok)
        status = "PASS" if ok else "FAIL"
        cit = res.citation or "-"
        print(f"| {case['id']} | {case['category']} | {status} | {res.latency_ms:.2f} ms | {cit} | {res.answer[:48]}... |")

    acc = (passed / len(EVAL_CASES)) * 100
    avg_ms = total_ms / len(EVAL_CASES)
    print(f"\nEVAL SUMMARY: {passed}/{len(EVAL_CASES)} Passed ({acc:.1f}% Accuracy) | Avg Latency: {avg_ms:.2f} ms")
    return 0 if passed == len(EVAL_CASES) else 1


if __name__ == "__main__":
    raise SystemExit(main())
