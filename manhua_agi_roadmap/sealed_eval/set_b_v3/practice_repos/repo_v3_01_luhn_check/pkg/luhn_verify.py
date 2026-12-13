"""Luhn checksum validation utility."""
from __future__ import annotations


def is_valid_luhn(raw: str) -> bool:
    """Validate a digit string with the Luhn algorithm.

    Rules:
    - `raw` must be a `str` containing only ASCII digits '0'-'9', spaces, or hyphens '-'.
    - Strip spaces and hyphens; the remaining string must contain at least 2 ASCII digits.
    - Raise `ValueError` for non-string input, disallowed characters, or fewer than 2 digits.
    - Starting from the rightmost digit (index 0 from right), double every second digit
      (indices 1, 3, 5, ... from right); if doubling yields > 9, subtract 9.
    - Return True iff the sum of all processed digits is divisible by 10.
    """
    # BUG: fails on spaces/hyphens, does not validate characters/length, and skips doubling!
    total = sum(int(ch) for ch in raw)
    return total % 10 == 0
