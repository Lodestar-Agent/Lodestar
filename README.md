# Lodestar

> Find the metric your pricing should follow.

[![CI](https://github.com/jamdac/lodestar/actions/workflows/ci.yml/badge.svg)](https://github.com/jamdac/lodestar/actions/workflows/ci.yml)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)
[![Python](https://img.shields.io/badge/python-3.10%20%7C%203.11%20%7C%203.12-blue.svg)](https://www.python.org/downloads/)
[![Code style: ruff](https://img.shields.io/badge/code%20style-ruff-000000.svg)](https://github.com/astral-sh/ruff)
[![PRs Welcome](https://img.shields.io/badge/PRs-welcome-brightgreen.svg)](CONTRIBUTING.md)

**Lodestar** is an open-source pricing strategy agent for AI-native companies. Give it your product, your costs, and your customer's status quo — get back a structured pricing memo grounded in how AI-native companies actually monetize.

Built by [James da Costa](https://x.com/jamdac), Partner at a16z, based on the firm's published thesis on outcome-based pricing and AI-native Vertical SaaS.

📖 **See an example output: [Lodestar's Cursor teardown](examples/teardowns/cursor.md)**

---

## Why Lodestar

Seat-based pricing is dying for AI-native products. When software replaces work instead of enabling it, per-seat pricing caps your ACV at a fraction of the value you create. But most founders don't know how to escape it — usage-based feels arbitrary, outcome-based sounds great but contracting is a minefield.

Lodestar is the pricing memo every founder wishes they could get from a senior partner, on demand.

## What you get

A structured 800–1,200 word memo with:

1. **Pricing diagnosis** — what's wrong with the current model, with the value gap quantified
2. **Three model options** — usage, hybrid, and outcome variants with full ACV math
3. **A recommended path** — opinionated take on which to run, and when to evolve
4. **Comparable companies** — 3–5 AI-native analogs and what's instructive about how they price
5. **Contract structure** — minimums, true-ups, the "what counts" definition, disputes, term
6. **Sales objection playbook** — the 5 objections you'll hear, with responses
7. **Migration path** (if you have existing seat-based customers)

[See a full rendered example →](examples/teardowns/cursor.md)

## Quickstart

```bash
git clone https://github.com/jamdac/lodestar.git
cd lodestar
pip install -e .
export ANTHROPIC_API_KEY=sk-ant-...
lodestar run --interactive
```

Or use it as a library:

```python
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
```

## What it costs to run

Lodestar makes one Claude API call per memo. At current Claude Opus pricing, a typical 800–1,200 word memo costs roughly **$0.10–$0.30** in API spend. Streaming and non-streaming cost the same. Check current Anthropic pricing at [anthropic.com/pricing](https://www.anthropic.com/pricing).

## Agent framework compatibility

Lodestar ships with adapters for major agent frameworks:

- **Claude Agent SDK / Anthropic API tool use** — see `examples/claude_agent_sdk.py`
- **MCP (Model Context Protocol)** — Lodestar exposes itself as an MCP server, see `examples/mcp_server.py`
- **OpenAI-compatible APIs** — works with any OpenAI-compatible client, see `examples/openai_compatible.py`
- **Generic adapter** — for any framework that can call a Python function or HTTP endpoint, see `src/lodestar/adapters/generic.py`

If you're using a framework not listed here, the generic adapter will almost certainly work. PRs adding first-class adapters for other frameworks are very welcome — see [CONTRIBUTING.md](CONTRIBUTING.md).

## CLI

```bash
# Interactive mode — Lodestar asks for inputs one at a time
lodestar run --interactive

# Single-shot from a YAML file
lodestar run --input my_product.yaml --output memo.md

# Run the example teardown (Cursor)
lodestar example cursor

# Start the MCP server
lodestar serve --mcp

# Start the HTTP API
lodestar serve --http --port 8080
```

## How it works

Lodestar is a thin, opinionated agent built on top of Anthropic's Claude API. The agent's "worldview" — the six principles that govern how it thinks about pricing — is encoded in the system prompt. The agent validates inputs, asks clarifying questions if they're sparse, and produces a structured memo with verifiable math.

The full system prompt lives in [`src/lodestar/prompts/system.md`](src/lodestar/prompts/system.md) and is the heart of the project. If you want to fork this for a different vertical or thesis, that's the file to edit.

For deeper architectural detail, see [`docs/ARCHITECTURE.md`](docs/ARCHITECTURE.md).

## Contributing

Contributions are very welcome. Particularly valuable:

- **New comparable companies** in [`src/lodestar/data/comparables.yaml`](src/lodestar/data/comparables.yaml) (with public sources)
- **New framework adapters** in `src/lodestar/adapters/`
- **Better example teardowns** in `examples/teardowns/`
- **Bug reports** with the inputs that caused weird outputs

See [CONTRIBUTING.md](CONTRIBUTING.md) for the full guide.

## Documentation

- [Quickstart](docs/QUICKSTART.md) — install and run in 5 minutes
- [Architecture](docs/ARCHITECTURE.md) — how the project is organized and why
- [Contributing](CONTRIBUTING.md) — how to add adapters, examples, and prompt improvements
- [Code of Conduct](CODE_OF_CONDUCT.md)
- [Security Policy](SECURITY.md)
- [Changelog](CHANGELOG.md)

## License

MIT. Use it however you want — fork it, sell it, embed it, white-label it. Attribution appreciated but not required.

## Disclaimer

Lodestar produces pricing strategy suggestions based on an opinionated thesis. It is not financial, legal, or accounting advice. Pressure-test every recommendation against your specific contracting, regulatory, and unit-economics constraints before shipping pricing changes.

The example teardowns in this repository are illustrative analyses generated using only publicly available information. They are not affiliated with, endorsed by, or based on inside knowledge of the companies discussed.

---

Built with care. If Lodestar helps you ship better pricing, [let me know on X](https://x.com/jamdac).
