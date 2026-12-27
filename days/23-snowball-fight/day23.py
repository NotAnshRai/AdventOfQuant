"""Day 23, Snowball Fight. All legal plans against each other and against the popular ones."""
import csv
from itertools import product
from pathlib import Path

import numpy as np

MINE, OTHER = "MDTDMDTM", "MDDTMDTM"


def legal(plan):
    """a throw needs a snowball in stock, and at most three ducks"""
    stock = 0
    for move in plan:
        stock += (move == "M") - (move == "T")
        if stock < 0:
            return False
    return plan.count("D") <= 3


def fight(a, b):
    """1 win, 0 loss, 0.5 nobody hit. A throw only hits someone who is making."""
    for x, y in zip(a, b):
        if x == "T" and y == "M":
            return 1.0
        if x == "M" and y == "T":
            return 0.0
    return 0.5


def table(plans, rivals):
    A = np.array([[*p] for p in plans])
    B = np.array([[*p] for p in rivals])
    out = np.full((len(A), len(B)), 0.5)
    done = np.zeros_like(out, bool)
    for t in range(8):
        a, b = A[:, t, None], B[None, :, t]
        hit, got = (a == "T") & (b == "M") & ~done, (a == "M") & (b == "T") & ~done
        out[hit], out[got] = 1, 0
        done |= hit | got
    return out


def load():
    with open(Path(__file__).parent / "Day_23_plans.csv") as f:
        return {r["plan"]: (int(r["players"]), float(r["win rate %"])) for r in csv.DictReader(f)}


if __name__ == "__main__":
    plans = ["".join(p) for p in product("MDT", repeat=8) if legal(p)]
    seen = load()
    print(len(plans), "legal plans")
    print("record: (116 + 96/2) / 309 =", f"{(116 + 48) / 309:.1%}")

    print("\nplan       players  room win rate  against mine  against", OTHER)
    word = {1.0: "wins", 0.5: "draws", 0.0: "loses"}
    for p, (n, w) in seen.items():
        print(f"{p}  {n:7d}  {w:12.2f}%  {word[fight(p, MINE)]:>12s}  {word[fight(p, OTHER)]:>10s}")

    n = np.array([k for k, _ in seen.values()], float)
    T = table(plans, list(seen))
    avg = T @ n / n.sum()
    order = np.argsort(-avg)
    print(f"\nbest plans against the {n.sum():.0f} published entries")
    for i in order[:5]:
        print(f"  {plans[i]}  {avg[i]:.1%}")
    for p in (MINE, OTHER, "MMDTTMDT"):
        i = plans.index(p)
        print(f"  {p}  {avg[i]:.1%}, number {np.sum(avg > avg[i]) + 1} of {len(plans)}")

    both = [i for i, p in enumerate(plans) if fight(p, MINE) == 1 and fight(p, OTHER) == 1]
    print(f"\n{len(both)} plans beat both {MINE} and {OTHER}")
