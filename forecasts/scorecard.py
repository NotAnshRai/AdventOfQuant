"""How good were my crowd forecasts?

I saved each crowd model before its round closed. On 27 December I drew 500 rooms from
every saved model. This puts them next to the real room and asks two things.
1. Did the real share of each option land inside the range that held 80% of my rooms?
2. Could I have fixed the ranges at the time, using only the games already played?

python forecasts/scorecard.py          prints the tables and writes scorecard.csv
python forecasts/scorecard.py --plot   also redraws the chart (needs matplotlib)
python forecasts/scorecard.py 20       same test with numbers grouped in twenties instead of tens
"""
import csv
import gzip
import json
import sys
from fractions import Fraction
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent

# day: (name, real room, option column, count column, how many neighbouring numbers to group)
GAMES = {
    4: ("Snowball Duel", "04-*/Day_04_steps.csv", "step", "players", 10),
    6: ("Commodity Exchange", "06-*/Day_06_shares.csv", "asset", "field_percent", 1),
    8: ("Gift Rush", "08-*/Day_08_piles.csv", "pile", "shares", 1),
    10: ("Bank Run", "10-*/Day_10_withdrawals.csv", "day", "planned", 2),
    11: ("Cookie Jar", "11-*/Day_11_guesses.csv", "guess", "digitized_count", 5),
    12: ("Exchange routes", "12-*/Day_12_loops.csv", "route", "share_pct", 1),
    17: ("Fly-Off", "17-*/Day_17_first_heights.csv", "first height", "players", 10),
    19: ("Late Arrivals", "19-*/Day_19_arrivals.csv", "arrival", "players", 10),
    22: ("Auction", "22-*/Day_22_bids.csv", "bid", "players", 10),
    25: ("Present Raid", "25-*/Day_25_present_raid.json", None, None, "corner"),
}


def corner(square):
    """A1 is the north-west corner of the 12 by 12 map"""
    return ("N" if int(square[1:]) <= 6 else "S") + ("W" if square[0] < "G" else "E")


def group(options, size):
    """one group number per option. Leftover numbers join the last group."""
    if size == "corner":
        names = ["NW", "NE", "SW", "SE"]
        return names, np.array([names.index(corner(x)) for x in options])
    if size == 1:
        return options, np.arange(len(options))
    last = len(options) // size - 1
    g = np.minimum(np.arange(len(options)) // size, last)
    ends = [np.flatnonzero(g == i) for i in range(last + 1)]
    return [f"{options[e[0]]}-{options[e[-1]]}" for e in ends], g


def load(day, band=10):
    """names, my 500 rooms and the real room, all as percent of the room"""
    _, file, key, value, size = GAMES[day]
    if size not in (1, "corner"):
        size = size * band // 10
    with gzip.open(HERE / f"rooms/day{day:02d}.csv.gz", "rt") as f:
        rows = list(csv.reader(f))
    options, rooms = rows[0], np.array(rows[1:], float)
    path = next((ROOT / "days").glob(file))
    if path.suffix == ".json":
        real = json.loads(path.read_text())["starts"]
    else:
        with open(path) as f:
            real = {r[key]: float(r[value]) for r in csv.DictReader(f)}
    assert set(real) <= set(options)
    real = np.array([real.get(x, 0) for x in options], float)

    names, g = group(options, size)
    rooms = np.stack([rooms[:, g == i].sum(1) for i in range(len(names))], 1)
    real = np.array([real[g == i].sum() for i in range(len(names))])
    return names, 100 * rooms / rooms.sum(1, keepdims=True), 100 * real / real.sum()


def my_range(rooms, level=80):
    """the middle `level` percent of my simulated rooms"""
    return np.percentile(rooms, [50 - level / 2, 50 + level / 2], axis=0)


def inside(low, high, real):
    return (low <= real) & (real <= high)


def wrong_place(a, b):
    """share of the room that would have to move to turn one crowd into the other"""
    return np.abs(a - b).sum(-1) / 2


def miss(forecast, real):
    """size of a miss. Shares near 50% swing more than shares near 0, so divide by that."""
    f = np.clip(forecast, 1, 99)
    return np.abs(real - forecast) / np.sqrt(f * (100 - f))


def learn(past):
    """smallest miss size that would have covered 80% of options in earlier games, each game equal"""
    for k in np.sort(np.concatenate(past)):
        # exact fractions: as floats, 4/5 can come out as 0.7999999 and skip the right k
        if sum(Fraction(int((m <= k).sum()), len(m)) for m in past) >= len(past) * Fraction(4, 5):
            return k


def fixed_range(forecast, k):
    f = np.clip(forecast, 1, 99)
    half = k * np.sqrt(f * (100 - f))
    return np.maximum(forecast - half, 0), np.minimum(forecast + half, 100)


def range_score(low, high, real):
    """width plus a penalty of 10 per point missed. Lower is better, so a wide range isn't free."""
    return np.mean(high - low + 10 * np.maximum(low - real, 0) + 10 * np.maximum(real - high, 0))


def scorecard(band=10):
    games = {d: load(d, band) for d in GAMES}
    rows, misses = [], []
    for day, (names, rooms, real) in games.items():
        forecast = rooms.mean(0)
        low, high = my_range(rooms)
        row = dict(day=day, game=GAMES[day][0], options=len(real), inside=int(inside(low, high, real).sum()),
                   wrong_place=wrong_place(forecast, real), expected=wrong_place(rooms, forecast).mean(),
                   even_guess=wrong_place(np.full(len(real), 100 / len(real)), real),
                   width=np.mean(high - low), score=range_score(low, high, real))
        if len(misses) >= 3:            # only games that were already over
            low, high = fixed_range(forecast, learn(misses))
            row.update(k=learn(misses), inside_fixed=int(inside(low, high, real).sum()),
                       width_fixed=np.mean(high - low), score_fixed=range_score(low, high, real))
        misses.append(miss(forecast, real))
        rows.append(row)
    return games, rows


def if_i_was_right(games, tries=20000, seed=1):
    """Pretend one of my own rooms was the real one in every game. How many options land inside then?"""
    rng = np.random.default_rng(seed)
    total = np.zeros(tries)
    for names, rooms, real in games.values():
        low, high = my_range(rooms)
        total += inside(low, high, rooms).sum(1)[rng.integers(0, len(rooms), tries)]
    return total


def plot(games, rows):
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    ink, teal, rust, grey, grid = "#172f41", "#006c66", "#b44b2d", "#586b7a", "#d7e0e4"
    fig, (a, b) = plt.subplots(1, 2, figsize=(10.2, 3.6), gridspec_kw=dict(width_ratios=[1, 1.75], wspace=.24))
    levels = [50, 60, 70, 80, 90, 95]
    hit = [100 * np.mean(np.concatenate([inside(*my_range(r, q), y) for _, r, y in games.values()])) for q in levels]
    a.plot([45, 100], [45, 100], color=grey, ls="--", lw=1.3)
    a.annotate("if my ranges were right", (76, 84), ha="right", color=grey, fontsize=9)
    a.plot(levels, hit, color=rust, lw=2, marker="o", ms=6)
    a.annotate(f"{hit[3]:.0f}%", (80, hit[3]), xytext=(4, -14), textcoords="offset points", color=rust, weight="bold")
    a.set(xlim=(45, 100), ylim=(25, 100), xticks=levels[:-1], xlabel="Nominal coverage (%)")
    a.set_title("Real shares inside my range (%)", loc="left", fontsize=10, color=ink)
    x = np.arange(len(rows))
    before = np.array([100 * r["inside"] / r["options"] for r in rows])
    after = np.array([100 * r["inside_fixed"] / r["options"] if "k" in r else np.nan for r in rows])
    b.axhline(80, color=grey, ls="--", lw=1.3)
    b.bar(x - .2, before, .36, color=rust, label="Redrawn range")
    b.bar(x + .2, after, .36, color=teal, label="Range learned from earlier games")
    b.set(xticks=x, xticklabels=[r["day"] for r in rows], ylim=(0, 122), yticks=range(0, 101, 20), xlabel="Day")
    b.set_title("Options inside the 80% range, by game (%)", loc="left", fontsize=10, color=ink)
    b.legend(loc="upper left", frameon=False, ncol=2, fontsize=9)
    for ax in (a, b):
        ax.grid(axis="y", color=grid, lw=.65)
        ax.set_axisbelow(True)
        ax.spines[["top", "left", "right"]].set_visible(False)
        ax.spines["bottom"].set_color(grid)
        ax.tick_params(length=0, pad=5, labelsize=9)
    fig.savefig(ROOT / "figures/forecast_scorecard.png", dpi=230, bbox_inches="tight", pad_inches=.065)


if __name__ == "__main__":
    band = next((int(x) for x in sys.argv[1:] if x.isdigit()), 10)
    games, rows = scorecard(band)
    n, hits = sum(r["options"] for r in rows), sum(r["inside"] for r in rows)
    print("day  game                inside 80% range   wrong place   my rooms expected   even guess")
    for r in rows:
        print(f"{r['day']:3d}  {r['game']:18s} {r['inside']:4d} of {r['options']:2d} {r['inside'] / r['options']:6.0%}"
              f"{r['wrong_place']:13.1f}%{r['expected']:18.1f}%{r['even_guess']:13.1f}%")
    print(f"\nall ten games: {hits} of {n} inside = {hits / n:.0%}. Right forecasts would give about 80%.")
    print(f"average crowd error {np.mean([r['wrong_place'] for r in rows]):.1f}%, my rooms expected {np.mean([r['expected'] for r in rows]):.1f}%")

    right = if_i_was_right(games)
    print(f"if my rooms were right I would expect {right.mean():.1f} of {n}, and {hits} or fewer in {(right <= hits).sum()} of {len(right):,} tries")

    above = sum(int((y > my_range(s)[1]).sum()) for _, s, y in games.values())
    print(f"misses: {above} real shares above my range, {n - hits - above} below")
    said = np.concatenate([s.mean(0) for _, s, _ in games.values()])
    got = np.concatenate([y for _, _, y in games.values()])
    even = np.concatenate([np.full(len(y), 100 / len(y)) for _, _, y in games.values()])
    for text, pick in (("options I rated below a quarter of an even share", said < even / 4),
                       ("options I rated above 1.5 times an even share", said > 1.5 * even)):
        print(f"{text}: {pick.sum()}, said {said[pick].mean():.1f}% on average, got {got[pick].mean():.1f}%")

    later = [r for r in rows if "k" in r]
    m = sum(r["options"] for r in later)
    print("\nrange learned only from games already played")
    for r in later:
        print(f"{r['day']:3d}  {r['inside']:2d} -> {r['inside_fixed']:2d} of {r['options']:2d}   width {r['width']:4.1f} -> {r['width_fixed']:4.1f}"
              f"   range score {r['score']:4.1f} -> {r['score_fixed']:4.1f}")
    old, new = (sum(r[c] for r in later) for c in ("inside", "inside_fixed"))
    print(f"together {old} -> {new} of {m} = {old / m:.0%} -> {new / m:.0%},"
          f" width {np.mean([r['width'] for r in later]):.1f} -> {np.mean([r['width_fixed'] for r in later]):.1f},"
          f" range score {np.mean([r['score'] for r in later]):.1f} -> {np.mean([r['score_fixed'] for r in later]):.1f}")

    if band == 10:
        with open(HERE / "scorecard.csv", "w", newline="") as f:
            w = csv.DictWriter(f, fieldnames=list(rows[-1]), lineterminator="\n")
            w.writeheader()
            w.writerows({k: round(v, 3) if isinstance(v, float) else v for k, v in r.items()} for r in rows)
        if "--plot" in sys.argv:
            plot(games, rows)
