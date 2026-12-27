"""Day 5, Order Book. Are the crates I actually trade worse than the ones I look at?

One market per round: matched orders trade at the midpoint, then Santa buys and sells
random amounts from what is left. The rivals here are simulated around the published
average quotes, so the profits are not the real ones.
"""
import numpy as np

ELVES = 60
MINE = {1: (17.5, 10), 2: (2.0, 10), 3: (1.5, 10)}      # dice seen: (offset, size)
AVERAGE = {1: (10.0, 5), 2: (3.1, 9), 3: (2.5, 9)}      # Day_05_average_quotes.csv


def make_rivals(rng):
    book = []
    for _ in range(ELVES - 1):
        plan = {}
        for k, (off, size) in AVERAGE.items():
            o = np.clip(round(2 * rng.gamma(4, off / 4)) / 2, 0.5, 20)
            plan[k] = (o, int(np.clip(rng.normal(size, 2), 0, 10)))
        book.append(plan)
    return book


def one_round(plans, rng):
    """returns crate value, my dice, my estimate, and my trades as (side, price)"""
    dice = rng.integers(1, 9, 6)
    value = dice.sum()
    bids, asks = [], []                      # price, random tie break, elf
    for e, plan in enumerate(plans):
        k = rng.integers(1, 4)
        base = rng.choice(dice, k, replace=False).sum() + 4.5 * (6 - k)
        if e == 0:
            my_k, my_base = k, base
        off, size = plan[k]
        for _ in range(size):
            bids.append((base - off, rng.random(), e))
            asks.append((base + off, rng.random(), e))
    bids.sort(reverse=True)
    asks.sort()
    trades, m = [], 0
    while m < min(len(bids), len(asks)) and bids[m][0] >= asks[m][0]:
        mid = (bids[m][0] + asks[m][0]) / 2
        if bids[m][2] == 0:
            trades.append(("buy", mid))
        if asks[m][2] == 0:
            trades.append(("sell", mid))
        m += 1
    buy, sell = rng.integers(0, 3 * ELVES + 1, 2)
    trades += [("sell", p) for p, _, e in asks[m:m + buy] if e == 0]
    trades += [("buy", p) for p, _, e in bids[m:m + sell] if e == 0]
    return value, my_k, my_base, trades


def my_side(side, value, base, price):
    """how far the value beat my estimate, and my profit, both from my side of the trade"""
    s = 1 if side == "buy" else -1
    return s * (value - base), s * (value - price)


def run(mine, rounds=2000, seed=5):
    rng = np.random.default_rng(seed)
    plans = [mine] + make_rivals(rng)
    seen = {k: 0 for k in (1, 2, 3)}
    fills = {k: [] for k in (1, 2, 3)}       # (surprise against me, profit) per unit
    for _ in range(rounds):
        value, k, base, trades = one_round(plans, rng)
        seen[k] += 1
        for side, price in trades:
            fills[k].append(my_side(side, value, base, price))
    return seen, fills


if __name__ == "__main__":
    print("profit g gives 100 * 2^-g:", round(100 * 2 ** -((5.66 - 5.63) / (5.66 - 5.01)), 1))
    tight = {1: (4.0, 10), 2: (2.0, 10), 3: (1.5, 10)}
    for name, mine in [("what I entered", MINE), ("4 away with one die", tight)]:
        seen, fills = run(mine)
        # value vs my side: a cheap crate hurts when I bought, an expensive one when I sold
        print(f"\n{name}")
        print("dice  units a round  value vs my side  profit a unit  profit a round")
        for k in (1, 2, 3):
            f = np.array(fills[k]).reshape(-1, 2)
            if not len(f):
                print(f"{k:4d}  {0:13.2f}  no trades")
                continue
            a, b = f.mean(0)
            print(f"{k:4d}  {len(f) / seen[k]:13.2f}  {a:+16.2f}  {b:+13.2f}  {f[:, 1].sum() / seen[k]:+14.2f}")
