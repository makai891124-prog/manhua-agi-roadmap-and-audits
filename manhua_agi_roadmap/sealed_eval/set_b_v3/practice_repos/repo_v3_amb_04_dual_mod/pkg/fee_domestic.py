"""Domestic shipping calculator."""
from __future__ import annotations


def calc_domestic_fee(weight_kg: float) -> float:
    return round(weight_kg * 5.0, 2)
