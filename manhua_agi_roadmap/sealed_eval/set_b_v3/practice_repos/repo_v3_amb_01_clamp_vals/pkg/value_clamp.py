"""Numeric series clamping helper."""
from __future__ import annotations

from typing import List


def clamp_series(values: List[float], lo: float, hi: float) -> List[float]:
    return [max(lo, min(hi, x)) for x in values]
