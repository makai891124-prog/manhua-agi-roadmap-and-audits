"""Contiguous full-length sliding window generator."""
from __future__ import annotations

from typing import Any, List, Sequence


def sliding_chunks(items: Sequence[Any], size: int, step: int = 1) -> List[List[Any]]:
    """Return all full-length contiguous windows of length `size` stepping by `step`.

    Rules:
    - Validate `items` is a `list` or `tuple`, and `size` and `step` are positive integers
      (`>= 1`, rejecting `bool`), otherwise raise `ValueError`.
    - Only emit windows of exact length `size` (discard incomplete trailing slices).
    - If `len(items) < size`, return `[]`.
    - Return a new list of new lists without mutating `items`.
    """
    # BUG: ignores `step` and emits partial trailing chunk!
    return [list(items[i : i + size]) for i in range(0, len(items), size)]
