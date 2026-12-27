"""Day 4, Snowball Duel. Put every step into the real room in place of my 63."""
import csv
from pathlib import Path

import numpy as np

STEPS = np.arange(1, 101)


def load():
    with open(Path(__file__).parent / "Day_04_steps.csv") as f:
        rows = list(csv.reader(f))[1:]
    return np.array([int(r[1]) for r in rows])


def payoff(x, y):
    p, q = x / 100, y / 100
    if x < y:
        return p - (1 - p) * q       # I throw first, a miss leaves them a free shot
    if x > y:
        return (1 - q) * p - q
    return 0.0


# work in units of 1/10,000 so that ties are exact
M = np.array([[round(10_000 * payoff(x, y)) for y in STEPS] for x in STEPS])


def replay(field, mine, new):
    """my place and mean payoff if I had thrown at `new`"""
    room = field.copy()
    room[mine - 1] -= 1
    room[new - 1] += 1
    total = M @ room                 # own match adds 0, so no correction needed
    me = total[new - 1]
    ahead = room[total > me].sum()
    level = room[total == me].sum() - 1
    return 1 + ahead, level, me / (10_000 * (room.sum() - 1))


if __name__ == "__main__":
    field = load()
    print("players", field.sum())
    for s in (63, 67, 41, 71, 50):
        place, level, pay = replay(field, 63, s)
        print(f"step {s:3d}: place {place:3d}, level with {level}, mean payoff {pay:+.5f}")

    rivals = field.copy()
    rivals[62] -= 1
    gap = rivals * (M[62] - M[66]) / 10_000
    print(f"\n63 beats 67 by {gap.sum() / rivals.sum():.4f} a match on average")
    print("rival steps that made the difference:")
    for i in np.argsort(-abs(gap))[:6]:
        print(f"  step {i + 1:3d}: {rivals[i]:3d} rivals, {gap[i] / rivals.sum():+.4f}")
