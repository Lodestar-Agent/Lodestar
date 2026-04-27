"""Use Lodestar from inside a Claude Agent SDK agent as a tool.

The Lodestar tool schema is pre-built — just pass it through.

This example assumes you have the `anthropic` SDK installed. If you have
the dedicated Claude Agent SDK, the integration pattern is the same:
register `TOOL_SCHEMA` as a tool definition, and route invocations to
`lodestar_tool`.
"""
from __future__ import annotations

import os

from anthropic import Anthropic

from lodestar.adapters.generic import TOOL_SCHEMA, lodestar_tool


def main() -> None:
    client = Anthropic(api_key=os.environ["ANTHROPIC_API_KEY"])

    system = (
        "You are a research assistant. When the user asks for pricing "
        "strategy advice for an AI-native company, use the lodestar tool."
    )

    user_message = (
        "I'm building an AI agent that handles small-claims insurance "
        "filings end-to-end. We currently charge $200/seat/month. The AI "
        "replaces about 1.5 FTE adjusters per 800 claims. Inference costs "
        "us about $0.30 per claim. Help me figure out pricing."
    )

    response = client.messages.create(
        model="claude-opus-4-7",
        max_tokens=4096,
        system=system,
        tools=[TOOL_SCHEMA],
        messages=[{"role": "user", "content": user_message}],
    )

    # Walk the response, executing tool calls when Claude requests them.
    for block in response.content:
        if block.type == "tool_use" and block.name == TOOL_SCHEMA["name"]:
            result = lodestar_tool(**block.input)
            print("=== Lodestar memo ===\n")
            print(result)
        elif block.type == "text":
            print(block.text)


if __name__ == "__main__":
    main()
