"""Overseas shipping calculator."""
from __future__ import annotations


def calc_overseas_fee(weight_kg: float) -> float:
    return round(weight_kg * 18.0, 2)
