"""Day 20, Frozen Chessboard. Was there any square worth giving up the early bonus for?"""
import csv
from pathlib import Path

DIRS = [(a, b) for a in (-1, 0, 1) for b in (-1, 0, 1) if a or b]
EARLY = 1.5


def load(snapshot):
    """players per free square. Blocked squares are left out."""
    board = {}
    with open(Path(__file__).parent / "Day_20_board.csv") as f:
        for r in csv.DictReader(f):
            if r["snapshot_IST"] == snapshot:
                for c in "abcdefgh":
                    if r[c] != "X":
                        board[c + r["rank"]] = int(r[c])
    return board


def sight(square, board):
    """everything a queen sees before a blocked square or the edge"""
    seen = []
    for dc, dr in DIRS:
        c, r = ord(square[0]) + dc, int(square[1]) + dr
        while chr(c) + str(r) in board:
            seen.append(chr(c) + str(r))
            c, r = c + dc, r + dr
    return seen


def crowd(square, others):
    """my crowd if everyone else stands as in `others`"""
    return 3 * others[square] + sum(others[s] for s in sight(square, others))


def score(crowd, bonus):
    return 100 * bonus / max(crowd, 1)


if __name__ == "__main__":
    for snap in ("23:54:26", "midnight"):
        board = load(snap)
        others = dict(board)
        others["g6"] -= 1
        mine = crowd("g6", others)
        print(f"\n{snap}: {sum(board.values())} players")
        print(f"  G6: {others['g6']} others on it, {mine - 3 * others['g6']} in sight, crowd {mine},"
              f" score {score(mine, EARLY):.2f}")
        rest = {s: crowd(s, others) for s in others if s != "g6"}
        best = sorted(rest, key=rest.get)[:4]
        print("  quietest squares to move to, with no bonus:",
              ", ".join(f"{s.upper()} {rest[s]} ({score(rest[s], 1.0):.2f})" for s in best))
        print(f"  a move pays only if its crowd is under {mine / EARLY:.1f}")

    board = load("midnight")
    others = dict(board)
    others["g6"] -= 1
    joined = dict(others)
    print("\nhow much one more player on my square would have cost")
    for k in (0, 1, 2):
        joined["g6"] = others["g6"] + k
        c = crowd("g6", joined)
        print(f"  {k} more on G6: crowd {c}, score {score(c, EARLY):.2f}")
