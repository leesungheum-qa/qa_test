import os
import sys
import tempfile
import unittest

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import ledger


class LedgerTest(unittest.TestCase):
    def setUp(self):
        fd, self.path = tempfile.mkstemp(suffix=".csv")
        os.close(fd)
        os.remove(self.path)

    def tearDown(self):
        if os.path.exists(self.path):
            os.remove(self.path)

    def test_add_and_load(self):
        ledger.add(self.path, "2026-12-01", "지출", "식비", "8000", "점심")
        rows = ledger.load(self.path)
        self.assertEqual(len(rows), 1)
        self.assertEqual(rows[0]["amount"], 8000)

    def test_summary(self):
        ledger.add(self.path, "2026-12-01", "수입", "월급", "100000")
        ledger.add(self.path, "2026-12-02", "지출", "식비", "30000")
        s = ledger.summary(ledger.load(self.path))
        self.assertEqual(s, {"income": 100000, "expense": 30000, "balance": 70000})

    def test_invalid_amount(self):
        with self.assertRaises(ValueError):
            ledger.add(self.path, "2026-12-01", "지출", "식비", "-5")

    def test_invalid_date(self):
        with self.assertRaises(ValueError):
            ledger.add(self.path, "2026/12/01", "지출", "식비", "1000")

    def test_delete(self):
        ledger.add(self.path, "2026-12-01", "지출", "식비", "1000")
        ledger.delete(self.path, 1)
        self.assertEqual(ledger.load(self.path), [])
        with self.assertRaises(IndexError):
            ledger.delete(self.path, 1)

    def test_by_month(self):
        ledger.add(self.path, "2026-11-30", "지출", "교통", "1500")
        ledger.add(self.path, "2026-12-01", "지출", "식비", "8000")
        rows = ledger.by_month(ledger.load(self.path), "2026-12")
        self.assertEqual(len(rows), 1)


if __name__ == "__main__":
    unittest.main()
