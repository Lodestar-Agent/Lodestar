"""Data files used by Lodestar (comparables, benchmarks, etc.)."""
from __future__ import annotations

from pathlib import Path

DATA_DIR = Path(__file__).parent
COMPARABLES_PATH = DATA_DIR / "comparables.yaml"


def load_comparables() -> dict:
    """Load the comparables dataset. Requires PyYAML."""
    try:
        import yaml
    except ImportError as e:
        raise ImportError(
            "Loading comparables requires PyYAML. Install with: "
            "pip install pyyaml"
        ) from e
    return yaml.safe_load(COMPARABLES_PATH.read_text())
