"""Day 8, Gift Rush. Reprice every pair of piles with my own two shares moved."""
import csv
from itertools import combinations_with_replacement
from pathlib import Path

PLAYERS = 461
GUESS = 95


def load():
    with open(Path(__file__).parent / "Day_08_piles.csv") as f:
        rows = list(csv.DictReader(f))
    return {r["pile"]: int(r["shares"]) for r in rows}, {r["pile"]: int(r["canes"]) for r in rows}


def haul(pair, others, size, sack_players):
    """canes from two shares, given everyone else's shares"""
    n = dict(others)
    for p in pair:
        n[p] += 1
    if "S" in pair:
        sack_players += 1
    size = dict(size)
    share = sack_players / PLAYERS
    size["S"] = 10000 if share <= 0.10 else 4500 if share <= 0.20 else 1500
    if n["T"] >= max(v for k, v in n.items() if k != "T"):
        size["T"] = 0                                    # the tower topples
    canes = sum(size[p] / n[p] for p in pair)
    quiet = sorted(n[p] for p in "ABCDEFG")[1]
    if all(p in "ABCDEFG" and n[p] <= quiet for p in pair):
        canes += 25
    return canes + max(0, 20 - abs(GUESS - sack_players) // 5)


if __name__ == "__main__":
    shares, size = load()
    others = dict(shares)
    others["A"] -= 1
    others["D"] -= 1
    # My bonus of 15 with a guess of 95 means 66 to 70 people were in the Sack
    # (78 shares, some of them doubled). 68 is the middle of that range.
    in_sack = 68
    pairs = {p: haul(p, others, size, in_sack) for p in combinations_with_replacement("ABCDEFGST", 2)}
    ranked = sorted(pairs, key=pairs.get, reverse=True)
    print("A + D:", round(pairs["A", "D"], 1), " place among the 45 pairs:", ranked.index(("A", "D")) + 1)
    for p in ranked[:8]:
        print("  ", "+".join(p), round(pairs[p], 1))

    print("\nWhat if the crowd that avoided the Sack had not gone to D?")
    for moved in (0, 20, 40, 60):
        o = dict(others)
        o["D"] -= moved
        o["S"] += moved
        a = haul(("A", "D"), o, size, in_sack + moved)
        b = haul(("A", "S"), o, size, in_sack + moved)
        print(f"  {moved:2d} shares from D to the Sack: A+D {a:5.1f}, A+S {b:5.1f}")
