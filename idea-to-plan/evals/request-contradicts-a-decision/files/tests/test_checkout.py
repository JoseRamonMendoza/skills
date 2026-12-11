import unittest
from shop.checkout import pay, UnknownPaymentMethod


class CheckoutTests(unittest.TestCase):
    def test_card(self):
        o = pay({"total_cents": 500, "status": "open"}, "card")
        self.assertEqual(o["status"], "paid")

    def test_unknown(self):
        with self.assertRaises(UnknownPaymentMethod):
            pay({"total_cents": 500, "status": "open"}, "cash")
