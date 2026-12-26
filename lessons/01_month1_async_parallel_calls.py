"""Lesson 01 (Month 1 • Layer 1): Production Python — Async Parallel API Calls.

Video Timestamp: https://www.youtube.com/watch?v=qi95XCEGgrA&t=390s
Key Takeaway: Never wait one-by-one when firing 150 LLM API calls. Use asyncio.gather()
to run I/O-bound calls in parallel!
"""

import asyncio
import time


async def fake_llm_call(call_id: int, prompt: str) -> dict:
    """Simulate a 0.3s network call to an LLM API (OpenAI / Gemini / Anthropic)."""
    await asyncio.sleep(0.3)
    return {"id": call_id, "prompt": prompt, "reply": f"Response #{call_id}"}


async def main() -> None:
    prompts = [f"Summarize policy #{i}" for i in range(1, 11)]

    t0 = time.perf_counter()
    # Fire all 10 API calls concurrently instead of waiting 10 * 0.3s = 3.0s
    results = await asyncio.gather(*(fake_llm_call(i, p) for i, p in enumerate(prompts, 1)))
    elapsed = time.perf_counter() - t0

    print(f"Completed {len(results)} parallel LLM calls in {elapsed:.2f}s (sequential would take ~3.0s)")
    print("Sample:", results[0])


if __name__ == "__main__":
    asyncio.run(main())
