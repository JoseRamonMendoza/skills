import unittest
from report.export import export_rows


class ExportTests(unittest.TestCase):
    def test_small(self):
        rows = [("bob", "2026-01-02", 5), ("Ann", "2026-01-01", 7), ("bob", "2026-01-02", 5)]
        self.assertEqual(export_rows(rows), "customer,date,amount_cents\nAnn,2026-01-01,7\nbob,2026-01-02,5\n")
