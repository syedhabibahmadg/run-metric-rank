from io import StringIO
import unittest
from rank_runs import rank


class RankTests(unittest.TestCase):
    def test_direction_and_stable_ties(self):
        sample = "run_id,loss\nslow,12\nfirst,2\nsecond,2\n"
        self.assertEqual([name for name, _ in rank(StringIO(sample), "loss")],
                         ["first", "second", "slow"])
        self.assertEqual([name for name, _ in rank(StringIO(sample), "loss", True)],
                         ["slow", "first", "second"])

    def test_rejects_invalid_metric(self):
        for value in ("NaN", "Infinity", "wrong"):
            with self.subTest(value=value), self.assertRaises(ValueError):
                rank(StringIO("run_id,loss\none," + value), "loss")

    def test_duplicate_run(self):
        with self.assertRaisesRegex(ValueError, "duplicate"):
            rank(StringIO("run_id,loss\none,1\none,2\n"), "loss")
