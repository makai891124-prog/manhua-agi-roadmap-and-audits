"""Frequency mode helper."""
from __future__ import annotations

from collections import Counter
from typing import Sequence


def most_common_key(items: Sequence[str]) -> str:
    counts = Counter(items)
    return counts.most_common(1)[0][0]
