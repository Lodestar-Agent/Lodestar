# Contributing to Lodestar

Lodestar is open source under MIT. Contributions are welcome — and the project is intentionally small enough that meaningful PRs are landable in an evening.

## Where contributions help most

**1. New comparable companies** (`src/lodestar/data/` — coming) and richer example teardowns in `examples/teardowns/`. The more publicly-grounded comparables Lodestar has access to, the better its memos get. Always cite a public source.

**2. New framework adapters** in `src/lodestar/adapters/`. We ship Claude Agent SDK, OpenAI-compatible, MCP, and a generic adapter. PRs adding adapters for LangChain, LlamaIndex, AutoGen, CrewAI, Vercel AI SDK, etc. are very welcome. Use `generic.py` as the pattern.

**3. Better prompts.** The system prompt in `src/lodestar/prompts/system.md` is the heart of the project. If you have a strong opinion grounded in real founder experience, open a PR with the diff and a one-paragraph rationale. We'll be opinionated about merging — Lodestar's voice is intentional — but well-argued changes win.

**4. Bug reports** with the exact inputs that produced weird outputs. Open an issue with the YAML and the memo. This is the highest-leverage feedback we can get.

## Development setup

```bash
git clone https://github.com/jamdac/lodestar.git
cd lodestar
python -m venv .venv && source .venv/bin/activate
pip install -e ".[dev]"
pytest
```

## Style

- Python 3.10+
- Run `ruff check src tests` before pushing.
- Run `pytest` and make sure tests pass.
- New public functions get a docstring with at least one example.
- New adapters should follow the pattern in `adapters/generic.py`: a clean function plus the canonical schema.

## Pull request process

1. Fork and branch from `main`.
2. Make your change. Add or update tests.
3. Update the README if you've added a user-visible feature.
4. Open a PR with a clear description of what changed and why. Link any related issue.

## Code of conduct

Be kind, be specific, assume good faith. We'll merge on technical merit and clarity of argument.
