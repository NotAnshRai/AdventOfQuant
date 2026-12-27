"""Day 9, Reindeer Derby. Expected profit of a split on the final board."""
import csv
from pathlib import Path

NAMES = ["Rudolph", "Comet", "Vixen", "Cupid", "Blitzen"]
MINE = [35, 25, 19, 10, 11]
EARLY = 1.049


def load():
    with open(Path(__file__).parent / "Day_09_board.csv") as f:
        rows = {r["pool"]: r for r in csv.DictReader(f)}
    chance = [float(rows[n]["chance_pct"]) / 100 for n in NAMES]
    chips = [float(rows[n]["weighted_chips"]) for n in NAMES]
    return chance, chips


def profit(split, bonus, chance, chips):
    """chips already on the board include mine, so take mine out first"""
    rest = [c - EARLY * m for c, m in zip(chips, MINE)]
    pool = sum(rest) + bonus * sum(split)
    back = sum(p * pool * bonus * s / (r + bonus * s) for p, r, s in zip(chance, rest, split) if s)
    return back - sum(split)


if __name__ == "__main__":
    chance, chips = load()
    pool = sum(chips)
    print("runner    chance  share of pool  worth per weighted chip")
    for n, p, c in zip(NAMES, chance, chips):
        print(f"{n:8s}  {p:6.2%}  {c / pool:13.2%}  {p * pool / c:.4f}")

    print(f"\nmy split at 21:03: {profit(MINE, EARLY, chance, chips):+.2f}")
    print("all 100 on one runner, with my early bonus / with no bonus")
    for i, n in enumerate(NAMES):
        one = [100 if j == i else 0 for j in range(5)]
        print(f"  {n:8s} {profit(one, EARLY, chance, chips):+.2f}  {profit(one, 1.0, chance, chips):+.2f}")
    moved = [35, 35, 19, 0, 11]
    print(f"\nmoving my 10 from Cupid to Comet: {profit(moved, EARLY, chance, chips):+.2f}")
