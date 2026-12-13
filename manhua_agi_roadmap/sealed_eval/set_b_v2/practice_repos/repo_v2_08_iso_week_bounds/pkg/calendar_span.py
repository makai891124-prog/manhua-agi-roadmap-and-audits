"""ISO-8601 week Monday-to-Sunday date range calculator."""
from __future__ import annotations

from datetime import date, timedelta
from typing import Tuple


def iso_week_date_range(year: int, week: int) -> Tuple[str, str]:
    """Return (monday_iso, sunday_iso) as 'YYYY-MM-DD' strings for ISO (year, week).

    Rules:
    - `year` and `week` must be ints (bool rejected with ValueError).
    - `year` must be in 1..9999 and `week` must be a valid ISO week for that year (1..52 or 1..53).
    - Must handle ISO weeks spanning calendar year boundaries accurately (e.g. 2020-W53 -> 2020-12-28..2021-01-03).
    - Raise ValueError on invalid `year` or `week`.
    """
    start = date(year, 1, 1) + timedelta(weeks=week - 1)
    end = start + timedelta(days=6)
    return start.isoformat(), end.isoformat()
