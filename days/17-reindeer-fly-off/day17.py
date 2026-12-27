"""Day 17, Reindeer Fly-Off. Four plans under the same fog against the same rivals.

First heights are the published ones. Second heights were never published, only their
medians (33, 35, 38), so I try three different guesses for how rivals fly second.
"""
import csv
from pathlib import Path

import numpy as np

PLANS = {
    "entered 42/3/12/42": (42, 3, 12, 42),
    "winner 56/11/12/14": (56, 11, 12, 14),
    "earlier 57/9/1/46": (57, 9, 1, 46),
    "earlier 53/9/1/46": (53, 9, 1, 46),
}


def first_heights():
    with open(Path(__file__).parent / "Day_17_first_heights.csv") as f:
        n = np.array([int(r["players"]) for r in csv.DictReader(f)], float)
    n[42 - 1] -= 1                  # take my own flight out
    return n / n.sum()


def rank(h, tie):
    """0 lowest, 1 middle, 2 highest, ties in random order. h has one row per contest."""
    return np.argsort(np.argsort(h + tie, axis=1), axis=1)


def flight(h, fog, tie):
    """points of the first column: 2 for the highest that isn't lost, 1 for the next"""
    alive = h <= fog[:, None]
    key = np.where(alive, h + tie, -1)
    beaten_by = (key[:, 1:] > key[:, :1]).sum(1)
    return np.where(alive[:, 0], np.maximum(0, 2 - beaten_by), 0)


def second(style, r, first, rng):
    base = np.array([33, 35, 38])[r]
    if style == "near the medians":
        return np.clip(np.rint(rng.normal(base, 15)), 1, 100)
    if style == "anything":
        return rng.integers(1, 101, r.shape)
    # careful after flying highest, bold after flying lowest
    return np.clip(np.rint(first + np.array([10, 0, -15])[r] + rng.normal(0, 8, r.shape)), 1, 100)


def score(plan, style, n=400_000, seed=17):
    rng = np.random.default_rng(seed)           # same seed, so same fog and same rivals for every plan
    fog = rng.integers(1, 101, n)
    rivals = rng.choice(np.arange(1, 101), (n, 2), p=first_heights())
    tie1, tie2 = rng.random((2, n, 3)) * 0.5
    h1 = np.column_stack([np.full(n, plan[0]), rivals])
    r = rank(h1, tie1)
    h2 = np.column_stack([np.array(plan[1:])[r[:, 0]], second(style, r[:, 1:], rivals, rng)])
    a, b = flight(h1, fog, tie1), flight(h2, fog, tie2)
    return a.mean(), b.mean(), [b[r[:, 0] == k].mean() for k in range(3)], [np.mean(r[:, 0] == k) for k in range(3)]


if __name__ == "__main__":
    for style in ("near the medians", "anything", "follows the first flight"):
        print(f"\nrivals' second flight: {style}")
        print("plan                  first  second  total   second flight after low / mid / high")
        for name, plan in PLANS.items():
            a, b, by, _ = score(plan, style)
            print(f"{name:20s}  {a:.3f}   {b:.3f}  {a + b:.3f}   " + " / ".join(f"{x:.2f}" for x in by))
    print("\nhow often each plan flies lowest / middle / highest")
    for name, plan in PLANS.items():
        print(f"{name:20s}  " + " / ".join(f"{x:.0%}" for x in score(plan, "anything")[3]))
    print("\nreal scores: mine 1.51, winner 1.89")
