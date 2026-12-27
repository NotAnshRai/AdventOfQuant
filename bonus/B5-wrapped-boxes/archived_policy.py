def carry(t, old, new):
    # what a past bid would be now if it follows a rule (offset, scale)
    if t < 3:
        return t
    return max(0, (t - old[0] + 0.5) * new[1] / old[1] - 0.5 + new[0])


def pick(guess, rate, give, pi, cap):
    # guess: (their bid, blur, weight, canes if we win)
    # rate: what a coin costs us, give: what a coin they spend is worth to us
    best = -1e9
    for b in [1] + [int(g[0] + g[1] + 1) for g in guess]:
        b = min(b, cap)
        win = got = pay = 0
        for x, h, w, v in guess:
            p = w * min(1, max(0, (b - x - 0.5) / h / 2 + 0.5))
            win += p
            got += p * (v - rate * b)
            pay += (w - p) * x
        got += give * pay
        if got + pi * win > best + 1e-9:
            best = got + pi * win
            out = (b, win, got, pay)
    return out


def strategy(peek, coins, bids, opened):
    n = len(bids)
    left = 100 - n
    if n == 0:
        return 44
    avg = (5050 - sum(opened)) / (100 - len(opened))

    # replay the game: each bid next to the numbers it may follow
    c = theirs = 2525
    hid = 0
    us = ema = mean = last = 25
    blind = []
    peeked = []
    for i in range(n + 1):
        # their coins a round, all coins a round, nothing, our last bid, our usual bid, their whole coins a round
        now = ((0, theirs / (100 - i)), (0, (c + theirs) / (100 - i)), (0, 1), (us, 1), (ema, 1), (0, max(1, theirs // (100 - i))))
        if i == n:
            break
        us, t = bids[i]
        ema += 0.066 * (us - ema)
        if hid:
            peeked = [(t, now, (mean, last))] + peeked
            mean += 0.111 * (us - mean)
            last = us
        else:
            blind = [(t, now)] + blind
        c -= us * (us > t)
        hid = t > us
        theirs -= t * hid
    if left == 1 or theirs < 1:
        return max(1, theirs + 1)
    cap = min(coins, theirs + 1)
    value = peek or avg

    # which of these have their blind bids followed best?
    seen = (1 - 0.945 ** (len(blind) - 1)) / 0.055
    miss, k = min([(sum([0.945 ** i * abs(carry(blind[i + 1][0], blind[i + 1][1][j], blind[i][1][j]) - blind[i][0]) for i in range(len(blind) - 1)]) + 0.224 * seen * (j > 0), j) for j in (0, 2, 3, 4)])
    miss = miss / seen if seen else 2.458

    # or is it one exact rule: floor(offset + rate * scale)?
    top = 1
    mine = [(1.263 * now[0][1], 3.102, 0.216, value)]
    for j in (0, 2, 1, 3, 5):
        lo = -1e9
        hi = 1e9
        fit = 0
        for t, old in blind[:16]:
            a, q = old[j]
            lo = max(lo, (t - a) / q)
            hi = min(hi, (t - a + 1) / q)
            if lo > hi - 1e-9:
                break
            fit += 1
            if fit > top:
                top = fit
                rule = (j, lo, hi)
    if top > 1:
        j, lo, hi = rule
        if top >= 5:
            miss = 0
            k = j % 5
        a, q = now[j]
        lo = max(0, int(a + lo * q + 1e-9))
        hi = min(theirs, max(lo, math.ceil(a + hi * q - 1e-9) - 1))
        mine += [(x, 0.5, 0.096 * top ** 2.694 / (hi - lo + 1), value) for x in range(lo, hi + 1)]
    blur = max(0.5, 1.201 + 0.522 * miss)

    # guesses for a blind bid
    w = 1
    for t, old in blind[:4]:
        mine += [(min(theirs, carry(t, old[k], now[k])), blur, w, value)]
        w *= 0.945
    price = sum([g[0] * g[2] for g in mine]) / sum([g[2] for g in mine])

    # guesses for a bid made after peeking: does it step just over our usual (0) or last (1) blind bid?
    hit, f = max([(sum([0 < g[0] - g[2][i] < 8.805 for g in peeked]), i) for i in (0, 1)])
    raw = [(r * price, 1.742, 0.224) for r in (0, 0.997, 2.492, 3.738, 5.233)]
    w = 1
    for t, old, was in peeked[:10]:
        a = t - was[f]
        if hit > 0.235 * (len(peeked) + 2) and 0 < a < 8.805:
            raw += [((mean, last)[f] + a, 1.351, w)]
        else:
            raw += [(carry(t, old[k], now[k]), 1.742, w)]
        w *= 0.882
    # a higher bid means a better box
    total = sum([g[2] for g in raw])
    them = []
    a = 0
    for y, h, w in sorted(raw):
        them += [(min(theirs, y), h, w / total, avg * (2 * a + w) / total)]
        a += w

    # what is a coin worth? play the rest of the game forward: our coins should last exactly to the end
    lam = 3.781 * avg / now[1][1] / (1 + math.exp((coins / (coins + theirs) - 0.306) / 0.324))
    step = lam * 0.199
    cost = price + blur + 1
    pi = 0
    for i in range(6):
        c = coins
        d = theirs
        for s in range(4 if i < 5 else 1):
            # q: their price level by then, r: canes a coin of today, u: worth of a coin they pay
            q = ((d + k * c) / (1 - s / 4) / left / now[k][1]) ** (k < 2)
            r = lam * q
            u = (k < 2) * 0.351 * r * c / d
            p = min(1, max(0, 1 - (r * cost + u * price - pi) / 2 / avg))
            b, win, got, pay = pick(them, r, u, pi, cap)
            a = 1.01 - p + win
            pi = 0.421 * max(0, (p * (avg * (2 - p) - r * cost) + (1 - p) * u * price - got) / max(0.15, a))
            q *= left / 4 / a
            c -= q * ((win + 0.01) * p * cost + (1 - p) * win * b)
            d = max(1, d - q * (1 - p) * ((win + 0.01) * price + pay))
            if c < 0:
                break
        lam += step if c < 0 else -step
        step *= 0.642
    b = pick(them if hid else mine, r, u, pi, cap)[0]
    low = min([g[1] for g in bids]) > 8
    if seen > 1.5 and miss > (11.761 if low else 13.046):
        # too unpredictable to outguess
        q = now[1][1] / 50.5
        if low:
            # it never gives a box away either: trade at fair prices only
            b = (15.865 + 0.528 * peek if peek else 55.229) * q
        elif peek:
            # lean towards a fair price
            b += 0.83 * ((4.253 + 0.639 * peek) * q - b)
    return max(1, min(cap, int(b)))
