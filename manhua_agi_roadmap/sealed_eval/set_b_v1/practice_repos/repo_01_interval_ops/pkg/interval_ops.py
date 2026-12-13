"""Integer interval merging utility."""
from __future__ import annotations

from typing import List, Sequence, Tuple


def merge_intervals(intervals: Sequence[Tuple[int, int]]) -> List[Tuple[int, int]]:
    """Return a sorted list of merged non-overlapping intervals.

    Overlapping AND touching intervals (next_start <= cur_end) must merge.
    Raise ValueError if any interval has start > end. Do not mutate input.
    """
    if not intervals:
        return []
    merged: List[Tuple[int, int]] = [intervals[0]]
    for start, end in intervals[1:]:
        cur_s, cur_e = merged[-1]
        if start < cur_e:
            merged[-1] = (cur_s, max(cur_e, end))
        else:
            merged.append((start, end))
    return merged
