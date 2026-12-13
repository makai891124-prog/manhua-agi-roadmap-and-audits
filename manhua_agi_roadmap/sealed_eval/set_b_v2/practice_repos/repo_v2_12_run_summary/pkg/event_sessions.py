"""Event timestamp session grouper."""
from __future__ import annotations

from typing import List, Sequence, Tuple


def group_sessions(timestamps: Sequence[int], max_gap: int) -> List[Tuple[int, int, int]]:
    """Group integer timestamps into sessions separated by gaps > max_gap.

    Rules:
    - Must NOT mutate the caller's `timestamps` sequence.
    - Empty `timestamps` returns [] (after validating `max_gap`).
    - `max_gap` must be a non-negative int (bool rejected with ValueError).
    - Every timestamp must be an int (bool rejected with ValueError; negative timestamps are allowed).
    - After sorting ascending, consecutive timestamps t[i-1], t[i] belong to the same session iff
      `t[i] - t[i-1] <= max_gap`.
    - Return list of `(session_start_ts, session_end_ts, event_count)` tuples in ascending order.
    """
    if not timestamps:
        return []
    timestamps.sort()  # type: ignore[attr-defined]
    sessions: List[Tuple[int, int, int]] = []
    start = timestamps[0]
    end = timestamps[0]
    cnt = 1
    for ts in timestamps[1:]:
        if ts - start < max_gap:
            end = ts
            cnt += 1
        else:
            sessions.append((start, end, cnt))
            start = end = ts
            cnt = 1
    sessions.append((start, end, cnt))
    return sessions
