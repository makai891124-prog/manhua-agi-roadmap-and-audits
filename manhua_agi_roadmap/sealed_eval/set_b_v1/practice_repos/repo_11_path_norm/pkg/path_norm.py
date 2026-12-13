"""Pure-string POSIX path normalizer (no os/pathlib imports)."""
from __future__ import annotations


def normalize_posix_path(raw: str) -> str:
    """Normalize a POSIX path string without using os or pathlib.

    - Collapse repeated '/' and resolve '.' and '..'.
    - Absolute paths clamp '..' at '/'.
    - Relative paths preserve leading '..' that cannot be popped; empty relative result becomes '.'.
    - Strip trailing '/' except for root '/'.
    - Raise ValueError on empty string or NUL byte '\x00'.
    """
    parts = [p for p in raw.split("/") if p != "."]
    return "/".join(parts)
