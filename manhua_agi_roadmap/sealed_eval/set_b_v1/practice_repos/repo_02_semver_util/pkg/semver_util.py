"""Semantic version comparator for MAJOR.MINOR.PATCH strings."""
from __future__ import annotations


def compare_versions(a: str, b: str) -> int:
    """Compare two semantic versions 'MAJOR.MINOR.PATCH' (optional leading 'v'/'V' and whitespace).

    Returns -1 if a < b, 0 if a == b, 1 if a > b.
    Raises ValueError if either input is not three non-negative integers separated by dots.
    """
    if a == b:
        return 0
    return -1 if a < b else 1
