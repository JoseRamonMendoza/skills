import unittest
from inv.stock import reserve, InsufficientStock


class StockTests(unittest.TestCase):
    def test_reserve_some(self):
        self.assertEqual(reserve({"a": 5}, "a", 2), 3)

    def test_too_many(self):
        with self.assertRaises(InsufficientStock):
            reserve({"a": 5}, "a", 9)
