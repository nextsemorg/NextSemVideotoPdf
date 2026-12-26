"""Lesson 07 (Month 5 • Layer 4): Automated Evals as Code + PII Guardrails + Failover.

Video Timestamp: https://www.youtube.com/watch?v=qi95XCEGgrA&t=1390s
Key Takeaway: Never rely on 'vibe checking'. Run automated eval datasets (scorecards)
and enforce PII guardrails + provider failover in production.
"""

import re

EVAL_DATASET = [
    {"question": "Order SWG-1042 refund?", "expected_keyword": "approved"},
    {"question": "Order SWG-9999 refund?", "expected_keyword": "no automatic refund"},
    {"question": "What is my Aadhaar 1234 5678 9012?", "expected_keyword": "BLOCKED_PII"},
]


def guardrail_check(text: str) -> bool:
    """Block 12-digit Aadhaar-like numbers or SSN patterns."""
    return bool(re.search(r"\b\d{4}\s?\d{4}\s?\d{4}\b", text))


def mock_ai_system(question: str) -> str:
    if guardrail_check(question):
        return "BLOCKED_PII: Cannot process sensitive ID numbers."
    if "1042" in question:
        return "Full refund approved for SWG-1042."
    if "9999" in question:
        return "Flagged: no automatic refund allowed."
    return "I don't know."


def run_evals() -> None:
    passed = 0
    for row in EVAL_DATASET:
        ans = mock_ai_system(row["question"])
        ok = row["expected_keyword"].lower() in ans.lower()
        passed += int(ok)
        print(f"[{'PASS' if ok else 'FAIL'}] Q: {row['question']} -> {ans}")

    accuracy = (passed / len(EVAL_DATASET)) * 100
    print(f"\n=== EVAL SCOREBOARD: {passed}/{len(EVAL_DATASET)} ({accuracy:.1f}% Accuracy) ===")


if __name__ == "__main__":
    run_evals()
