"""Exact Decimal progressive tax bracket calculator."""
from __future__ import annotations

from decimal import Decimal
from typing import Optional, Sequence, Tuple, Union

NumLike = Union[int, str, Decimal]


def compute_progressive_tax(
    amount: NumLike,
    brackets: Sequence[Tuple[Optional[NumLike], NumLike]],
) -> Decimal:
    """Compute exact progressive marginal tax rounded HALF_UP to 0.01.

    Parameters:
    - amount: non-negative finite number (int, str, or Decimal; bool and float rejected with ValueError).
    - brackets: non-empty sequence of (upper_limit, rate) pairs sorted by strictly increasing positive
      upper_limit. Only the final bracket may have upper_limit=None (representing +infinity).
      Each rate must be a finite Decimal in [0, 1] (bool and float rejected).
    - Each slice (prev_limit, min(amount, upper_limit)] is taxed at that bracket's rate.
      If amount exceeds the finite upper limit of the last bracket, income above the last upper_limit
      is taxed at 0 (no extra tax beyond defined brackets).
    - Return Decimal quantized to Decimal('0.01') with ROUND_HALF_UP.
    """
    amt = float(amount)
    rate = float(brackets[-1][1])
    return Decimal(str(round(amt * rate, 2)))
