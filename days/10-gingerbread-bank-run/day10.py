"""Day 10, Gingerbread Bank Run. Which day was best before the hidden limit was known?"""
import csv
from pathlib import Path


def load():
    with open(Path(__file__).parent / "Day_10_withdrawals.csv") as f:
        return {int(r["day"]): int(r["planned"]) for r in csv.DictReader(f)}


def collapse_day(planned, limit):
    total, out = sum(planned.values()), 0
    for day in range(1, 25):
        out += planned[day]
        if 100 * out / total > limit:
            return day
    return 25


def paid(day, collapse):
    full = 100 + 20 * (day - 1)
    if day < collapse:
        return full
    return full / 2 if day == collapse else 0


def bonus(guess, collapse):
    return max(0, 50 - 10 * abs(guess - collapse))


def move_me(planned, day):
    new = dict(planned)
    new[6] -= 1
    new[day] += 1
    return new


if __name__ == "__main__":
    planned = load()
    limits = range(30, 71)                     # all equally likely
    days = [collapse_day(planned, x) for x in limits]
    print("collapse day over all 41 limits:", {d: days.count(d) for d in sorted(set(days))})
    print("limits that give the real collapse on day 10:", [x for x, d in zip(limits, days) if d == 10])

    print("\nday  on day-10 collapse  average over limits  worst")
    for d in range(4, 12):
        room = move_me(planned, d)
        got = [paid(d, collapse_day(room, x)) for x in limits]
        print(f"{d:3d}  {paid(d, 10):18.0f}  {sum(got) / 41:19.1f}  {min(got):5.0f}")

    print("\nbest collapse guess, averaged over limits")
    for g in range(6, 13):
        print(f"  {g:2d}: {sum(bonus(g, c) for c in days) / 41:.1f}")
