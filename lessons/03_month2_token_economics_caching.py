"""Lesson 03 (Month 2 • Layer 2): Token Economics & Prompt/Response Caching.

Video Timestamp: https://www.youtube.com/watch?v=qi95XCEGgrA&t=620s
Key Takeaway: Context Engineering = controlling what & how much you feed the LLM,
plus caching repeated/similar queries to cut API cost & latency by 50%+.
"""

import time

CACHE: dict[str, str] = {}


def normalize_query(q: str) -> str:
    return " ".join(q.lower().strip().rstrip("?!.").split())


def ask_llm_with_cache(query: str) -> tuple[str, float, bool]:
    key = normalize_query(query)
    t0 = time.perf_counter()
    if key in CACHE:
        return CACHE[key], (time.perf_counter() - t0) * 1000, True

    # Simulate expensive LLM call (e.g., 250ms)
    time.sleep(0.25)
    answer = f"[LLM Answer for '{query}']"
    CACHE[key] = answer
    return answer, (time.perf_counter() - t0) * 1000, False


if __name__ == "__main__":
    for q in ["Hi, how are you?", "  hi, how are you  ", "What is RAG?", "What is RAG?!"]:
        ans, ms, hit = ask_llm_with_cache(q)
        status = "CACHE HIT (0 tokens!)" if hit else "LLM CALL"
        print(f"{status:22s} | {ms:6.1f} ms | {ans}")
