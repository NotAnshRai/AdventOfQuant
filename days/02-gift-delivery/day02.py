"""Day 2, Gift Delivery. What did moving one reindeer from South America to Asia change?

The full field was never published, so the rivals are drawn from the published histogram.
"""
import csv
from pathlib import Path

import numpy as np

HERE = Path(__file__).parent
VALUE = np.array([1, 2, 3, 5, 8, 13, 21])      # Antarctica ... Asia
MINE = np.array([5, 0, 0, 21, 1, 1, 72])
BEST = np.array([5, 0, 0, 20, 1, 1, 73])       # the winning entry


def margin(a, b):
    """points for a minus points for b, one row of b per rival"""
    return (np.sign(a - b) * VALUE).sum(axis=-1)


def rough_field(n, seed=2):
    """Rivals drawn region by region from the published histogram, rescaled to 100.

    The bar heights are only a picture of the counts and the regions are drawn
    independently, so this is a simulated room with roughly the right shape.
    """
    rng = np.random.default_rng(seed)
    bars = {v: [] for v in VALUE}
    with open(HERE / "Day_02_bar_heights.csv") as f:
        for r in csv.DictReader(f):
            bars[int(r["tower"])].append((int(r["min"]), int(r["max"]), float(r["height_px_not_count"])))
    cols = []
    for v in VALUE:
        lo, hi, h = np.array(bars[v]).T
        i = rng.choice(len(h), n, p=h / h.sum())
        cols.append(rng.integers(lo[i].astype(int), hi[i].astype(int) + 1))
    raw = np.array(cols, float).T
    raw = raw[(raw.sum(1) > 70) & (raw.sum(1) < 130)]     # keep splits that were nearly legal
    room = np.floor(100 * raw / raw.sum(1, keepdims=True)).astype(int)
    room[np.arange(len(room)), room.argmax(1)] += 100 - room.sum(1)
    return room


def record(a, room):
    m = margin(a, room)
    return (m > 0).mean(), (m == 0).mean(), (m < 0).mean()


if __name__ == "__main__":
    rival = np.array([4, 4, 5, 20, 9, 13, 45])
    print("example rival, my margin:", margin(MINE, rival))
    worse = MINE + [-1, 0, 0, 0, 0, 0, 1]
    print("same rival with one reindeer moved from Antarctica to Asia:", margin(worse, rival))

    room = rough_field(400_000)
    print(f"\nsimulated room of {len(room)} rivals")
    print("mean sent per region", room.mean(0).round(1))
    print("            win    draw   loss")
    for name, a in [("mine", MINE), ("winner", BEST)]:
        print(f"{name:8s}  " + "  ".join(f"{x:.3f}" for x in record(a, room)))
    print("real mine  {:.3f}  {:.3f}  {:.3f}".format(453 / 581, 16 / 581, 112 / 581))

    before, after = np.sign(margin(MINE, room)), np.sign(margin(BEST, room))
    print(f"\nthe one-reindeer move helped in {np.mean(after > before):.2%} of matches"
          f" and hurt in {np.mean(after < before):.2%}")
    print("head to head, me against the winner:", margin(MINE, BEST))
