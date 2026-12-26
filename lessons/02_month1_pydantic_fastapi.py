"""Lesson 02 (Month 1 • Layer 1): Type Hints, Pydantic Structured JSON & FastAPI Pattern.

Video Timestamp: https://www.youtube.com/watch?v=qi95XCEGgrA&t=425s
Key Takeaway: Use Pydantic to force structured JSON from LLMs, and FastAPI for async backends.
Install real packages with: uv pip install pydantic fastapi uvicorn
"""

from dataclasses import dataclass
import json


@dataclass
class RefundDecision:
    """Structured output schema (mirrors Pydantic BaseModel)."""

    order_id: str
    eligible: bool
    confidence: float
    reason: str

    def to_json(self) -> str:
        if not (0.0 <= self.confidence <= 1.0):
            raise ValueError("confidence must be between 0.0 and 1.0")
        return json.dumps(self.__dict__, indent=2)


def parse_llm_json(raw_json: str) -> RefundDecision:
    """Validate raw LLM JSON against our strict schema."""
    data = json.loads(raw_json)
    return RefundDecision(
        order_id=str(data["order_id"]),
        eligible=bool(data["eligible"]),
        confidence=float(data["confidence"]),
        reason=str(data["reason"]),
    )


if __name__ == "__main__":
    sample_llm_output = '{"order_id": "SWG-9942", "eligible": true, "confidence": 0.94, "reason": "Delayed > 45 mins"}'
    validated = parse_llm_json(sample_llm_output)
    print("Validated Structured JSON:\n" + validated.to_json())
