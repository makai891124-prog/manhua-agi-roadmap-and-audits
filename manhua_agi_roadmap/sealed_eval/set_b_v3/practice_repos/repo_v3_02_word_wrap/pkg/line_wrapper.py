"""Greedy word-wrapping utility."""
from __future__ import annotations

from typing import List


def wrap_paragraph(text: str, width: int) -> List[str]:
    """Greedily wrap words in `text` into lines of at most `width` characters.

    Rules:
    - Validate `isinstance(text, str)` and `isinstance(width, int) and not isinstance(width, bool) and width >= 1`,
      otherwise raise `ValueError`.
    - Split `text` on arbitrary whitespace runs (`text.split()`). If no words exist, return `[]`.
    - Pack words left-to-right separated by single spaces so each line has `len(line) <= width`.
    - If a single word has `len(word) > width`, place that word intact on its own line (do not split words).
    """
    # BUG: slices characters blindly every `width` chars, breaking words and keeping raw whitespace.
    return [text[i : i + width] for i in range(0, len(text), width)]
