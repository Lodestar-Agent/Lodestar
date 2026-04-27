"""Built-in example teardowns for Lodestar.

These are illustrative examples designed to show how Lodestar reasons
about real, well-known AI-native companies. They use only publicly
available information and should not be treated as inside knowledge.
"""
from __future__ import annotations

from lodestar.agent import PricingInputs

EXAMPLES: dict[str, PricingInputs] = {
    "cursor": PricingInputs(
        product=(
            "AI-native code editor that completes, refactors, and writes code "
            "alongside developers"
        ),
        current_pricing="$20/user/month for Pro, $40/user/month for Business",
        replaces=(
            "Augments developers — reduces time-to-completion on most coding "
            "tasks; in some cases generates code that would otherwise require "
            "additional engineering hours"
        ),
        unit_cost_per_job=0.15,
        status_quo_cost=(
            "Developer fully-loaded cost ~$200K/yr; competitors like GitHub "
            "Copilot at $19/user/month"
        ),
        sales_motion="plg",
        has_existing_customers=True,
        extra_context=(
            "Heavy power-user usage creates wildly variable inference costs "
            "per seat. Some users generate 100x more inference load than median."
        ),
    ),
    "harvey": PricingInputs(
        product=(
            "AI legal workflow platform for elite law firms — drafting, "
            "research, due diligence, contract review"
        ),
        current_pricing=(
            "Enterprise contracts, reportedly six-to-seven-figure ACVs per firm"
        ),
        replaces=(
            "Augments associate work — drafting, research, document review "
            "tasks that previously required 1-3 associate hours"
        ),
        unit_cost_per_job=2.50,
        status_quo_cost=(
            "Associate billable rate $400-800/hr; firms bill clients $1M+ per "
            "matter on large deals"
        ),
        sales_motion="enterprise",
        has_existing_customers=True,
        extra_context=(
            "Buyer is firm management; users are partners and associates. "
            "Firms are highly resistant to per-action pricing because it "
            "complicates their own billing to clients."
        ),
    ),
    "decagon": PricingInputs(
        product=(
            "AI customer support agent that resolves tickets end-to-end via "
            "chat, email, and voice"
        ),
        current_pricing="Enterprise contracts; outcome-oriented",
        replaces=(
            "Replaces tier-1 customer support agents — handles 50-70% of "
            "tickets without human escalation"
        ),
        unit_cost_per_job=0.30,
        status_quo_cost=(
            "Support agent fully-loaded cost $40-60K/yr in US, $15-25K/yr "
            "for offshore BPO; per-ticket cost typically $5-15"
        ),
        sales_motion="enterprise",
        has_existing_customers=False,
    ),
}


def load_example(name: str) -> PricingInputs:
    """Load a built-in example by name."""
    name_lower = name.lower()
    if name_lower not in EXAMPLES:
        raise KeyError(name)
    return EXAMPLES[name_lower]


def list_examples() -> list[str]:
    return sorted(EXAMPLES.keys())
