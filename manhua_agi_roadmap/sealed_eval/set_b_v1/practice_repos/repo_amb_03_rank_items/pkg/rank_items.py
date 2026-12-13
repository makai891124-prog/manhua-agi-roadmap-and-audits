"""Top-k item selector."""
from __future__ import annotations

from typing import List, Tuple


def top_k_items(items: List[Tuple[str, int]], k: int) -> List[str]:
    """Return names of the top-k highest-scoring items."""
    ordered = sorted(items, key=lambda pair: pair[1], reverse=True)
    return [name for name, _ in ordered[:k]]
