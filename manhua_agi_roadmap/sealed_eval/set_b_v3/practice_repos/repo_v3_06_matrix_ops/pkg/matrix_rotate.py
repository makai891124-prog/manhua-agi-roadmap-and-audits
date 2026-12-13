"""2D rectangular matrix 90-degree clockwise rotation."""
from __future__ import annotations

from typing import Any, List, Sequence


def rotate_matrix_cw(grid: Sequence[Sequence[Any]]) -> List[List[Any]]:
    """Rotate a non-empty rectangular 2D matrix 90 degrees clockwise.

    Rules:
    - `grid` must be a non-empty list/tuple of non-empty lists/tuples with uniform row length (rectangular).
    - Raise `ValueError` on empty grid, empty rows, non-sequence rows, or ragged row lengths.
    - Works for both square and non-square (`R x C` -> `C x R`) matrices.
    - Return a brand-new `list[list[Any]]` without mutating `grid`.
    """
    # BUG: transposes without reversing row order and does not validate rectangular shape!
    return [list(col) for col in zip(*grid)]
