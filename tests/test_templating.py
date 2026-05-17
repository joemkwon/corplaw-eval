"""Offline unit tests for the variable templating system (no API keys needed)."""

from datetime import datetime

from src.templating import compute_date_offset, substitute_variables


BASE = datetime(2026, 1, 15)


def test_simple_substitution():
    out = substitute_variables("Hello {{NAME}}", {"{{NAME}}": "Alice"})
    assert out == "Hello Alice"


def test_unknown_placeholder_is_left_intact():
    # Unknown placeholders are intentionally passed through to aid debugging.
    out = substitute_variables("{{MISSING}}", {})
    assert out == "{{MISSING}}"


def test_nested_substitution_resolves():
    variables = {"{{A}}": "{{B}}", "{{B}}": "done"}
    assert substitute_variables("{{A}}", variables) == "done"


def test_date_offset_negative_and_positive():
    assert compute_date_offset("OFFSET-40", BASE) == "December 06, 2025"
    assert compute_date_offset("OFFSET+30", BASE) == "February 14, 2026"


def test_bare_offset_is_base_date():
    assert compute_date_offset("OFFSET", BASE) == "January 15, 2026"


def test_invalid_offset_returned_as_is():
    assert compute_date_offset("OFFSETXYZ", BASE) == "OFFSETXYZ"


def test_offset_substituted_inside_text():
    out = substitute_variables("Filed on {{OFFSET-10}}.", {}, base_date=BASE)
    assert out == "Filed on January 05, 2026."
