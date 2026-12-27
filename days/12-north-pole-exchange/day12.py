"""Day 12, North Pole Exchange. Recompute the crowding if I send all 100 down one loop."""
import csv
from math import prod
from pathlib import Path

RATE = {"CT": .3984, "CB": 1.2202, "CS": .6111, "TC": 2.5522, "TB": 3.2266, "TS": 1.5751,
        "BC": .8332, "BT": .3150, "BS": .4960, "SC": 1.6598, "ST": .6388, "SB": 2.0241}
PLAYERS = 392           # entries when the shares were published


def trades(loop):
    return [loop[i:i + 2] for i in range(len(loop) - 1)]


def load():
    with open(Path(__file__).parent / "Day_12_loops.csv") as f:
        rows = list(csv.DictReader(f))
    return ({r["route"]: float(r["share_pct"]) for r in rows},
            {r["route"]: float(r["final"]) for r in rows},
            {r["route"]: float(r["own_allocation_pct"]) for r in rows})


def returns(share):
    """each trade loses 0.03% per percent of all Candy on it, and gets half of that
    back for flow going the other way"""
    use = dict.fromkeys(RATE, 0.0)
    for loop, s in share.items():
        for t in trades(loop):
            use[t] += s
    return {loop: prod(RATE[t] * 0.9997 ** (use[t] - use[t[::-1]] / 2) for t in trades(loop))
            for loop in share}


def with_me(share, old, new):
    return {k: s + (new.get(k, 0) - old[k]) / PLAYERS for k, s in share.items()}


if __name__ == "__main__":
    share, final, mine = load()
    r = returns(share)
    print("loop    published  recomputed")
    for k in list(share)[:6]:
        print(f"{k:6s}  {final[k]:.4f}     {r[k]:.4f}")
    print("largest difference", round(max(abs(r[k] - final[k]) for k in share), 4))

    print("\nmy 100 Candy, with the crowding redone each time")
    tries = {"70 CTBC + 30 CTBSC (entered)": {"CTBC": 70, "CTBSC": 30},
             "100 CTBC": {"CTBC": 100},
             "100 CTSBC": {"CTSBC": 100},
             "80 CTBC + 20 CSTBC": {"CTBC": 80, "CSTBC": 20}}
    for name, split in tries.items():
        x = returns(with_me(share, mine, split))
        print(f"  {name:30s} {sum(n * x[k] for k, n in split.items()):.3f}")
    frozen = 100 * final["CTBC"]
    moved = 100 * returns(with_me(share, mine, {"CTBC": 100}))["CTBC"]
    base = 100 * r["CTBC"]
    print(f"\nmoving my 30 over costs me only {base - moved:.4f} in extra crowding (frozen rates say {frozen:.2f})")
