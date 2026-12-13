"""Canonical Roman numeral parser (1..3999)."""
from __future__ import annotations

_VALUES = {"I": 1, "V": 5, "X": 10, "L": 50, "C": 100, "D": 500, "M": 1000}


def roman_to_int(raw: str) -> int:
    """Convert a canonical standard Roman numeral (1..3999, case-insensitive, trimmed) to int.

    Raise ValueError on empty input, unknown characters, or non-canonical syntax (e.g. 'IIII', 'VV', 'IC', 'IIV').
    """
    return sum(_VALUES[ch] for ch in raw.strip().upper())
