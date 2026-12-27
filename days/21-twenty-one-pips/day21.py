"""Day 21, Twenty-One Pips. Find every die that beats both popular ones."""
import csv
from pathlib import Path

FAVOURITES = [(0, 0, 2, 6, 6, 7), (0, 1, 1, 6, 6, 7)]
MINE = (1, 1, 1, 5, 6, 7)


def all_dice(total=21, faces=6, low=0):
    if faces == 1:
        return [(total,)] if total >= low else []
    return [(a,) + rest for a in range(low, total // faces + 1)
            for rest in all_dice(total - a, faces - 1, a)]


def compare(a, b):
    """winning and losing face pairs"""
    win = sum(x > y for x in a for y in b)
    lose = sum(x < y for x in a for y in b)
    return win, lose


def match(a, b):
    w, l = compare(a, b)
    return 1.0 if w > l else 0.5 if w == l else 0.0


def load():
    with open(Path(__file__).parent / "Day_21_dice.csv") as f:
        rows = list(csv.reader(f))[1:]
    return {tuple(map(int, r[0].split())): (int(r[1]), float(r[2])) for r in rows}


def average(die, room):
    return sum(n * match(die, d) for d, n in room.items()) / sum(room.values())


def rank(die, dice, room):
    """1 plus the dice that do strictly better, so equal dice share a rank"""
    mine = average(die, room)
    return 1 + sum(average(d, room) > mine for d in dice)


if __name__ == "__main__":
    dice = all_dice()
    print(len(dice), "different dice")
    for f in FAVOURITES:
        print("mine against", *f, "-> {}-{}".format(*compare(MINE, f)))

    both = [d for d in dice if all(match(d, f) == 1 for f in FAVOURITES)]
    print(f"\n{len(both)} dice beat both favourites. Win rate against a room of all {len(dice)}:")
    flat = {d: 1 for d in dice}
    for d in sorted(both, key=lambda d: -average(d, flat))[:8]:
        print("  ", *d, f"{average(d, flat):.1%}", "<- mine" if d == MINE else "")

    known = {d: n for d, (n, _) in load().items()}
    print(f"\nagainst the {sum(known.values())} dice that were published")
    ranked = sorted(dice, key=lambda d: -average(d, known))
    for d in ranked[:5]:
        print("  ", *d, f"{average(d, known):.1%}")
    print("   mine:", f"{average(MINE, known):.1%}, rank {rank(MINE, dice, known)} of {len(dice)}")
