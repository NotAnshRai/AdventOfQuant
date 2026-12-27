"""Day 14, Snow Fort Siege. Did the last 11 soldiers pay for themselves?

The full field was never published, only averages per fort. The rivals here are
random splits built around those averages, with army sizes from the published hiring
bands. I run four kinds of room and only trust a conclusion that holds in all of them.
"""
import csv
from pathlib import Path

import numpy as np

VALUE = np.arange(1, 11)
MINE = np.array([2, 4, 4, 4, 3, 3, 26, 30, 33, 2])


def read(name):
    with open(Path(__file__).parent / name) as f:
        return list(csv.DictReader(f))


def load():
    rows = read("Day_14_forts.csv")
    return np.array([float(r["mean"]) for r in rows]), np.array([int(r["winner"]) for r in rows])


def net(a, field):
    """canes per siege: a fort goes to the bigger army, equal armies split it, and each hire costs 0.25"""
    won = np.where(a > field, 1.0, np.where((a == field) & (a > 0), 0.5, 0.0))
    return (won @ VALUE).mean() - 0.25 * max(0, a.sum() - 100)


def make_field(mean, spread, n, rng):
    """low spread = most rivals go all in on a few forts, high spread = everyone near the average"""
    low, high, count = np.array([[int(r[k]) for k in ("minimum", "maximum", "entries")]
                                 for r in read("Day_14_soldiers_hired.csv")]).T
    band = rng.choice(len(count), n, p=count / count.sum())
    size = 100 + rng.integers(low[band], high[band] + 1)
    want = rng.dirichlet(spread * mean / mean.sum() * 10, n) * size[:, None]
    army = np.floor(want).astype(int)
    # whole soldiers only: the largest fractions get the ones left over, so every army adds up
    order = np.argsort(np.argsort(army - want, axis=1), axis=1)
    return army + (order < (size - army.sum(1))[:, None])


def trim(a, k):
    """take k soldiers off the big three in turn"""
    a = a.copy()
    for i in range(k):
        a[[6, 7, 8][i % 3]] -= 1
    return a


if __name__ == "__main__":
    mean, winner = load()
    rng = np.random.default_rng(14)
    print("soldiers on forts 7-9:", MINE[6:9].sum(), "of", MINE.sum())
    print("the real winner hired", winner.sum() - 100)
    print("\nrivals          entered   no hires   winner's split   even split")
    even = np.full(10, 10)
    for name, spread in [("very spiky", 0.4), ("spiky", 1.0), ("mixed", 2.5), ("near average", 8)]:
        f = make_field(mean, spread, 40_000, rng)
        v = [net(x, f) for x in (MINE, trim(MINE, 11), winner, even)]
        print(f"{name:13s} {v[0]:9.2f} {v[1]:10.2f} {v[2]:16.2f} {v[3]:12.2f}")

    print("\nthe fee for 11 hires is 2.75 canes a siege")
    f = make_field(mean, 1.0, 40_000, rng)
    print("hires kept, against spiky rivals:")
    for k in (11, 8, 5, 2, 0):
        a = trim(MINE, k)
        print(f"  {11 - k:2d} hires: {net(a, f):.2f}")
