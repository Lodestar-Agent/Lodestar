"""Generic framework adapter.

This is the lowest-common-denominator adapter: a single function that
takes a dict of inputs and returns a memo string. Almost every agent
framework (LangChain, LlamaIndex, AutoGen, CrewAI, etc.) can wrap a
callable like this as a tool.

Example with LangChain:

    from langchain.tools import Tool
    from lodestar.adapters.generic import lodestar_tool

    tool = Tool(
        name="lodestar_pricing_memo",
        description="Generate a pricing memo for an AI-native product.",
        func=lodestar_tool,
    )
"""
from __future__ import annotations

from typing import Any

from lodestar.agent import Lodestar, PricingInputs

# A canonical JSON-schema description of the inputs, so frameworks that
# auto-generate tool schemas can pick it up.
TOOL_SCHEMA: dict[str, Any] = {
    "name": "lodestar_pricing_memo",
    "description": (
        "Generate a structured pricing memo for an AI-native product. "
        "Returns markdown with diagnosis, three model options, a "
        "recommendation, comparables, contract structure, and an "
        "objection playbook. Built on the a16z thesis on outcome-based "
        "pricing for AI-native companies."
    ),
    "input_schema": {
        "type": "object",
        "properties": {
            "product": {
                "type": "string",
                "description": "One-sentence description of the product.",
            },
            "current_pricing": {
                "type": "string",
                "description": "Current pricing model and ACV range, if any.",
            },
            "replaces": {
                "type": "string",
                "description": (
                    "What the AI replaces or augments (e.g. '2 FTE claims "
                    "adjusters per 1000 claims/month')."
                ),
            },
            "unit_cost_per_job": {
                "type": "number",
                "description": "Inference + infra cost per core action, USD.",
            },
            "status_quo_cost": {
                "type": "string",
                "description": "What the customer pays today for this outcome.",
            },
            "sales_motion": {
                "type": "string",
                "enum": ["plg", "mid-market", "enterprise"],
                "description": "Primary go-to-market motion.",
            },
            "has_existing_customers": {
                "type": "boolean",
                "description": (
                    "True if the founder has existing seat-based customers "
                    "to migrate."
                ),
                "default": False,
            },
            "extra_context": {
                "type": "string",
                "description": "Anything else worth knowing.",
            },
        },
        "required": ["product", "replaces"],
    },
}


def lodestar_tool(**kwargs: Any) -> str:
    """Generate a pricing memo. Compatible with most agent frameworks."""
    inputs = PricingInputs(**kwargs)
    agent = Lodestar()
    return agent.generate(inputs=inputs)
