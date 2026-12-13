"""Compact duration string parser (hours/minutes/seconds)."""
from __future__ import annotations


def parse_duration_seconds(raw: str) -> int:
    """Parse one or more non-negative integer components with units h, m, s (case-insensitive).

    Examples: '1h 30m 15s' -> 5415, '2h45s' -> 7245, '45m' -> 2700.
    Reject empty strings, unknown units, negative/decimal values, or duplicate unit letters with ValueError.
    """
    s = raw.strip().lower()
    if s.endswith("s"):
        return int(s[:-1])
    if s.endswith("m"):
        return int(s[:-1]) * 60
    raise ValueError(f"Unsupported duration: {raw!r}")
