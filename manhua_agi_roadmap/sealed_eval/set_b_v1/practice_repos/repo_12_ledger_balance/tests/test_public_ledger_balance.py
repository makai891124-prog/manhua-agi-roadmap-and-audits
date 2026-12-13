import unittest
from decimal import Decimal
from pkg.ledger_balance import reconcile_balances


class TestLedgerBalancePublic(unittest.TestCase):
    def test_exact_decimal_and_zero_balance_kept(self):
        txs = [
            {"account": "cash", "kind": "credit", "amount": "0.1"},
            {"account": "cash", "kind": "credit", "amount": "0.2"},
            {"account": "cash", "kind": "debit", "amount": "0.3"},
            {"account": "ops", "kind": "credit", "amount": "50.25"},
            {"account": "ops", "kind": "debit", "amount": "12.75"},
        ]
        res = reconcile_balances(txs)
        self.assertEqual(res["cash"], Decimal("0"))
        self.assertEqual(res["ops"], Decimal("37.50"))

    def test_invalid_kind_or_negative_amount(self):
        with self.assertRaises(ValueError):
            reconcile_balances([{"account": "cash", "kind": "transfer", "amount": "10"}])
        with self.assertRaises(ValueError):
            reconcile_balances([{"account": "cash", "kind": "credit", "amount": "-5"}])
