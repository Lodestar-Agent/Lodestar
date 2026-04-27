"""Use Lodestar as a tool with any OpenAI-compatible client.

The OpenAI tool schema is structured slightly differently from
Anthropic's. This example converts Lodestar's schema and shows how
to wire up the call/response loop.

Works with: OpenAI, Together, Groq, Mistral, Ollama (with tools), etc.
"""
from __future__ import annotations

import json
import os

try:
    from openai import OpenAI
except ImportError as e:
    raise SystemExit(
        "This example requires the openai SDK: pip install openai"
    ) from e

from lodestar.adapters.generic import TOOL_SCHEMA, lodestar_tool


def to_openai_tool(schema: dict) -> dict:
    """Convert the Anthropic-style schema to OpenAI's function-calling format."""
    return {
        "type": "function",
        "function": {
            "name": schema["name"],
            "description": schema["description"],
            "parameters": schema["input_schema"],
        },
    }


def main() -> None:
    client = OpenAI(api_key=os.environ["OPENAI_API_KEY"])
    tools = [to_openai_tool(TOOL_SCHEMA)]

    messages = [
        {
            "role": "system",
            "content": (
                "You help founders think through pricing. Use the "
                "lodestar_pricing_memo tool when appropriate."
            ),
        },
        {
            "role": "user",
            "content": (
                "I'm building an AI agent that drafts and files insurance "
                "claims. We charge $300/seat/month. Replaces ~1 FTE per "
                "500 claims. Cost $0.40/claim. What pricing should we run?"
            ),
        },
    ]

    response = client.chat.completions.create(
        model="gpt-4o",
        messages=messages,
        tools=tools,
    )

    choice = response.choices[0]
    if choice.message.tool_calls:
        for call in choice.message.tool_calls:
            args = json.loads(call.function.arguments)
            result = lodestar_tool(**args)
            print("=== Lodestar memo ===\n")
            print(result)
    else:
        print(choice.message.content)


if __name__ == "__main__":
    main()
