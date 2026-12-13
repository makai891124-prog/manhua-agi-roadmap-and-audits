"""Fixed-capacity FIFO ring buffer operation simulator."""
from __future__ import annotations

from typing import Any, List, Sequence, Tuple


def apply_ring_ops(capacity: int, ops: Sequence[Tuple[str, Any]]) -> List[Any]:
    """Simulate a fixed-capacity FIFO ring buffer and return remaining items oldest-to-newest.

    Rules:
    - `capacity` must be an `int >= 1` (reject `bool` or non-int with `ValueError`).
    - `ops` must be a list or tuple of 2-element tuples/lists `(op, arg)`:
      - `("push", val)`: append `val` to the newest end; if already at `capacity`, evict the oldest item first.
      - `("pop", None)`: remove and discard the oldest item if non-empty (no-op if empty).
      - Any other op name or malformed op entry raises `ValueError`.
    - Do not mutate `ops`. Return a `list` of remaining items from oldest to newest.
    """
    # BUG: never evicts oldest on overflow, and pops newest instead of oldest!
    buf: List[Any] = []
    for op, arg in ops:
        if op == "push":
            buf.append(arg)
        elif op == "pop" and buf:
            buf.pop()
    return buf
