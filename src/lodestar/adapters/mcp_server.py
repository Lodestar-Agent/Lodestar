"""MCP (Model Context Protocol) server adapter for Lodestar.

Exposes Lodestar as an MCP tool that any MCP-compatible client (Claude
Desktop, the Claude Agent SDK, etc.) can discover and call.

Run with:
    lodestar serve --mcp

Or programmatically:
    from lodestar.adapters.mcp_server import run_mcp_server
    run_mcp_server()
"""
from __future__ import annotations

import asyncio
import json
import sys
from typing import Any

from lodestar.adapters.generic import TOOL_SCHEMA, lodestar_tool


def _build_capabilities() -> dict[str, Any]:
    return {
        "tools": [TOOL_SCHEMA],
    }


async def _handle_request(request: dict[str, Any]) -> dict[str, Any]:
    """Handle a single JSON-RPC request following the MCP spec."""
    method = request.get("method")
    request_id = request.get("id")

    if method == "initialize":
        return {
            "jsonrpc": "2.0",
            "id": request_id,
            "result": {
                "protocolVersion": "2024-11-05",
                "capabilities": {"tools": {}},
                "serverInfo": {"name": "lodestar", "version": "0.1.0"},
            },
        }
    if method == "tools/list":
        return {
            "jsonrpc": "2.0",
            "id": request_id,
            "result": {"tools": [TOOL_SCHEMA]},
        }
    if method == "tools/call":
        params = request.get("params", {})
        tool_name = params.get("name")
        if tool_name != TOOL_SCHEMA["name"]:
            return _error(request_id, -32601, f"Unknown tool: {tool_name}")
        try:
            arguments = params.get("arguments", {})
            memo = lodestar_tool(**arguments)
            return {
                "jsonrpc": "2.0",
                "id": request_id,
                "result": {
                    "content": [{"type": "text", "text": memo}],
                    "isError": False,
                },
            }
        except Exception as exc:  # noqa: BLE001
            return {
                "jsonrpc": "2.0",
                "id": request_id,
                "result": {
                    "content": [{"type": "text", "text": f"Error: {exc}"}],
                    "isError": True,
                },
            }
    return _error(request_id, -32601, f"Method not found: {method}")


def _error(request_id: Any, code: int, message: str) -> dict[str, Any]:
    return {
        "jsonrpc": "2.0",
        "id": request_id,
        "error": {"code": code, "message": message},
    }


async def _stdio_loop() -> None:
    """Read JSON-RPC requests from stdin, write responses to stdout."""
    loop = asyncio.get_event_loop()
    while True:
        line = await loop.run_in_executor(None, sys.stdin.readline)
        if not line:
            break
        try:
            request = json.loads(line)
        except json.JSONDecodeError:
            continue
        response = await _handle_request(request)
        sys.stdout.write(json.dumps(response) + "\n")
        sys.stdout.flush()


def run_mcp_server() -> None:
    """Run the Lodestar MCP server over stdio."""
    asyncio.run(_stdio_loop())


if __name__ == "__main__":
    run_mcp_server()
