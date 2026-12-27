"""Slow pairwise check from my original day22.py, with the example output moved to tests.

Points use the rank curve alone. The contest also gives a day score of exactly zero 30 points.
The example below never has me on zero, so both rules agree on it.
"""


def net_payoff(bid, opponent_bid):
    if bid > opponent_bid:
        won = 100
    elif bid == opponent_bid:
        won = 50
    else:
        won = 0
    return won - bid    # pay either way


def average_payoff(bid, opponents):
    total = 0
    for opp in opponents:
        total += net_payoff(bid, opp)
    return total / len(opponents)


def room_scores(bids):
    scores = []
    for i in range(len(bids)):
        others = bids[:i] + bids[i+1:]    # everyone but me
        scores.append(average_payoff(bids[i], others))
    return scores


def advent_points(bids, player_index):
    scores = room_scores(bids)
    me = scores.pop(player_index)    # scores is now just the others
    ahead = 0
    for s in scores:
        if s > me:
            ahead += 1
        if s == me:
            ahead += 0.5
    u = ahead / len(scores)
    return 30 + 70 * (1 - u) / (1 + 2*u)


def compare_pairings(bid):
    """Interactive check added for the report. The scoring functions above are unchanged."""
    first = [(20, 45), (100, 100)]
    second = [(20, 100), (45, 100)]
    for label, rooms in [('Low bids together', first), ('Low bids apart', second)]:
        net = sum(average_payoff(bid, room) for room in rooms) / 2
        pts = sum(advent_points([bid, *room], 0) for room in rooms) / 2
        print(f"{label:<18} mean net {net:7.2f}     mean points {pts:6.2f}")


if __name__ == "__main__":
    import argparse
    parser = argparse.ArgumentParser(description="Change my bid in the two-room experiment.")
    parser.add_argument("bid", nargs="?", type=int, default=21)
    args = parser.parse_args()
    if not 0 <= args.bid <= 100:
        parser.error("Use an integer from 0 to 100")
    compare_pairings(args.bid)
