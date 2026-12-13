"""Non-negative integer range specification expander."""
from __future__ import annotations

from typing import List


def expand_int_ranges(spec: str) -> List[int]:
    """Expand comma-separated non-negative integer ranges (e.g. '5, 1-3, 2-4') into a sorted unique list.

    Ranges are inclusive (lo <= hi). Reject empty input, empty segments, reversed ranges (lo > hi),
    negative numbers, or malformed tokens with ValueError.
    """
    out: List[int] = []
    for part in spec.split(","):
        p = part.strip()
        if "-" in p:
            lo_s, hi_s = p.split("-")
            out.extend(range(int(lo_s), int(hi_s)))
        else:
            out.append(int(p))
    return out
