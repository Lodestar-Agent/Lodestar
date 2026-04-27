"""Command-line interface for Lodestar."""
from __future__ import annotations

import sys
from pathlib import Path

try:
    import click
except ImportError as e:
    raise ImportError(
        "Lodestar CLI requires `click`. Install with: pip install click"
    ) from e

try:
    import yaml
except ImportError:
    yaml = None  # YAML inputs are optional

from lodestar import Lodestar, LodestarConfig, PricingInputs
from lodestar.examples import load_example


@click.group()
@click.version_option()
def main() -> None:
    """Lodestar — pricing strategy agent for AI-native companies."""


@main.command()
@click.option(
    "--interactive", "-i", is_flag=True, help="Prompt for inputs one at a time."
)
@click.option(
    "--input",
    "-f",
    "input_file",
    type=click.Path(exists=True, path_type=Path),
    help="Path to a YAML file with pricing inputs.",
)
@click.option(
    "--output",
    "-o",
    type=click.Path(path_type=Path),
    help="Write the memo to this file instead of stdout.",
)
@click.option(
    "--model",
    default=None,
    help="Override the Claude model used.",
)
@click.option(
    "--no-stream",
    is_flag=True,
    help="Disable streaming output.",
)
def run(
    interactive: bool,
    input_file: Path | None,
    output: Path | None,
    model: str | None,
    no_stream: bool,
) -> None:
    """Run Lodestar to generate a pricing memo."""
    config = LodestarConfig()
    if model:
        config.model = model
    agent = Lodestar(config=config)

    if interactive:
        inputs = _prompt_interactive()
    elif input_file:
        inputs = _load_yaml_inputs(input_file)
    else:
        click.echo(
            "Please provide --interactive or --input. See `lodestar run --help`.",
            err=True,
        )
        sys.exit(1)

    if no_stream or output:
        memo = agent.generate(inputs=inputs)
        if output:
            output.write_text(memo)
            click.echo(f"Memo written to {output}", err=True)
        else:
            click.echo(memo)
    else:
        for chunk in agent.stream(inputs):
            click.echo(chunk, nl=False)
        click.echo()


@main.command()
@click.argument("name")
def example(name: str) -> None:
    """Run a built-in example teardown (e.g. `cursor`, `harvey`)."""
    try:
        inputs = load_example(name)
    except KeyError:
        click.echo(f"Unknown example: {name}", err=True)
        click.echo("Try: lodestar example cursor", err=True)
        sys.exit(1)
    agent = Lodestar()
    for chunk in agent.stream(inputs):
        click.echo(chunk, nl=False)
    click.echo()


@main.command()
@click.option("--mcp", is_flag=True, help="Start as an MCP server (stdio).")
@click.option("--http", is_flag=True, help="Start as an HTTP API server.")
@click.option("--port", default=8080, help="Port for the HTTP server.")
@click.option("--host", default="127.0.0.1", help="Host for the HTTP server.")
def serve(mcp: bool, http: bool, port: int, host: str) -> None:
    """Serve Lodestar as an MCP server or HTTP API."""
    if mcp and http:
        click.echo("Pick one of --mcp or --http, not both.", err=True)
        sys.exit(1)
    if mcp:
        from lodestar.adapters.mcp_server import run_mcp_server

        run_mcp_server()
    elif http:
        from lodestar.adapters.http_server import run_http_server

        run_http_server(host=host, port=port)
    else:
        click.echo("Pick a mode: --mcp or --http.", err=True)
        sys.exit(1)


def _prompt_interactive() -> PricingInputs:
    """Walk the user through the inputs one at a time."""
    click.echo("Lodestar — pricing strategy for AI-native companies\n")
    product = click.prompt("Product (one sentence)")
    current_pricing = click.prompt(
        "Current pricing (or 'none' if greenfield)", default="none"
    )
    replaces = click.prompt("What does the AI replace or augment?")
    unit_cost = click.prompt(
        "Unit cost per job in USD (rough)", type=float, default=0.0
    )
    status_quo = click.prompt("Customer's status quo cost (e.g. '$120K/yr per FTE')")
    sales_motion = click.prompt(
        "Sales motion",
        type=click.Choice(["plg", "mid-market", "enterprise"]),
        default="enterprise",
    )
    existing = click.confirm(
        "Do you have existing seat-based customers to migrate?", default=False
    )
    extra = click.prompt(
        "Anything else? (regulatory, prior experiments, etc.) — leave blank to skip",
        default="",
    )
    return PricingInputs(
        product=product,
        current_pricing=current_pricing if current_pricing != "none" else None,
        replaces=replaces,
        unit_cost_per_job=unit_cost if unit_cost > 0 else None,
        status_quo_cost=status_quo,
        sales_motion=sales_motion,
        has_existing_customers=existing,
        extra_context=extra or None,
    )


def _load_yaml_inputs(path: Path) -> PricingInputs:
    if yaml is None:
        raise click.ClickException(
            "PyYAML is required for --input. Install with: pip install pyyaml"
        )
    data = yaml.safe_load(path.read_text())
    return PricingInputs(**data)


if __name__ == "__main__":
    main()
