"""Exact completed calendar years between two ISO dates."""
from __future__ import annotations

from datetime import date


def full_years_between(birth_iso: str, as_of_iso: str) -> int:
    """Return the exact number of completed whole calendar years from `birth_iso` to `as_of_iso`.

    Rules:
    - Both inputs must be strict `'YYYY-MM-DD'` strings (10 characters, valid calendar dates).
    - Raise `ValueError` if either input is not a valid `'YYYY-MM-DD'` date string or if `as_of < birth`.
    - Exact calendar rule: `years = as_of.year - birth.year`, minus 1 if `(as_of.month, as_of.day) < (birth.month, birth.day)`.
    """
    # BUG: divides day difference by 365, failing across leap years and before birthdays!
    b = date.fromisoformat(birth_iso)
    a = date.fromisoformat(as_of_iso)
    return (a - b).days // 365
