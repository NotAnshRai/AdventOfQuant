"""Day 1, Nine Elevenths. How many steps down did the room actually think?"""
ROOM_MEAN = 21.715      # published, before rounding (data/season_totals.csv)
PLAYERS = 634
K = 9 / 11


def target(mean):
    return K * mean


def error(guess, mean=ROOM_MEAN):
    return abs(guess - target(mean))


def implied_mean(guess):
    # what I must believe about the room if I think my guess is the target
    return guess / K


def level_k(steps, start=50.0):
    # level 0 picks 50 on average, every level after that multiplies by 9/11
    path = [start]
    for _ in range(steps):
        path.append(K * path[-1])
    return path


if __name__ == "__main__":
    print(f"target {target(ROOM_MEAN):.3f}")
    print("\nguess    error   room mean it assumes")
    for g in [19.815, 19, 21, 22, 17.767, 0]:
        print(f"{g:6.3f}  {error(g):6.3f}   {implied_mean(g):6.2f}")

    print("\nlevel  guess   error")
    for k, g in enumerate(level_k(8)):
        print(f"{k:5d}  {g:5.2f}  {error(g):6.2f}")

    # one person can barely move the target in a room this big
    push = K * (100 - 0) / PLAYERS
    print(f"\nswitching one pick from 0 to 100 moves the target by {push:.3f}")
