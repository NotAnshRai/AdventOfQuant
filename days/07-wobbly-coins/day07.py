"""Day 7, Wobbly Coins. Was a ninth flip worth $3.24?

score = 100 - 100 * (width + 10 * miss) - money paid for flips
"""
import numpy as np

GRID = np.linspace(0.0005, 0.9995, 1000)         # possible chances of heads
ENDS = np.arange(0, 101)                         # interval ends in whole percent


def posterior(heads, tails, prior):
    w = prior * GRID ** heads * (1 - GRID) ** tails
    return w / w.sum()


def table(w):
    """expected score of every interval [i, j] in percent, before flip costs"""
    lo = ENDS[:, None] / 100
    below = np.array([(w * np.clip(L - GRID, 0, None)).sum() for L in ENDS / 100])
    above = np.array([(w * np.clip(GRID - U, 0, None)).sum() for U in ENDS / 100])
    width = ENDS[None, :] / 100 - lo
    ev = 100 - 100 * (width + 10 * (below[:, None] + above[None, :]))
    return np.where(width > 0, ev, -np.inf)


def best(w):
    ev = table(w)
    i, j = np.unravel_index(ev.argmax(), ev.shape)
    return ev[i, j], i / 100, j / 100


PRIORS = {
    "anything goes": np.ones_like(GRID),
    "mostly near fair": GRID ** 2 * (1 - GRID) ** 2,
    "clearly bent": (np.abs(GRID - 0.5) > 0.12).astype(float),
}

if __name__ == "__main__":
    print("my score:", round(100 - 100 * 0.30 - 14.42, 2), "since 0.2935 was inside")
    lr = (0.3 / 0.7) ** 2 * (0.7 / 0.3) ** 6
    print(f"2 heads in 8: {lr:.1f} times likelier at 0.3 than at 0.7\n")
    for name, prior in PRIORS.items():
        w = posterior(2, 6, prior)
        now, L, U = best(w)
        mine = table(w)[15, 45]
        p_head = (w * GRID).sum()
        after_h = best(posterior(3, 6, prior))
        after_t = best(posterior(2, 7, prior))
        gain = p_head * after_h[0] + (1 - p_head) * after_t[0] - now
        print(name)
        print(f"  best interval {L:.2f}-{U:.2f} worth {now:.1f}, mine 0.15-0.45 worth {mine:.1f}")
        print(f"  a ninth flip adds {gain:.2f} on average and costs 3.24")
