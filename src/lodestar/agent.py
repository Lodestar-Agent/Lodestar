"""
Lodestar: pricing strategy agent for AI-native companies.

The Lodestar class is the main entry point. It wraps Anthropic's Claude API
with the Lodestar system prompt and produces structured pricing memos.

Example:
    from lodestar import Lodestar

    agent = Lodestar()
    memo = agent.generate(
        product="AI agent that processes insurance claims end-to-end",
        current_pricing="$500/seat/month",
        replaces="2 FTE claims adjusters per 1000 claims/month",
        unit_cost_per_job=0.40,
        status_quo_cost="$120K/yr per FTE",
        sales_motion="enterprise",
    )
    print(memo)
"""
from __future__ import annotations

import os
from collections.abc import Iterator
from dataclasses import dataclass
from pathlib import Path

try:
    from anthropic import Anthropic
except ImportError as e:
    raise ImportError(
        "Lodestar requires the `anthropic` package. Install with: "
        "pip install anthropic"
    ) from e


PROMPT_PATH = Path(__file__).parent / "prompts" / "system.md"
DEFAULT_MODEL = "claude-opus-4-7"
DEFAULT_MAX_TOKENS = 4096


@dataclass
class PricingInputs:
    """Structured inputs for a Lodestar pricing memo.

    All fields are optional at the dataclass level — Lodestar will ask
    clarifying questions if critical inputs are missing.
    """

    product: str | None = None
    """One-sentence description of what the product does and who it's for."""

    current_pricing: str | None = None
    """Current pricing model and ACV range, if any. Greenfield is fine."""

    replaces: str | None = None
    """What the AI replaces or augments. Critical for pricing logic."""

    unit_cost_per_job: float | None = None
    """Inference + infra cost per core action, in USD. Rough is fine."""

    status_quo_cost: str | None = None
    """What the customer pays today for this outcome (salary, BPO, tool)."""

    sales_motion: str | None = None
    """One of: 'plg', 'mid-market', 'enterprise'."""

    has_existing_customers: bool = False
    """If True, Lodestar will include a Migration Path section."""

    extra_context: str | None = None
    """Anything else worth knowing (regulatory constraints, prior pricing
    experiments, etc.)."""

    def to_user_message(self) -> str:
        """Format inputs as a user message for the agent."""
        lines = ["Here are my inputs for the pricing memo:\n"]
        labels = {
            "product": "Product",
            "current_pricing": "Current pricing",
            "replaces": "What the AI replaces/augments",
            "unit_cost_per_job": "Unit cost per job (USD)",
            "status_quo_cost": "Customer's status quo cost",
            "sales_motion": "Sales motion",
            "extra_context": "Additional context",
        }
        for field_name, label in labels.items():
            value = getattr(self, field_name)
            if value is not None and value != "":
                lines.append(f"- **{label}**: {value}")
        if self.has_existing_customers:
            lines.append(
                "- **Existing customers**: Yes (please include a Migration Path)"
            )
        return "\n".join(lines)


@dataclass
class LodestarConfig:
    """Configuration for the Lodestar agent."""

    api_key: str | None = None
    model: str = DEFAULT_MODEL
    max_tokens: int = DEFAULT_MAX_TOKENS
    temperature: float = 0.7
    custom_system_prompt: str | None = None
    """If provided, overrides the default Lodestar system prompt. Use this
    only if you're forking Lodestar for a different thesis."""


class Lodestar:
    """Pricing strategy agent for AI-native companies."""

    def __init__(self, config: LodestarConfig | None = None) -> None:
        self.config = config or LodestarConfig()
        api_key = self.config.api_key or os.environ.get("ANTHROPIC_API_KEY")
        if not api_key:
            raise ValueError(
                "No Anthropic API key found. Set ANTHROPIC_API_KEY in your "
                "environment or pass api_key to LodestarConfig."
            )
        self._client = Anthropic(api_key=api_key)
        self._system_prompt = (
            self.config.custom_system_prompt or PROMPT_PATH.read_text()
        )

    @property
    def system_prompt(self) -> str:
        """Return the system prompt currently in use."""
        return self._system_prompt

    def generate(
        self,
        product: str | None = None,
        current_pricing: str | None = None,
        replaces: str | None = None,
        unit_cost_per_job: float | None = None,
        status_quo_cost: str | None = None,
        sales_motion: str | None = None,
        has_existing_customers: bool = False,
        extra_context: str | None = None,
        inputs: PricingInputs | None = None,
    ) -> str:
        """Generate a pricing memo.

        You can pass inputs either as keyword arguments or as a
        PricingInputs dataclass. Returns the memo as a markdown string.
        """
        if inputs is None:
            inputs = PricingInputs(
                product=product,
                current_pricing=current_pricing,
                replaces=replaces,
                unit_cost_per_job=unit_cost_per_job,
                status_quo_cost=status_quo_cost,
                sales_motion=sales_motion,
                has_existing_customers=has_existing_customers,
                extra_context=extra_context,
            )
        message = self._client.messages.create(
            model=self.config.model,
            max_tokens=self.config.max_tokens,
            temperature=self.config.temperature,
            system=self._system_prompt,
            messages=[{"role": "user", "content": inputs.to_user_message()}],
        )
        return message.content[0].text

    def stream(
        self,
        inputs: PricingInputs,
    ) -> Iterator[str]:
        """Stream the memo token by token. Useful for CLI / live UIs."""
        with self._client.messages.stream(
            model=self.config.model,
            max_tokens=self.config.max_tokens,
            temperature=self.config.temperature,
            system=self._system_prompt,
            messages=[{"role": "user", "content": inputs.to_user_message()}],
        ) as stream:
            yield from stream.text_stream

    def chat(
        self,
        messages: list[dict],
    ) -> str:
        """Multi-turn chat. Useful when Lodestar asks clarifying questions.

        `messages` is a list of {"role": "user"|"assistant", "content": str}.
        """
        message = self._client.messages.create(
            model=self.config.model,
            max_tokens=self.config.max_tokens,
            temperature=self.config.temperature,
            system=self._system_prompt,
            messages=messages,
        )
        return message.content[0].text
