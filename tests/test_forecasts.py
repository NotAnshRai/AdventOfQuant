"""Checks for the forecast scorecard."""
import runpy
import unittest
from pathlib import Path

import numpy as np

S = runpy.run_path(str(Path(__file__).resolve().parents[1] / "forecasts/scorecard.py"))


class ForecastTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.games, cls.rows = S["scorecard"]()

    def test_rooms(self):
        for names, rooms, real in self.games.values():
            self.assertEqual(rooms.shape, (500, len(names)))
            np.testing.assert_allclose(rooms.sum(1), 100)
            self.assertAlmostEqual(real.sum(), 100)

    def test_totals(self):
        self.assertEqual((sum(r["inside"] for r in self.rows), sum(r["options"] for r in self.rows)), (55, 95))
        overlap = [100 - np.mean([r[k] for r in self.rows]) for k in ("wrong_place", "even_guess")]
        np.testing.assert_allclose(overlap, [80.6, 65.8], atol=0.05)
        later = [r for r in self.rows if "k" in r]
        self.assertEqual([r["day"] for r in later], [10, 11, 12, 17, 19, 22, 25])
        self.assertEqual((sum(r["inside"] for r in later), sum(r["inside_fixed"] for r in later)), (43, 52))

    def test_rule_uses_earlier_games_only(self):
        past = []
        for r in self.rows:
            if "k" in r:
                self.assertAlmostEqual(r["k"], S["learn"](past))
            names, rooms, real = self.games[r["day"]]
            past.append(S["miss"](rooms.mean(0), real))

    def test_learn(self):
        # one game, five misses: the fourth smallest covers 80%
        self.assertEqual(S["learn"]([np.array([5, 1, 4, 2, 3])]), 4)

    def test_learn_at_exactly_80_percent(self):
        # (2/5 + 1 + 1) / 3 is exactly 4/5, which floats can miss
        self.assertEqual(S["learn"]([np.array([1, 1, 2, 2, 2]), np.ones(5), np.ones(5)]), 1)

    def test_a_right_forecast_would_pass(self):
        # one of my own rooms standing in for the real one should land inside about 80% of the time
        right = S["if_i_was_right"](self.games, tries=2000)
        self.assertGreater(right.mean() / 95, 0.78)
        self.assertGreater(right.min(), 40)


if __name__ == "__main__":
    unittest.main()
