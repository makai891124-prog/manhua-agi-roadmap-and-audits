"""Simple ratio helper."""
from __future__ import annotations

from decimal import Decimal


def safe_ratio(num: Decimal, den: Decimal) -> Decimal:
    """Compute num / den for non-zero denominators."""
    return num / den
