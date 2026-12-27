"""Day 18, Christmas Market. Replay the whole lane, with my stall anywhere on it.

Stalls per position were read off the result chart. The replay gives back my 13.2,
the best stall's 142.5 and the median of 25, so the reading looks right.
"""
import csv
from pathlib import Path
from statistics import median

COINS = {"cocoa": 30, "cookies": 36}          # customers times price, per position
DELIVERY = {"cocoa": 7, "cookies": 9}
PARADE = range(61, 81)


def load():
    with open(Path(__file__).parent / "Day_18_stalls.csv") as f:
        rows = list(csv.DictReader(f))
    return {k: {int(r["position"]): int(r[k]) for r in rows} for k in COINS}


def sales(stalls, product, parade, drivers):
    """coins per seller at each position, and per delivery elf"""
    n = stalls[product]
    got, home = dict.fromkeys(n, 0.0), 0.0
    for spot in range(1, 101):
        money = COINS[product] * (3 if parade and spot in PARADE else 1)
        for d in range(100):
            near = [p for p in {spot - d, spot + d} if n.get(p, 0) > 0]
            if near:
                break
        if d > 2 and drivers:
            home += money
        else:
            sellers = sum(n[p] for p in near)
            for p in near:
                got[p] += money / sellers
    return got, home / drivers if drivers else 0.0


def everyone(stalls, parade, drivers=DELIVERY):
    out = []
    for product in COINS:
        got, home = sales(stalls, product, parade, drivers[product])
        out += [got[p] for p, k in stalls[product].items() for _ in range(k)]
        out += [home] * drivers[product]
    return out


def me_at(stalls, product, spot, parade):
    s = {k: dict(v) for k, v in stalls.items()}
    s["cookies"][94] -= 1
    s[product][spot] += 1
    mine = sales(s, product, parade, DELIVERY[product])[0][spot]
    return mine, 1 + sum(x > mine + 1e-9 for x in everyone(s, parade))


if __name__ == "__main__":
    stalls = load()
    room = everyone(stalls, True)
    print(f"{len(room)} sellers, best {max(room):.1f}, median {median(room):.1f}")
    print("cookie stalls from 88 up:", {p: k for p, k in stalls["cookies"].items() if p >= 88 and k})
    for parade in (True, False):
        pay, place = me_at(stalls, "cookies", 94, parade)
        print(f"cookies at 94, parade {parade}: {pay:.1f} coins, place {place}")

    print("\nsame stall, with fewer others standing on 94")
    for others in range(4, -1, -1):
        s = {k: dict(v) for k, v in stalls.items()}
        s["cookies"][94] = others + 1
        print(f"  {others} others: {sales(s, 'cookies', True, 9)[0][94]:.1f}")

    print("\nbest places for my stall, averaged over parade and no parade")
    tries = []
    for product in COINS:
        for spot in range(1, 101):
            a, b = (me_at(stalls, product, spot, p)[0] for p in (True, False))
            tries.append(((a + b) / 2, product, spot, a, b))
    for avg, product, spot, a, b in sorted(tries, reverse=True)[:6]:
        print(f"  {product:7s} {spot:3d}: {avg:5.1f}  ({a:.0f} with, {b:.0f} without)")

    s = {k: dict(v) for k, v in stalls.items()}
    s["cookies"][94] -= 1
    print("\ndelivery instead (cocoa / cookies):",
          " / ".join(f"{sales(s, k, True, DELIVERY[k] + 1)[1]:.1f}" for k in COINS))
