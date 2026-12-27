"""Spot checks for the season ledger and archived candidates, not server authentication."""
import csv
import math
import runpy
import unittest
from decimal import Decimal
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

def rows(pattern):
    with next(ROOT.glob(pattern)).open(encoding="utf-8") as f:
        return list(csv.DictReader(f))

def candidate(number):
    file = next(ROOT.glob(f"bonus/B{number}-*/archived_policy.py"))
    return runpy.run_path(str(file), init_globals={"math": math})["strategy"]

class SeasonTests(unittest.TestCase):
    def test_calendar(self):
        games = rows("data/rounds.csv")
        self.assertEqual(len(games), 30)
        totals = [Decimal(d['display_points_before_replacement']) for d in games[:25]]
        self.assertEqual(sum(totals), Decimal('1722.7'))
        for b in rows("data/bonus_accounting.csv"):
            i = int(b["day"]) - 1
            self.assertEqual(games[i]["bonus_used"], b["bonus_if_replaced"])
            totals[i] += Decimal(b["gain"])
            self.assertEqual(totals[i], Decimal(b["counted_points"]))
        self.assertEqual(sum(totals), Decimal("1986.0"))

    def test_routes(self):
        routes = rows("days/12-*/*loops.csv")
        candy = sum(float(row["own_allocation_pct"]) * float(row["final"]) for row in routes)
        self.assertAlmostEqual(candy, 101.891)

    def test_auction(self):
        bids = {int(row["bid"]): int(row["players"]) for row in rows("days/22-*/*bids.csv")}
        bids[83] -= 1
        self.assertEqual(sum(bids.values()), 294)
        self.assertEqual(bids[82] + bids[83], 5)
        self.assertEqual(sum(bids[b] for b in range(10, 30)), 94)

    def test_archived_examples(self):
        table = candidate(1)
        self.assertEqual([table(x) for x in (62,76,77,100)], [68,74,82,92])
        self.assertEqual(candidate(3)(20, list(range(1,50))), 0)
        self.assertIn(candidate(4)(2,[0,6,5,4]+[0]*97,0.25), range(1,10))
        self.assertEqual(candidate(5)(0,2525,[],[]),44)
