"""Day 3, Stocking Stakes. Exact result of my plan over every pair of tags."""
import numpy as np

TAGS = np.arange(101)
SIGN = np.sign(TAGS[:, None] - TAGS[None, :])     # row beats column
CHECK, BET1, BET4 = 0, 1, 4                       # opener
FOLD, CALL1, CALLANY = 0, 1, 4                    # responder, biggest bet called


def plan(ends, actions):
    """ends = last tag of each range, actions = what to do in it"""
    out, lo = np.empty(101, int), 0
    for e, a in zip(ends, actions):
        out[lo:e + 1] = a
        lo = e + 1
    return out


def opener_net(opener, responder):
    """candy canes won by the opener for every (opener tag, responder tag)"""
    bet = opener[:, None]
    called = responder[None, :] >= bet
    # a check goes to a showdown for the ante, a fold hands over the ante
    return np.where(bet == 0, SIGN, np.where(called, (1 + bet) * SIGN, 1))


def match(a, b):
    """net canes for player a after both seats, all 10,201 deals each"""
    return opener_net(a[0], b[1]).sum() - opener_net(b[0], a[1]).sum()


def best_reply(me):
    """the plan that takes the most from me, tag by tag"""
    opener, responder = me
    as_opener = np.array([opener_net(np.full(101, b), responder).sum(1) for b in (0, 1, 4)])
    as_responder = np.array([-opener_net(opener, np.full(101, c)).sum(0) for c in (0, 1, 4)])
    acts = np.array([0, 1, 4])
    return acts[as_opener.argmax(0)], acts[as_responder.argmax(0)]


MINE = (plan([5, 12, 70, 90, 100], [BET4, BET1, CHECK, BET1, BET4]),
        plan([42, 71, 100], [FOLD, CALL1, CALLANY]))

RIVALS = {
    "never bluffs":     (plan([70, 90, 100], [CHECK, BET1, BET4]), plan([49, 74, 100], [FOLD, CALL1, CALLANY])),
    "bets big at 50+":  (plan([49, 100], [CHECK, BET4]), plan([49, 100], [FOLD, CALLANY])),
    "calls everything": (plan([60, 100], [CHECK, BET1]), plan([100], [CALLANY])),
    "folds a lot":      (plan([5, 79, 100], [BET4, CHECK, BET4]), plan([60, 90, 100], [FOLD, CALL1, CALLANY])),
    "bluffs too often": (plan([25, 74, 100], [BET4, CHECK, BET4]), plan([42, 71, 100], [FOLD, CALL1, CALLANY])),
    "always checks":    (plan([100], [CHECK]), plan([50, 100], [FOLD, CALLANY])),
}

if __name__ == "__main__":
    deals = 2 * 101 ** 2
    print("net canes per hand for my plan")
    for name, r in RIVALS.items():
        print(f"  {name:18s} {match(MINE, r) / deals:+.4f}")
    worst = best_reply(MINE)
    print(f"  best possible reply {match(MINE, worst) / deals:+.4f}")

    # one-step changes to my two calling cutoffs, against the player who bluffs too often
    print("\ncalling cutoffs against the player who bluffs too often")
    for a, b in [(42, 71), (38, 71), (42, 60), (30, 50)]:
        me = (MINE[0], plan([a, b, 100], [FOLD, CALL1, CALLANY]))
        print(f"  fold to {a}, call big from {b + 1}: {match(me, RIVALS['bluffs too often']) / deals:+.4f}")

    n = 539
    print(f"\nscore on the site: 100 * (437 + 20/2) / 537 = {100 * 447 / 537:.1f}")
    print(f"recorded matches {437 + 20 + 80} of {n}")
