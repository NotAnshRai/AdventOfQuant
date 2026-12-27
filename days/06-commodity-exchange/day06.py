"""Day 6, Commodity Exchange. How sure did I need to be about Toy?"""
from math import erf, sqrt

NAMES = ["Candy", "Reindeer", "Toy", "Snow", "Insurance"]      # Candy Bonds is "Bonds" in the data file
ROOM = [21.4, 6.1, 25.9, 20.6, 25.9]        # published share of all coins, percent
MINE = [53, 0, 42, 0, 5]


def multiples(share):
    candy, reindeer, toy, snow, insurance = share
    melted = snow > 20
    return [1.5,
            2 if reindeer > 40 else 1,
            3 if toy <= 25 else 0.5,
            0 if melted else 5,
            (2 if insurance > 15 else 4) if melted else 0]


def payout(split, share):
    return sum(c * m for c, m in zip(split, multiples(share)))


def chance_below(cutoff, mean, sd):
    return 0.5 * (1 + erf((cutoff - mean) / (sd * sqrt(2))))


if __name__ == "__main__":
    print("what happened:", payout(MINE, ROOM))
    for i, name in enumerate(NAMES):
        alone = [100 if j == i else 0 for j in range(5)]
        print(f"  all in {name:10s} {payout(alone, ROOM):6.1f}")

    fine = ROOM.copy()
    fine[2] = 24.9
    print(f"\nmy split with Toy at 24.9%: {payout(MINE, fine)}, at 25.9%: {payout(MINE, ROOM)}")

    # Toy pays 3 with probability p and 0.5 otherwise, Candy always pays 1.5
    p = (1.5 - 0.5) / (3 - 0.5)
    print(f"Toy beats Candy on average once p > {p:.0%}")
    print("\nforecast 22.5%. How the chance of staying under 25% falls with the forecast error")
    for sd in (1, 2, 3, 5, 8):
        q = chance_below(25, 22.5, sd)
        ev = 53 * 1.5 + 42 * (3 * q + 0.5 * (1 - q))
        print(f"  forecast error {sd} pp: p = {q:.2f}, Candy + Toy part worth {ev:6.1f}")
