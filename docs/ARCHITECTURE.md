# Lodestar Architecture

A short tour of how the project is organized and why.

## Design principles

**The system prompt is the product.** Most of the value lives in `src/lodestar/prompts/system.md`. The Python code around it is a thin, well-tested wrapper. If you want to fork Lodestar for a different vertical (recruiting agents, sales agents, customer success agents), the prompt is what you change.

**Adapters, not abstractions.** Lodestar exposes itself in three flavors — Python library, CLI, MCP server, HTTP API — but the core agent is one class. We don't build a heavy abstraction layer; we build small adapters that all delegate to the same `Lodestar` class.

**Opinionated, not configurable.** The agent has a strong worldview about pricing. We don't expose every prompt parameter as a flag, because that would dilute the thesis. If you disagree with the worldview, fork the prompt.

## Layout

```
lodestar/
├── src/lodestar/
│   ├── __init__.py          # Public API
│   ├── agent.py             # Lodestar class, PricingInputs, LodestarConfig
│   ├── cli.py               # `lodestar` command
│   ├── examples.py          # Built-in teardowns (cursor, harvey, decagon)
│   ├── prompts/
│   │   └── system.md        # The system prompt — the heart of the project
│   └── adapters/
│       ├── generic.py       # Plain function + JSON schema
│       ├── mcp_server.py    # MCP over stdio
│       └── http_server.py   # REST API
├── examples/                # Runnable scripts demonstrating each adapter
├── tests/                   # Pytest suite (no live API calls)
└── docs/                    # This file and others
```

## Data flow

```
User inputs ──► PricingInputs ──► to_user_message() ──► Anthropic API
                                                              │
                                                              ▼
                                                        System prompt
                                                              │
                                                              ▼
                                                        Memo (markdown)
```

For the MCP adapter, the user inputs arrive over JSON-RPC instead of as keyword arguments. For the HTTP adapter, they arrive as a JSON body. In every case, the inputs are funneled into the same `PricingInputs` dataclass and the same `Lodestar.generate()` call.

## Why this structure

The thesis behind Lodestar is that the value of a vertical agent is mostly in (a) the prompt and (b) the canonical schema for inputs/outputs. Once you have those, exposing the agent in 5 different framework styles is mechanical — and you don't want to maintain 5 divergent implementations.

So: one `Lodestar` class, one schema, many adapters.

## Adding a new adapter

1. Create a new file in `src/lodestar/adapters/`.
2. Import `lodestar_tool` and `TOOL_SCHEMA` from `adapters/generic.py`.
3. Translate `TOOL_SCHEMA` into your framework's tool format (most frameworks accept JSON Schema directly or with a small mapping).
4. Add a runnable example in `examples/`.
5. Add a line to the README's "Agent framework compatibility" section.

The bar for merging an adapter is: it works, it has an example, and it adds <100 lines to the codebase.
