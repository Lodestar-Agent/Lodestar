# Quickstart

## Install

```bash
pip install lodestar          # from PyPI (once published)
# or
git clone https://github.com/jamdac/lodestar.git
cd lodestar && pip install -e .
```

## Set your API key

```bash
export ANTHROPIC_API_KEY=sk-ant-...
```

## Run interactively

```bash
lodestar run --interactive
```

Lodestar will walk you through inputs one at a time and stream the memo as it generates.

## Run from a YAML file

Create `my_product.yaml`:

```yaml
product: "AI agent that drafts and files small-claims insurance filings"
current_pricing: "$300/seat/month, ~$15K ACV"
replaces: "1 FTE per 500 claims/month"
unit_cost_per_job: 0.40
status_quo_cost: "$80K/yr per FTE in-house, $30K/yr offshore"
sales_motion: "mid-market"
has_existing_customers: true
```

Then:

```bash
lodestar run --input my_product.yaml --output memo.md
```

## Run a built-in example

```bash
lodestar example cursor
lodestar example harvey
lodestar example decagon
```

## Use as a Python library

```python
from lodestar import Lodestar, PricingInputs

agent = Lodestar()

inputs = PricingInputs(
    product="AI legal research copilot for boutique firms",
    replaces="Augments associates — saves ~3 hours per matter",
    unit_cost_per_job=1.20,
    status_quo_cost="Associate billable rate $250-400/hr",
    sales_motion="mid-market",
)

memo = agent.generate(inputs=inputs)
print(memo)
```

## Stream the response

```python
for chunk in agent.stream(inputs):
    print(chunk, end="", flush=True)
```

## Run as an MCP server (Claude Desktop, Claude Agent SDK, etc.)

```bash
lodestar serve --mcp
```

Then add to your Claude Desktop MCP config:

```json
{
  "mcpServers": {
    "lodestar": {
      "command": "lodestar",
      "args": ["serve", "--mcp"]
    }
  }
}
```

## Run as an HTTP API

```bash
lodestar serve --http --port 8080
```

```bash
curl -X POST http://localhost:8080/v1/memo \
  -H "Content-Type: application/json" \
  -d '{
    "product": "AI claims agent",
    "replaces": "1 FTE per 500 claims",
    "unit_cost_per_job": 0.4,
    "status_quo_cost": "$120K/yr per FTE",
    "sales_motion": "enterprise"
  }'
```
