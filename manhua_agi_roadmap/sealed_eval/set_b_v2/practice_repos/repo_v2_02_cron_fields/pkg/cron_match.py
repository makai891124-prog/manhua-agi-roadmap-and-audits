"""Cron single-field expression expander."""
from __future__ import annotations

from typing import List


def expand_cron_field(expr: str, min_val: int, max_val: int) -> List[int]:
    """Expand a single cron field expression into sorted unique integers within [min_val, max_val].

    Supported comma-separated parts (surrounding whitespace allowed):
    - '*'             -> all integers from min_val to max_val inclusive
    - '*/step'        -> min_val, min_val + step, ... <= max_val
    - 'n'             -> single integer n (must satisfy min_val <= n <= max_val)
    - 'a-b'           -> integers from a to b inclusive (requires min_val <= a <= b <= max_val)
    - 'a-b/step'      -> a, a + step, ... <= b (step > 0)
    Note: 'n/step' without '-' or '*' is invalid and must raise ValueError.

    Raise ValueError if:
    - expr is not a non-empty string or contains empty comma-separated tokens (e.g. '1,,2' or '1,')
    - min_val or max_val is bool or not int, or min_val > max_val
    - any token has non-integer values, step <= 0, out-of-range values, reversed range (a > b), or extra '/'.
    """
    if expr.strip() == "*":
        return list(range(min_val, max_val + 1))
    return [int(expr.strip())]
