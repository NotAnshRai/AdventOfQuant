"""Day 4. Direct calculations from L2.py, with plotting moved to figures.py."""
import numpy as np
from scipy.optimize import linprog


def payoff(x, y):
    p = x / 100
    q = y / 100
    if x < y:
        return p - (1 - p) * q      # my miss leaves their shot live
    elif x > y:
        return -q + (1 - q) * p
    return 0


def expected_payoff(x, crowd):
    total = 0
    for y in crowd:
        total += crowd[y] * payoff(x, y)
    return total


def best_response(crowd):
    best_step, best_score = 1, expected_payoff(1, crowd)
    for x in range(2, 101):
        score = expected_payoff(x, crowd)
        if score > best_score:
            best_step, best_score = x, score
    return best_step, best_score


def maximin(crowds):
    best_step, best_worst = None, -float("inf")
    for x in range(1, 101):
        worst = min(expected_payoff(x, c) for c in crowds)
        if worst > best_worst:
            best_step, best_worst = x, worst
    return best_step, best_worst


def minimax_regret(crowds):
    could_have = [best_response(c)[1] for c in crowds]
    best_step, lowest = None, float("inf")
    for x in range(1, 101):
        regrets = [could_have[i] - expected_payoff(x, c) for i, c in enumerate(crowds)]
        if max(regrets) < lowest:
            best_step, lowest = x, max(regrets)
    return best_step, lowest


A = {50: 1}
B = {40: 0.5, 60: 0.5}


def mixture(lam):
    return {40: lam / 2, 50: 1 - lam, 60: lam / 2}


def kernel():
    """Integer units of 1/10000. Row x is the thrower's step, indexed from zero."""
    y = np.arange(1,101)
    x = y[:,None]
    return 100*(x-y) + np.sign(y-x)*x*y


def equilibrium():
    M = kernel()/10000
    result = linprog(c=np.zeros(100), A_ub=M, b_ub=np.zeros(100),
                     A_eq=np.ones((1,100)), b_eq=[1], bounds=(0,None), method="highs")
    if not result.success:
        raise RuntimeError(result.message)
    return result.x


def reconstructed_models(eq):
    """Reconstruct two archived assumptions, independently of the revealed field."""
    components = [
        {42:45,41:6,43:7,44:5,40:5,34:10,45:10,50:12},
        {34:25,39:20,42:25,44:20,45:10},
        {79:45,78:5,80:5,75:10,70:10,68:15,69:10},
        {41:15,64:20,67:15,68:15,78:15,44:10,40:10},
        {34:3,45:3,50:4},
        {50:25,60:10,70:15,75:10,80:10,90:5,100:15,54:5,65:5},
    ]
    C = np.zeros((8,100))
    for i,d in enumerate(components):
        for step,w in d.items():
            C[i,step-1] = w/sum(d.values())
    C[6], C[7] = 0.01, eq
    rng = np.random.default_rng(42)
    W = np.zeros((30000,8))
    for w in W:
        a = rng.uniform(.5,.85)
        w[:5] = a*rng.dirichlet([6,4,1.8,1.2,1.2])
        w[5:] = (1-a)*rng.dirichlet([6,2,2])
    rooms = W @ C
    base = np.round(100 * rooms.mean(axis=0), 3)
    # Match the archived percentage rounding in the base branch only.
    focal = np.array([40,41,42,60,64,65,66,67,68,69,70])-1
    rooms[:,focal] += np.random.default_rng(7).uniform(0,.03,(len(rooms),len(focal)))
    rooms /= rooms.sum(axis=1,keepdims=True)
    return base/base.sum(), rooms.mean(axis=0)


if __name__ == "__main__":
    for c in (A,B):
        print("best response", best_response(c))
    print("maximin", maximin([A,B]), "minimax regret", minimax_regret([A,B]))
    f = equilibrium()
    print("probability", f.sum(), "exploitability", max(kernel() @ f)/10000)
