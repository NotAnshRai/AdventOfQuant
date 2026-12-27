"""Day 11, Cookie Jar. Take my 39 out of the room and try every other guess.

The jar is ten dice. The highest guess at or below it wins `jar` cookies, shared.
The counts were read off a chart, so expect small differences from the site.
"""
import csv
from pathlib import Path

import numpy as np

SCALE = 10_000          # the site pays the total over this many jars


def ten_dice():
    p = np.ones(1)
    for _ in range(10):
        p = np.convolve(p, np.ones(6) / 6)
    return dict(zip(range(10, 61), p))


PROB = ten_dice()


def load():
    with open(Path(__file__).parent / "Day_11_guesses.csv") as f:
        return {int(r["guess"]): int(r["digitized_count"]) for r in csv.DictReader(f)}


def earns(room, g):
    """a guess wins on every jar from itself up to just below the next guess above"""
    above = [x for x in room if x > g and room[x] > 0]
    stop = min(above) if above else 61
    return SCALE * sum(j * PROB[j] for j in range(g, stop)) / room[g]


def switch(room, new, old=39):
    r = dict(room)
    r[old] -= 1
    r[new] += 1
    return earns(r, new), r


def place(room, g):
    pay = {x: earns(room, x) for x, n in room.items() if n}
    return 1 + sum(n for x, n in room.items() if n and pay[x] > pay[g] + 1e-9)


if __name__ == "__main__":
    room = load()
    print("players", sum(room.values()), " on 37, 38, 39:", [room[g] for g in (37, 38, 39)])
    print(f"39 earned {earns(room, 39):.1f}, place {place(room, 39)}")

    out = []
    for g in room:
        pay, r = switch(room, g)
        out.append((pay, g, place(r, g)))
    print("\nbest places to move my one guess")
    for pay, g, p in sorted(out, reverse=True)[:6]:
        print(f"  {g}: {pay:7.1f} cookies, place {p}")
    print("\nclose to where I was")
    for pay, g, p in sorted(out, key=lambda t: t[1]):
        if 36 <= g <= 44:
            print(f"  {g}: {pay:7.1f} cookies, place {p}")
