"""Exact Decimal linear-interpolation percentile calculator."""
from __future__ import annotations

from decimal import Decimal
from typing import Any, Sequence


def linear_percentile(values: Sequence[Any], pct: Any) -> Decimal:
    """Compute the exact `pct`-th percentile (0 <= pct <= 100) using Decimal linear interpolation.

    Rules:
    - `values` must be a non-empty list or tuple of finite numbers (`int`, `float`, `Decimal`, or numeric `str`;
      reject `bool`, `None`, `NaN`, `Inf`, or non-numeric entries with `ValueError`).
    - `pct` must be a finite number (`int`, `float`, or `Decimal`; reject `bool` or non-finite) in `[0, 100]`,
      otherwise raise `ValueError`.
    - Do NOT mutate the caller's `values` sequence.
    - Sort ascending into `s[0..n-1]`, let `pos = (Decimal(str(pct)) / Decimal(100)) * Decimal(n - 1)`,
      `lo = int(pos)`, `hi = min(lo + 1, n - 1)`, `frac = pos - Decimal(lo)`,
      and return `s[lo] + (s[hi] - s[lo]) * frac` as a `Decimal`.
    """
    # BUG: mutates input, ignores interpolation, and returns wrong index!
    return Decimal(str(values[0]))
