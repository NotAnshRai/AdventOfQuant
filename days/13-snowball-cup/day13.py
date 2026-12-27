"""Day 13, Snowball Cup. The odds before the draw, using the strengths after betting."""
import csv
from pathlib import Path

import numpy as np

POINTS = np.array([0, 1, 3, 7, 15])        # by matches won


def load():
    with open(Path(__file__).parent / "Day_13_bracket.csv") as f:
        rows = list(csv.DictReader(f))
    return [r["team"] for r in rows], np.array([float(r["strength_after_bets"]) for r in rows])


def play(strength, n, rng):
    """n cups. Teams are in bracket order. Returns points per team, one row per cup."""
    alive = np.tile(np.arange(16), (n, 1))
    wins = np.zeros((n, 16), int)
    rows = np.arange(n)[:, None]
    while alive.shape[1] > 1:
        a, b = alive[:, ::2], alive[:, 1::2]
        pa = strength[a] ** 2 / (strength[a] ** 2 + strength[b] ** 2)
        won = np.where(rng.random(pa.shape) < pa, a, b)
        wins[rows, won] += 1
        alive = won
    return POINTS[wins]


def tickets(teams, bets):
    return np.array([bets.get(t, 0) for t in teams])


if __name__ == "__main__":
    teams, s = load()
    pts = play(s, 400_000, np.random.default_rng(13))
    print("team       strength  mean points  wins the cup")
    for i in np.argsort(-pts.mean(0))[:8]:
        print(f"{teams[i]:10s} {s[i]:7.1f}  {pts[:, i].mean():10.2f}  {np.mean(pts[:, i] == 15):10.1%}")

    bets = {
        "entered: Sleigh 6, Wrapping 3, Candy 1": {"Sleigh": 6, "Wrapping": 3, "Candy": 1, "Icicle": -10},
        "earlier: Sleigh 6, Cookie 3, Candy 1": {"Sleigh": 6, "Cookie": 3, "Candy": 1, "Icicle": -10},
        "Titans 10": {"Titans": 10, "Icicle": -10},
        "Mailroom 10 (hindsight)": {"Mailroom": 10, "Icicle": -10},
    }
    print("\nbets                                      mean    sd   21 or less")
    for name, b in bets.items():
        x = pts @ tickets(teams, b)
        print(f"{name:40s} {x.mean():5.1f} {x.std():5.1f}   {np.mean(x <= 21):.1%}")
