"""Lesson 06 (Months 3–4 • Layer 3): Custom MCP (Model Context Protocol) Server Demo.

Video Timestamp: https://www.youtube.com/watch?v=qi95XCEGgrA&t=1245s
Key Takeaway: MCP is the 'USB-C port of AI' — any AI agent can discover and call
your tools via a standard JSON-RPC interface (tools/list, tools/call).
"""

import json

TOOLS = [
    {
        "name": "get_student_progress",
        "description": "Fetch a student's completed AI roadmap modules.",
        "inputSchema": {"type": "object", "properties": {"student": {"type": "string"}}, "required": ["student"]},
    }
]


def handle_mcp_request(req: dict) -> dict:
    method = req.get("method")
    req_id = req.get("id")

    if method == "tools/list":
        return {"jsonrpc": "2.0", "id": req_id, "result": {"tools": TOOLS}}

    if method == "tools/call":
        params = req.get("params", {})
        if params.get("name") == "get_student_progress":
            student = params.get("arguments", {}).get("student", "Unknown")
            return {
                "jsonrpc": "2.0",
                "id": req_id,
                "result": {"content": [{"type": "text", "text": f"{student}: Completed Month 1–3"}]},
            }

    return {"jsonrpc": "2.0", "id": req_id, "error": {"code": -32601, "message": "Method not found"}}


if __name__ == "__main__":
    for sample in [
        {"jsonrpc": "2.0", "id": 1, "method": "tools/list"},
        {"jsonrpc": "2.0", "id": 2, "method": "tools/call", "params": {"name": "get_student_progress", "arguments": {"student": "Aashish"}}},
    ]:
        print(json.dumps(handle_mcp_request(sample), indent=2))
