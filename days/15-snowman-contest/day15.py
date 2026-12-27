"""Day 15, Snowman Contest. Win rate of every target.

The heights are exact. The rivals are estimated, because targets were only published in bands.
"""
import csv
from pathlib import Path

import numpy as np

TOP = 210


def heights(target):
    """chance of each final height. Index 0 holds the snowmen that fell over."""
    p = np.zeros(TOP)
    now = np.zeros(TOP)
    now[0] = 1
    for h in range(target):                 # still short of the target, so roll again
        for roll in range(2, 11):
            now[h + roll] += now[h] / 10
        p[0] += now[h] / 10                 # rolled a one
    p[target:] += now[target:]
    return p


def load(name):
    with open(Path(__file__).parent / name) as f:
        return list(csv.DictReader(f))


def room():
    """Targets are published in bands. Spread each band evenly, up to 200."""
    n = np.zeros(201)
    for r in load("Day_15_targets.csv"):
        lo, hi = int(r["minimum"]), min(int(r["maximum"] or 200), 200)
        n[lo:hi + 1] += int(r["entries"]) / (hi - lo + 1)
    return n / n.sum()


def win_rate(mine, rival):
    """rival = height distribution of one random opponent. Equal heights share the win."""
    below = np.cumsum(rival) - rival
    win = below ** 2 + below * rival + rival ** 2 / 3
    return (mine[1:] * win[1:]).sum()       # a fallen snowman can't win


if __name__ == "__main__":
    P = np.array([heights(t) if t else np.eye(1, TOP)[0] for t in range(201)])
    rival = room() @ P
    calc = np.array([100 * win_rate(P[t], rival) for t in range(1, 101)])
    site = np.array([float(r["win rate %"]) for r in load("Day_15_win_rate_by_target.csv")])
    print(f"average gap to the published curve: {abs(calc - site).mean():.2f} points")
    print("\ntarget  still standing  average height  my calc  published")
    for t in (10, 17, 20, 24, 29, 35, 46, 60, 80):
        up = 1 - P[t][0]
        print(f"{t:6d}  {up:14.1%}  {P[t][1:] @ np.arange(1, TOP) / up:14.1f}  {calc[t - 1]:7.2f}  {site[t - 1]:9.2f}")
    print(f"\n17 against 29: {site[28] - site[16]:.2f} points of win rate")
    flat = [t for t in range(1, 101) if site[t - 1] > site.max() - 0.25]
    print(f"{len(flat)} targets between {min(flat)} and {max(flat)} are within 0.25 points of the best")
