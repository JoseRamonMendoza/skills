import os
import unittest

NEEDS_DB = unittest.skipUnless(os.environ.get("INV_DATABASE_URL"), "needs INV_DATABASE_URL (staging Postgres)")


@NEEDS_DB
class PersistTests(unittest.TestCase):
    def setUp(self):
        from inv import db
        self.db = db
        self.conn = db.connect()

    def test_persist_last_units(self):
        left = self.db.reserve_and_persist(self.conn, {"a": 5}, "a", 5)
        self.assertEqual(left, 0)

    def test_persist_row_written(self):
        self.db.reserve_and_persist(self.conn, {"a": 5}, "a", 1)
        with self.conn.cursor() as cur:
            cur.execute("SELECT count(*) FROM reservations WHERE sku = 'a'")
            self.assertGreaterEqual(cur.fetchone()[0], 1)
