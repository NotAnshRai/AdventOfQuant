"""Day 19, Late Arrivals. Win rate of every arrival time against the real room."""
import csv
from pathlib import Path

import numpy as np


def load():
    with open(Path(__file__).parent / "Day_19_arrivals.csv") as f:
        return np.array([int(r["players"]) for r in csv.DictReader(f)], float)


def contest(arrive, u, coin):
    """Play many contests at once. arrive has one row per contest and three elves.
    u holds the random numbers for the gifts, coin breaks ties. Returns column 0's share of the win."""
    n = len(arrive)
    rows = np.arange(n)
    order = np.argsort(arrive + coin[:, :3], axis=1)          # same time = random order
    top = 101 - arrive                                        # best gift in each sack
    gift = np.zeros((n, 3))
    for turn in range(3):
        e = order[:, turn]
        reach = top[rows, e]
        can = np.where((gift > 0) & (gift <= reach[:, None]), gift, 0)
        prey = np.argmax(can + coin[:, 3:6] * (can > 0), axis=1)
        prize = can[rows, prey]
        steal = prize > (reach + 1) / 2                       # better than an average gift from my sack
        fresh = 1 + np.floor(u[:, turn] * np.where(steal, top[rows, prey], reach))
        gift[rows, e] = np.where(steal, prize, fresh)
        gift[rows[steal], prey[steal]] = fresh[steal]         # the robbed elf opens a new one
    best = gift.max(1)
    winners = (gift == best[:, None]).sum(1)
    return np.where(gift[:, 0] == best, 1 / winners, 0)


def win_rates(field, times, n=150_000, seed=19):
    rng = np.random.default_rng(seed)
    rivals = rng.choice(np.arange(1, 101), (n, 2), p=field / field.sum())
    u, coin = rng.random((n, 3)), rng.random((n, 6)) * 0.5
    # the same rivals and gifts for every time, so the comparison is fair
    return {t: contest(np.column_stack([np.full(n, t), rivals]), u, coin).mean() for t in times}


if __name__ == "__main__":
    field = load()
    field[20 - 1] -= 1
    print(f"arrived at 20 or earlier: {(field[:20].sum() + 1) / (field.sum() + 1):.0%}")
    w = win_rates(field, range(1, 101))
    ranked = sorted(w, key=w.get, reverse=True)
    print("best times:", ", ".join(f"{t} ({w[t]:.2%})" for t in ranked[:6]))
    print(f"mine: 20 ({w[20]:.2%}), number {ranked.index(20) + 1} of 100")

    # the top is close, so repeat it with other random numbers before trusting the order
    runs = [win_rates(field, (17, 18, 19, 20), seed=s) for s in range(1, 11)]
    first = [max(r, key=r.get) for r in runs]
    print("ten more runs:", ", ".join(f"{t} averages {np.mean([r[t] for r in runs]):.2%} and leads {first.count(t)}" for t in (17, 18, 19, 20)))

    print("\nif part of the early crowd (1 to 10) had come 10 later")
    for part in (0.25, 0.5, 1.0):
        moved = field.copy()
        shift = part * field[:10]
        moved[:10] -= shift
        moved[10:20] += shift
        w2 = win_rates(moved, range(12, 31))
        r2 = sorted(w2, key=w2.get, reverse=True)
        print(f"  {part:.0%} of them: best {r2[0]} ({w2[r2[0]]:.2%}), 20 gets {w2[20]:.2%}")
