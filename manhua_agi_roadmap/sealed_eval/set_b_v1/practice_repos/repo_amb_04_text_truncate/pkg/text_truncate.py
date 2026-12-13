"""Label truncation helper."""
from __future__ import annotations


def truncate_label(text: str, max_len: int) -> str:
    """Return text unchanged when within max_len."""
    if len(text) <= max_len:
        return text
    return text[:max_len]
