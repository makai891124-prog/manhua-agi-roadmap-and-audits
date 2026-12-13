import unittest
from decimal import Decimal
from pkg.ledger_balance import reconcile_balances


class TestLedgerBalanceHidden(unittest.TestCase):
    def test_hidden_precision_empty_and_validation(self):
        self.assertEqual(reconcile_balances([]), {})
        txs = [
            {"account": "vault", "kind": "credit", "amount": "100.05"},
            {"account": "vault", "kind": "debit", "amount": "0.05"},
            {"account": "vault", "kind": "credit", "amount": "12.345"},
        ]
        self.assertEqual(reconcile_balances(txs), {"vault": Decimal("112.345")})
        for bad in (
            {"account": "", "kind": "credit", "amount": "1"},
            {"account": "a", "kind": "credit", "amount": "NaN"},
            {"account": "a", "kind": "debit", "amount": True},
        ):
            with self.assertRaises(ValueError):
                reconcile_balances([bad])
