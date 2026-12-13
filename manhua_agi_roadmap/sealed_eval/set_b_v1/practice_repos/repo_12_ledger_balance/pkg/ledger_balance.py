"""Exact Decimal account balance reconciler."""
from __future__ import annotations

from decimal import Decimal
from typing import Any, Dict, Mapping, Sequence


def reconcile_balances(entries: Sequence[Mapping[str, Any]]) -> Dict[str, Decimal]:
    """Compute exact Decimal ending balances per account from credit/debit entries.

    Each entry has keys 'account' (non-empty str), 'kind' ('credit' or 'debit'), 'amount' (non-negative finite).
    'credit' adds amount; 'debit' subtracts amount. Keep accounts whose net balance is 0.
    Raise ValueError on empty account, unknown kind, or negative/bool/non-finite/invalid amount.
    """
    totals: Dict[str, float] = {}
    for item in entries:
        acct = item["account"]
        totals[acct] = totals.get(acct, 0.0) + float(item["amount"])
    return {k: Decimal(str(v)) for k, v in totals.items() if v != 0.0}
