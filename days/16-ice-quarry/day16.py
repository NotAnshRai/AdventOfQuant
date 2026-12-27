"""Day 16, Ice Quarry. My ten gems against the obvious ten."""
import csv
from pathlib import Path

MINE = [3, 4, 5, 6, 7, 8, 9, 17, 18, 19]
TOP = list(range(10, 20))


def load():
    with open(Path(__file__).parent / "Day_16_gems.csv") as f:
        rows = [r for r in csv.DictReader(f) if r["Resource"].isdigit()]
    forecast = {int(r["Resource"]): float(r["Mean forecast scaled to 349 rivals"]) for r in rows}
    actual = {int(r["Resource"]): int(r["Actual 349 rivals"]) for r in rows}
    return forecast, actual


def worth(gem, rivals):
    return 0.8 * gem / (rivals[gem] + 1)       # 20% goes to the thieves, +1 is me


def best_ten(rivals):
    return sorted(sorted(rivals, key=lambda g: -worth(g, rivals))[:10])


if __name__ == "__main__":
    forecast, actual = load()
    print("gem  forecast  actual   worth then   worth really")
    for g in forecast:
        mark = " <" if g in MINE else ""
        print(f"{g:3d}  {forecast[g]:8.0f}  {actual[g]:6d}   {worth(g, forecast):10.4f}   {worth(g, actual):12.4f}{mark}")

    print("\n                       with the forecast   with the real room")
    for name, s in [("entered", MINE), ("gems 10 to 19", TOP), ("best for the forecast", best_ten(forecast)),
                    ("best for the real room", best_ten(actual))]:
        a, b = (sum(worth(g, r) for g in s) for r in (forecast, actual))
        print(f"{name:22s} {a:17.3f}   {b:18.3f}   {s}")

    # tickets: 2 energy each, the pool was 38 sparkles over 1,663 tickets
    print(f"\n25 thief tickets instead: {25 * 38 / 1688:.3f}")
