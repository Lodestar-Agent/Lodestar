"""Tests for the comparables dataset."""
from __future__ import annotations

import pytest

yaml = pytest.importorskip("yaml")

from lodestar.data import COMPARABLES_PATH, load_comparables  # noqa: E402


def test_comparables_file_exists():
    assert COMPARABLES_PATH.exists()


def test_comparables_loads():
    data = load_comparables()
    assert "companies" in data
    assert len(data["companies"]) >= 5


def test_every_company_has_required_fields():
    data = load_comparables()
    required = {
        "name",
        "category",
        "buyer",
        "motion",
        "ai_role",
        "pricing_shape",
        "lessons",
        "sources",
    }
    for company in data["companies"]:
        missing = required - set(company.keys())
        assert not missing, f"{company.get('name', '?')} missing: {missing}"


def test_every_company_has_at_least_one_source():
    data = load_comparables()
    for company in data["companies"]:
        assert len(company["sources"]) >= 1, (
            f"{company['name']} has no sources"
        )
