"""Day 22, Reindeer Auction. The two mistakes behind 83, one small and one big.

The full study is in the paper folder (auction.py, reproduce.py). This is the short version.
"""
import csv
from pathlib import Path


def load():
    with open(Path(__file__).parent / "Day_22_bids.csv") as f:
        return {int(r["bid"]): int(r["players"]) for r in csv.DictReader(f)}


def total(bid, room):
    """carrots won minus paid, over everyone in `room`"""
    return sum(n * ((100 if bid > b else 50 if bid == b else 0) - bid) for b, n in room.items())


def replay(new, rivals):
    """my mean net, place and points if I bid `new`"""
    m = sum(rivals.values())
    mine = total(new, rivals)
    ahead = level = 0
    room = dict(rivals)
    room[new] += 1
    for b, n in rivals.items():
        if n:
            theirs = total(b, room) - (50 - b)        # they don't play themselves
            ahead += n * (theirs > mine)
            level += n * (theirs == mine)
    u = (ahead + level / 2) / m
    return mine / m, 1 + ahead, 30 + 70 * (1 - u) / (1 + 2 * u)


def needed(m):
    """fewest rivals on b or b+1 that make one more carrot pay: strictly more than 2% of m"""
    return m // 50 + 1


if __name__ == "__main__":
    rivals = load()
    rivals[83] -= 1
    m = sum(rivals.values())
    print("rivals", m, " bids of 82 or 83:", rivals[82] + rivals[83])
    print(" bid    net  place  points")
    for b in (83, 82, 84, 60, 40, 24, 11, 5):
        net, place, pts = replay(b, rivals)
        print(f"{b:4d}  {net:5.2f}  {place:5d}  {pts:6.1f}")

    # small mistake: one carrot more than 82 pays only if enough people sit on 82 and 83
    print(f"\n82 -> 83 needs {needed(m)} rivals on 82 or 83")
    # big mistake: 59 carrots more than 24 has to beat 59% more of the room
    between = sum(rivals[b] for b in range(25, 83)) + (rivals[24] + rivals[83]) / 2
    print(f"24 -> 83 needs more than 59% of the room in between. It had {between / m:.1%}")
    print(f"bids from 10 to 29: {sum(rivals[b] for b in range(10, 30))} rivals")
