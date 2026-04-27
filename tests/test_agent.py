"""Tests for the Lodestar agent.

These tests don't hit the live API. They verify that:
- PricingInputs serializes correctly
- The system prompt loads
- The tool schema is well-formed
"""
from __future__ import annotations

import json
from pathlib import Path

import pytest

from lodestar import PricingInputs
from lodestar.adapters.generic import TOOL_SCHEMA
from lodestar.examples import list_examples, load_example


def test_pricing_inputs_serializes_to_user_message():
    inputs = PricingInputs(
        product="AI claims agent",
        replaces="1 FTE per 500 claims",
        unit_cost_per_job=0.4,
        status_quo_cost="$120K/yr",
        sales_motion="enterprise",
    )
    msg = inputs.to_user_message()
    assert "AI claims agent" in msg
    assert "1 FTE per 500 claims" in msg
    assert "0.4" in msg
    assert "$120K/yr" in msg
    assert "enterprise" in msg


def test_pricing_inputs_omits_empty_fields():
    inputs = PricingInputs(product="X", replaces="Y")
    msg = inputs.to_user_message()
    assert "Product" in msg
    assert "Unit cost" not in msg


def test_pricing_inputs_includes_migration_flag():
    inputs = PricingInputs(
        product="X", replaces="Y", has_existing_customers=True
    )
    msg = inputs.to_user_message()
    assert "Migration Path" in msg


def test_system_prompt_exists_and_is_substantial():
    prompt_path = (
        Path(__file__).parent.parent
        / "src"
        / "lodestar"
        / "prompts"
        / "system.md"
    )
    text = prompt_path.read_text()
    assert "Lodestar" in text
    assert "WORLDVIEW" in text
    assert "OUTPUT FORMAT" in text
    assert len(text) > 2000


def test_tool_schema_is_well_formed():
    assert TOOL_SCHEMA["name"] == "lodestar_pricing_memo"
    assert "description" in TOOL_SCHEMA
    assert "input_schema" in TOOL_SCHEMA
    schema = TOOL_SCHEMA["input_schema"]
    assert schema["type"] == "object"
    assert "product" in schema["properties"]
    assert "replaces" in schema["properties"]
    # Schema must round-trip through JSON cleanly.
    json.dumps(TOOL_SCHEMA)


def test_examples_load():
    names = list_examples()
    assert "cursor" in names
    assert "harvey" in names
    assert "decagon" in names


@pytest.mark.parametrize("name", ["cursor", "harvey", "decagon"])
def test_each_example_has_required_fields(name: str):
    inputs = load_example(name)
    assert inputs.product
    assert inputs.replaces


def test_unknown_example_raises():
    with pytest.raises(KeyError):
        load_example("nonexistent_company_xyz")
