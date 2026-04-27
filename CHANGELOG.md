# Changelog

All notable changes to Lodestar are documented here. The format follows [Keep a Changelog](https://keepachangelog.com/en/1.1.0/), and the project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [Unreleased]

## [0.1.0] — 2026-04-27

Initial public release.

### Added
- Core `Lodestar` agent class with streaming, single-shot, and chat modes
- `PricingInputs` dataclass with field-level documentation
- `LodestarConfig` for model, temperature, and prompt overrides
- System prompt encoding the a16z thesis on AI-native pricing (`prompts/system.md`)
- CLI: `lodestar run`, `lodestar example`, `lodestar serve`
- Interactive mode with guided prompts
- YAML input mode for repeatable runs
- Adapters: generic (function + JSON schema), MCP server (stdio), HTTP server (REST)
- Built-in example teardowns: Cursor, Harvey, Decagon
- Rendered example memo for Cursor (`examples/teardowns/cursor.md`)
- Comparables dataset (`src/lodestar/data/comparables.yaml`)
- Full test suite (no live API calls required)
- GitHub Actions CI matrix across Python 3.10, 3.11, 3.12
- Issue templates (bug report, feature request) and PR template
- `CONTRIBUTING.md`, `CODE_OF_CONDUCT.md`, `SECURITY.md`
- Architecture and quickstart docs
