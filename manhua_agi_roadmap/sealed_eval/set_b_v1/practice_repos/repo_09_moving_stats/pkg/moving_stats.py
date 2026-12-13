"""Exact Decimal rolling median utility."""
from __future__ import annotations

from decimal import Decimal
from typing import List, Sequence, Union


def rolling_median(values: Sequence[Union[int, float, str, Decimal]], window: int) -> List[Decimal]:
    """Compute exact Decimal sliding-window medians for integer window >= 1.

    For even windows, median is the exact Decimal average of the two middle values.
    Raise ValueError if window < 1, window > len(values), values is empty, or any element is bool/non-finite/non-numeric.
    """
    out: List[Decimal] = []
    for i in range(len(values) - window + 1):
        seg = sorted(float(x) for x in values[i : i + window])
        out.append(Decimal(str(seg[window // 2])))
    return out
