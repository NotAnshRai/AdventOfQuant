"""Day 25, Present Raid. Race whole routes and see where they collide."""
import json
from itertools import combinations
from pathlib import Path

# digits are houses, T trees, P pond, S shed
TOWN = """
. 5 5 4 . . 3 3 5 5 . .
4 . 4 . 3 T 3 2 . 4 4 4
5 3 T . 3 2 2 3 2 . T 5
4 . . 3 1 . 1 1 3 3 . 3
4 . 2 1 P P . 2 . 3 . .
3 2 3 . P S S . . . . 3
2 2 3 . 1 S S 1 2 T 3 .
4 T . 2 . 1 2 . 2 2 3 .
. 4 3 2 . . 3 . 4 P P 4
5 4 3 T 3 . 3 . 4 P 4 .
. . 3 . 2 . . T 5 . . 5
. 5 5 4 . 3 . 4 5 . . 5
"""
GRID = {}
for r, line in enumerate(TOWN.split("\n")[1:-1]):
    for c, x in enumerate(line.split()):
        GRID["ABCDEFGHIJKL"[c] + str(r + 1)] = x
LOOT = {s: int(x) for s, x in GRID.items() if x.isdigit()}
MOVE = {"N": (0, -1), "S": (0, 1), "E": (1, 0), "W": (-1, 0)}

# The route in my notes starting at I1, and the main alternative.
I1 = ("I1 J1 J2 K2 L2 L3 L4 L5 L6 K6 K7 K8 L8 L9 L10 K10 K11 L11 L12 K12 J12 I12 I11 I10 "
      "H10 G10 G9 G8 H8 I8 I7 H7 G7").split()
B12 = ("B12 C12 C11 C10 B10 B9 C9 D9 E9 E10 F10 G10 G9 H9 I9 I10 I11 I12 J12 K12 L12 L11 "
       "K11 K10 L10 L9 L8 K8 J8 I8 I7 H7 G7").split()


def step(square, d):
    dc, dr = MOVE[d]
    return chr(ord(square[0]) + dc) + str(int(square[1:]) + dr)


def follow(text):
    """'L2:WWN...' -> list of squares"""
    start, moves = text.split(":")
    path = [start]
    for d in moves:
        path.append(step(path[-1], d))
    return path


def check(path):
    assert len(path) <= 33 and len(set(path)) == len(path)
    assert GRID[path[-1]] == "S" and all(GRID[s] not in "TPS" for s in path[:-1])
    assert all(b in [step(a, d) for d in MOVE] for a, b in zip(path, path[1:]))


def race(*paths):
    """presents per runner. First to a house takes all, same step shares."""
    when = [{s: t for t, s in enumerate(p)} for p in paths]
    got = [0.0] * len(paths)
    for house, n in LOOT.items():
        times = [w.get(house, 99) for w in when]
        first = min(times)
        if first < 99:
            for i, t in enumerate(times):
                if t == first:
                    got[i] += n / times.count(first)
    return got


def search(width=2000, steps=32):
    """beam search for the richest route on an empty map"""
    far = {s: min(abs(ord(s[0]) - ord(h[0])) + abs(int(s[1:]) - int(h[1:])) for h in GRID if GRID[h] == "S")
           for s in GRID}
    beam = [(LOOT.get(s, 0), (s,)) for s in GRID if GRID[s] not in "TPS"]
    best = (0, ())
    for t in range(1, steps + 1):
        nxt = {}
        for loot, path in beam:
            for d in MOVE:
                s = step(path[-1], d)
                if GRID.get(s, "T") in "TP" or s in path or far[s] > steps - t:
                    continue
                if GRID[s] == "S":
                    best = max(best, (loot, path + (s,)))
                    continue
                new = (loot + LOOT.get(s, 0), path + (s,))
                key = (s, frozenset(path))
                nxt[key] = new
        beam = sorted(nxt.values(), reverse=True)[:width]
    return best


if __name__ == "__main__":
    with open(Path(__file__).parent / "Day_25_present_raid.json") as f:
        winner = follow(json.load(f)["winning_route"])
    routes = {"I1": I1, "B12": B12, "winner (L2)": winner}
    print("houses", len(LOOT), " presents", sum(LOOT.values()))
    for name, p in routes.items():
        check(p)
        print(f"{name:12s} {len(p) - 1} steps, {race(p)[0]:.0f} presents on an empty map")
    loot, path = search()
    print(f"beam search on an empty map: {loot} presents from {path[0]}")

    print("\ntwo at a time")
    for a, b in combinations(routes, 2):
        x, y = race(routes[a], routes[b])
        both = [s for s in routes[a] if s in routes[b] and s in LOOT]
        print(f"  {a} {x:.1f} - {y:.1f} {b}   ({len(both)} houses on both routes)")
    print("all three:", ", ".join(f"{n} {x:.1f}" for n, x in zip(routes, race(*routes.values()))))

    late = I1[1:]
    print(f"\nsame route, one square behind: {race(I1, I1)[0]:.0f} each if both start together,"
          f" {race(I1, late)[0]:.0f} - {race(I1, late)[1]:.0f} if the rival starts on my second square")

    print("\nhouses I share with the winning route: my step, their step")
    print("  " + ", ".join(f"{s} {I1.index(s)}/{winner.index(s)}" for s in I1 if s in winner and s in LOOT))
