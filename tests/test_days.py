"""The daily scripts should give back the numbers on the result pages."""
import importlib.util
import unittest
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[1]


def day(n):
    file = next(ROOT.glob(f"days/{n:02d}-*/day{n:02d}.py"))
    spec = importlib.util.spec_from_file_location(file.stem, file)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


class MatchesTheSite(unittest.TestCase):
    def test_01_target(self):
        d = day(1)
        self.assertAlmostEqual(d.target(d.ROOM_MEAN), 17.767, places=3)
        self.assertAlmostEqual(d.error(19.815), 2.048, places=3)

    def test_02_example(self):
        d = day(2)
        rival = np.array([4, 4, 5, 20, 9, 13, 45])
        self.assertEqual(d.margin(d.MINE, rival), 1)
        self.assertEqual(d.margin(d.MINE + [-1, 0, 0, 0, 0, 0, 1], rival), 0)

    def test_03_zero_sum(self):
        d = day(3)
        for r in d.RIVALS.values():
            self.assertEqual(d.match(d.MINE, r), -d.match(r, d.MINE))
        self.assertLessEqual(d.match(d.MINE, d.best_reply(d.MINE)), 0)

    def test_04_places(self):
        d = day(4)
        field = d.load()
        self.assertEqual(d.replay(field, 63, 63)[:2], (1, 2))
        self.assertEqual(d.replay(field, 63, 67)[0], 333)

    def test_05_sides(self):
        # value 25 against an estimate of 27, traded at 26: bad if I bought, good if I sold
        d = day(5)
        self.assertEqual(d.my_side("buy", 25, 27, 26), (-2, -1))
        self.assertEqual(d.my_side("sell", 25, 27, 26), (2, 1))

    def test_06_payout(self):
        d = day(6)
        self.assertAlmostEqual(d.payout(d.MINE, d.ROOM), 110.5)
        self.assertEqual(d.payout([0, 0, 0, 0, 100], d.ROOM), 200)

    def test_07_coin(self):
        d = day(7)
        w = d.posterior(2, 6, np.ones_like(d.GRID))
        self.assertAlmostEqual((w * d.GRID).sum(), 3 / 10, places=4)
        # an interval that covers everything can't miss, so it scores 0
        self.assertAlmostEqual(d.table(w)[0, 100], 0, places=6)

    def test_08_haul(self):
        d = day(8)
        shares, size = d.load()
        shares["A"] -= 1
        shares["D"] -= 1
        self.assertAlmostEqual(d.haul(("A", "D"), shares, size, 68), 82.1, places=1)

    def test_09_profit(self):
        d = day(9)
        self.assertAlmostEqual(d.profit(d.MINE, d.EARLY, *d.load()), 4.92, delta=0.03)

    def test_10_collapse(self):
        d = day(10)
        planned = d.load()
        self.assertEqual(d.collapse_day(planned, 55), 10)
        self.assertEqual([d.paid(x, 10) for x in (6, 9, 10, 11)], [200, 260, 140, 0])

    def test_11_cookies(self):
        d = day(11)
        room = d.load()
        self.assertAlmostEqual(d.earns(room, 39), 475.8, places=1)
        self.assertEqual(d.place(room, 39), 271)
        self.assertAlmostEqual(d.switch(room, 25)[0], 3436.7, delta=0.2)

    def test_12_rates(self):
        d = day(12)
        share, final, _ = d.load()
        got = d.returns(share)
        self.assertLess(max(abs(got[k] - final[k]) for k in final), 0.0005)

    def test_13_my_score(self):
        d = day(13)
        teams, _ = d.load()
        real = np.array([7, 0, 0, 1, 3, 0, 0, 1, 3, 0, 0, 1, 0, 15, 1, 0])
        bets = {"Sleigh": 6, "Wrapping": 3, "Candy": 1, "Icicle": -10}
        self.assertEqual(real @ d.tickets(teams, bets), 21)

    def test_14_example_on_the_page(self):
        # 32 canes won with 10 hires nets 29.5
        d = day(14)
        me = np.array([0, 0, 20, 0, 0, 0, 20, 25, 25, 20])
        rival = np.array([[5, 5, 5, 10, 10, 15, 10, 10, 10, 20]])
        self.assertAlmostEqual(d.net(me, rival), 29.5)

    def test_14_armies_add_up(self):
        d = day(14)
        size = d.make_field(d.load()[0], 1.0, 5000, np.random.default_rng(1)).sum(1)
        self.assertEqual((size.min(), size.max()), (100, 200))
        self.assertAlmostEqual((size == 100).mean(), 62 / 373, delta=0.02)

    def test_15_curve(self):
        d = day(15)
        P = np.array([d.heights(t) if t else np.eye(1, d.TOP)[0] for t in range(201)])
        np.testing.assert_allclose(P.sum(1), 1)
        rival = d.room() @ P
        site = [float(r["win rate %"]) for r in d.load("Day_15_win_rate_by_target.csv")]
        calc = [100 * d.win_rate(P[t], rival) for t in range(1, 101)]
        self.assertLess(np.mean(np.abs(np.array(calc) - site)), 0.25)

    def test_16_sparkles(self):
        d = day(16)
        _, actual = d.load()
        self.assertAlmostEqual(sum(d.worth(g, actual) for g in d.MINE), 0.487, places=3)

    def test_17_fog(self):
        # fog at 50: 60 is lost, 42 beats 30. A tie goes to the higher tie break.
        d = day(17)
        h = np.array([[42, 60, 30], [60, 42, 30], [42, 42, 30], [42, 42, 30]])
        tie = np.array([[0, 0, 0], [0, 0, 0], [.2, .1, 0], [.1, .2, 0]])
        self.assertEqual(list(d.flight(h, np.full(4, 50), tie)), [2, 0, 2, 1])
        self.assertAlmostEqual(d.score(d.PLANS["entered 42/3/12/42"], "anything")[0], 0.6317, delta=0.004)

    def test_18_market(self):
        d = day(18)
        stalls = d.load()
        room = d.everyone(stalls, True)
        self.assertEqual((len(room), round(max(room), 1), round(d.median(room), 1)), (317, 142.5, 25))
        pay, place = d.me_at(stalls, "cookies", 94, True)
        self.assertAlmostEqual(pay, 13.2)
        self.assertEqual(place, 236)

    def test_19_win_rate(self):
        d = day(19)
        field = d.load()
        field[19] -= 1
        self.assertAlmostEqual(d.win_rates(field, [20])[20], 0.4172, delta=0.006)

    def test_20_crowd(self):
        d = day(20)
        others = d.load("midnight")
        others["g6"] -= 1
        self.assertEqual(d.crowd("g6", others), 68)

    def test_21_dice(self):
        d = day(21)
        self.assertEqual(len(d.all_dice()), 331)
        self.assertEqual([d.compare(d.MINE, f) for f in d.FAVOURITES], [(17, 16), (14, 13)])

    def test_21_ties_share_a_rank(self):
        d = day(21)
        dice, room = d.all_dice(), {k: n for k, (n, _) in d.load().items()}
        level = [x for x in dice if d.average(x, room) == d.average(d.MINE, room)]
        self.assertEqual((d.average(d.MINE, room), len(level)), (115 / 128, 2))
        self.assertEqual([d.rank(x, dice, room) for x in level], [7, 7])

    def test_22_strictly_more_than_two_percent(self):
        d = day(22)
        self.assertEqual([d.needed(m) for m in (49, 50, 51, 294, 300)], [1, 2, 2, 6, 7])

    def test_22_replay(self):
        d = day(22)
        rivals = d.load()
        rivals[83] -= 1
        _, place, pts = d.replay(83, rivals)
        self.assertEqual((place, round(pts, 1)), (177, 42.6))
        self.assertEqual(d.replay(24, rivals)[1], 1)

    def test_23_fights(self):
        d = day(23)
        self.assertEqual(d.fight(d.MINE, d.OTHER), 0.5)
        plans = list(d.load())
        T = d.table(plans, plans)
        for i, a in enumerate(plans):
            for j, b in enumerate(plans):
                self.assertEqual(T[i, j], d.fight(a, b))

    def test_24_coins(self):
        d = day(24)
        self.assertEqual(d.result(d.MINE, [7, 8, 9, 15]), 201)
        top, bids = d.load()
        self.assertEqual(d.result(bids, bids), top)

    def test_25_town(self):
        d = day(25)
        self.assertEqual(len(d.LOOT), 78)
        for route in (d.I1, d.B12, d.follow("L2:WWNWWWSSWWNWNWSWWSSSSEESSSENEEEN")):
            d.check(route)


if __name__ == "__main__":
    unittest.main()
