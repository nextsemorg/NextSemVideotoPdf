"""Lesson 05 (Months 3–4 • Layer 3): Pure Python Agent Loop + Human-in-the-Loop.

Video Timestamp: https://www.youtube.com/watch?v=qi95XCEGgrA&t=1070s
Key Takeaway: Before using LangGraph/PydanticAI, build a `while True` tool-calling loop
with max-step limits, retries, and Human-in-the-Loop approval for high-value actions.
"""


def tool_check_order(order_id: str) -> dict:
    return {"order_id": order_id, "amount_inr": 500000, "status": "delayed"}


def tool_send_refund(order_id: str, amount_inr: int, approved: bool) -> str:
    if not approved:
        return f"BLOCKED: Refund of Rs {amount_inr} for {order_id} rejected by human reviewer."
    return f"SUCCESS: Refund of Rs {amount_inr} processed for {order_id}."


def run_agent(order_id: str, auto_approve_test: bool = True) -> None:
    max_steps = 5
    step = 0
    state: dict = {"order": None, "done": False}

    while step < max_steps:
        step += 1
        if state["order"] is None:
            print(f"[Step {step}] Agent calling tool: check_order({order_id})")
            state["order"] = tool_check_order(order_id)
            continue

        amount = state["order"]["amount_inr"]
        # Human-in-the-Loop checkpoint for high-risk amounts (> Rs 10,000)
        approved = True if amount <= 10000 else auto_approve_test
        print(f"[Step {step}] Human-in-the-Loop check for Rs {amount}: approved={approved}")
        result = tool_send_refund(order_id, amount, approved)
        print(f"[Step {step}] Agent finished -> {result}")
        state["done"] = True
        break

    if not state["done"]:
        print("Agent stopped: max_steps reached!")


if __name__ == "__main__":
    run_agent("ORD-5LAKH", auto_approve_test=False)
