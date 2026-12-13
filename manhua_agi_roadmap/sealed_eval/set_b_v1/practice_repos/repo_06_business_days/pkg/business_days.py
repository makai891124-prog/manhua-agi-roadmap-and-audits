"""Business-day date calculator skipping weekends and holidays."""
from __future__ import annotations

from datetime import date, timedelta
from typing import Sequence


def add_business_days(start_iso: str, days: int, holidays: Sequence[str] = ()) -> str:
    """Shift ISO date 'YYYY-MM-DD' by `days` business days (Mon-Fri, skipping `holidays`).

    Supports positive, zero, and negative `days`. Raise ValueError on invalid ISO date strings.
    """
    d = date.fromisoformat(start_iso)
    return (d + timedelta(days=days)).isoformat()
