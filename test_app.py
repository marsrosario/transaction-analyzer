from app import prepare, summarize
import unittest
class TestApp(unittest.TestCase):
    def test_totals(self):
        self.assertEqual(summarize(prepare([(1.25,"A"),(-.50,"B")])), {"deposits":125,"withdrawals":50,"net":75,"count":2})
    def test_empty(self):
        self.assertEqual(summarize([])["net"],0)
