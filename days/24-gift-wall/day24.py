"""Day 24, Gift Wall. Turn a guess for each gift's price into the best set of bids."""
import json
from pathlib import Path

COINS = 100
VALUE = {g: 5 * g for g in range(1, 21)}
MINE = {4: 6, 7: 17, 8: 20, 9: 21, 15: 36}


def result(bids, won):
    paid = sum(bids[g] for g in won)
    return COINS - paid + sum(VALUE[g] for g in won)


def slot_price(bids_on_gift, copies=30):
    """the 30th highest bid, 0 if there are copies left over"""
    top = sorted(bids_on_gift, reverse=True)
    return top[copies - 1] if len(top) >= copies else 0


def best_bids(price):
    """price[g] = bid that wins gift g for sure. Plain knapsack over the 100 coins."""
    best = [(0, ())] * (COINS + 1)
    for g, p in price.items():
        for c in range(COINS, p - 1, -1):
            gain, picked = best[c - p]
            best[c] = max(best[c], (gain + VALUE[g] - p, picked + (g,)))
    gain, picked = best[COINS]
    return COINS + gain, {g: price[g] for g in picked}


def load():
    with open(Path(__file__).parent / "Day_24_gift_wall.json") as f:
        ans = json.load(f)["best possible answer"]
    return ans["final coins"], {int(g): b for g, b in ans["bids by gift"].items()}


if __name__ == "__main__":
    print("mine, with gift 4 lost:", result(MINE, [7, 8, 9, 15]))
    print("if gift 4 had cleared:", result(MINE, MINE))
    top, bids = load()
    print("the site's best answer:", result(bids, bids), "published", top, bids)

    # Prices I can pin down: the five bids in the best answer won, so they are enough.
    # My own four winning bids were enough too, maybe more than enough.
    known = {**{g: MINE[g] for g in (7, 8, 9, 15)}, **bids}
    print("\ncoins of profit per coin bid, on the nine gifts with a known winning bid")
    for g in sorted(known, key=lambda g: -(VALUE[g] - known[g]) / known[g]):
        print(f"  gift {g:2d}: bid {known[g]:2d} for {VALUE[g]:3d}, {(VALUE[g] - known[g]) / known[g]:.2f}"
              + ("  mine" if g in MINE else ""))
    print("best mix of those nine:", *best_bids(known))

    # what the forecast has to get right: price every gift k coins too low and count what clears
    print("\nif I plan with prices that are off by k coins")
    for k in (0, 1, 2, 4):
        safe = {g: p + k for g, p in known.items()}
        print(f"  bid {k} more than needed: {best_bids(safe)[0]} coins")
    print("  bid 1 less than needed: every bid loses, 100 coins")
