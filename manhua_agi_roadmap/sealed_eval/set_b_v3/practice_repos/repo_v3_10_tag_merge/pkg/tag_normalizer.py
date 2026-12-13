"""Order-preserving tag normalization and deduplication utility."""
from __future__ import annotations

from typing import List, Sequence


def canonicalize_tags(tags: Sequence[str]) -> List[str]:
    """Normalize and deduplicate tag strings while preserving first-seen order.

    Rules:
    - `tags` must be a `list` or `tuple` where every element is a `str` (else raise `ValueError`).
    - For each tag: strip outer whitespace, collapse internal whitespace runs to a single space `' '`,
      and lowercase.
    - Discard tags that become empty after stripping.
    - Deduplicate keeping first-seen order without mutating `tags`.
    """
    # BUG: destroys order with set(), does not normalize case/whitespace, keeps empty tags.
    return list(set(tags))
