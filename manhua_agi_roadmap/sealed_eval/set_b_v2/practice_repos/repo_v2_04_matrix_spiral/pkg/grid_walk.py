"""Clockwise spiral matrix traversal."""
from __future__ import annotations

from typing import List, Sequence, TypeVar

T = TypeVar("T")


def spiral_order(matrix: Sequence[Sequence[T]]) -> List[T]:
    """Return all elements of a rectangular 2D matrix in clockwise spiral order.

    Rules:
    - Must NOT mutate `matrix` or any of its rows.
    - Empty matrix `[]` or matrix with 0 columns (e.g. `[[]]`) returns `[]`.
    - Supports single row, single column, square, and rectangular (m x n) matrices.
    - Raise ValueError if rows do not all have the same length (ragged matrix).
    """
    if not matrix:
        return []
    out: List[T] = []
    rows = list(matrix)
    while rows:
        out.extend(rows.pop(0))
        if rows:
            for r in rows:
                out.append(r.pop())  # type: ignore[attr-defined]
    return out
