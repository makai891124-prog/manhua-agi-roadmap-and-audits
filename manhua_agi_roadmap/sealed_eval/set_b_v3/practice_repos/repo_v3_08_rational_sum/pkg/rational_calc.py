"""Exact reduced rational sum over fraction/integer strings."""
from __future__ import annotations

from typing import Sequence


def sum_fraction_strings(tokens: Sequence[str]) -> str:
    """Sum a non-empty sequence of exact rational strings and return reduced `'p/q'` or `'p'`.

    Rules:
    - `tokens` must be a non-empty list or tuple of strings.
    - Each token (after `.strip()`) must be either an integer `'a'` or a fraction `'a/b'` where
      `a` and `b` are base-10 integers (optional leading `+`/`-`) and `b != 0`.
    - Reject non-list/tuple `tokens`, empty `tokens`, non-str items, decimals (like `'0.5'`),
      zero denominator, extra slashes, or non-integer text with `ValueError`.
    - Return exact reduced `'p/q'` (with `q > 1`) or `'p'` if the reduced denominator is `1`.
    """
    # BUG: uses float division and fails on integers, negatives, and exact reduction.
    total = 0.0
    for tok in tokens:
        a, b = tok.split("/")
        total += float(a) / float(b)
    return str(total)
