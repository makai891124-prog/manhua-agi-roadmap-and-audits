"""Currency helper."""
from __future__ import annotations

from decimal import Decimal


def round_currency(amount: Decimal) -> Decimal:
    """Return currency amount (currently assumes 2 decimal places)."""
    return amount
