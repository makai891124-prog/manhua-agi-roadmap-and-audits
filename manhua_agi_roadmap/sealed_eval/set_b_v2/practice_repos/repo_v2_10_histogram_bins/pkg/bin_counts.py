"""Histogram bin counting utility."""
from __future__ import annotations

from typing import List, Sequence


def count_into_bins(values: Sequence[float], edges: Sequence[float]) -> List[int]:
    """Count how many numeric values fall into each bin defined by `edges`.

    Rules:
    - `edges` must have at least 2 finite real numbers (no bool, NaN, or +/-inf) in strictly increasing order.
    - Every element of `values` must be a finite real number (no bool, NaN, or +/-inf); otherwise raise ValueError.
    - Produces k = len(edges) - 1 counts:
      * For 0 <= i < k - 1: bin i is half-open [edges[i], edges[i+1]).
      * For i == k - 1 (last bin): bin is closed [edges[k-1], edges[k]].
    - Values strictly less than edges[0] or strictly greater than edges[-1] are ignored (not counted).
    """
    counts = [0] * (len(edges) - 1)
    for v in values:
        for i in range(len(edges) - 1):
            if edges[i] <= v < edges[i + 1]:
                counts[i] += 1
                break
        else:
            if v < edges[0]:
                counts[0] += 1
    return counts
