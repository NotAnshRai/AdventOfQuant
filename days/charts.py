"""Redraws the Day 12, 15 and 16 charts. Needs matplotlib: python days/charts.py"""
import csv
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

HERE = Path(__file__).resolve().parent
INK, TEAL, RUST, SAND, GREY, GRID = "#172f41", "#00685f", "#b25c25", "#d69353", "#40576a", "#eef0f1"


def rows(name):
    with open(next(HERE.glob(name))) as f:
        return list(csv.DictReader(f))


def frame(title, ylabel):
    fig, ax = plt.subplots(figsize=(9, 3.3))
    ax.set_title(title, loc="left", fontsize=13, weight="bold", color=INK, pad=12)
    ax.set_ylabel(ylabel, color=GREY)
    ax.grid(axis="y", color=GRID)
    ax.set_axisbelow(True)
    ax.spines[:].set_visible(False)
    ax.tick_params(length=0, colors=GREY)
    return fig, ax


def save(fig, day):
    fig.savefig(next(HERE.glob(day)) / "comparison.png", dpi=150, bbox_inches="tight", pad_inches=.08)
    plt.close(fig)


def day12():
    loops = rows("12-*/Day_12_loops.csv")
    gain = [100 * (float(r["final"]) - 1) for r in loops]
    mine = [float(r["own_allocation_pct"]) for r in loops]
    fig, ax = frame("Net gain per 100 Candy at the final rates · my 70 / 30 split in orange", "Candy gained or lost")
    ax.bar(range(len(loops)), gain, .8, color=[RUST if m else TEAL for m in mine])
    ax.axhline(0, color=GREY, lw=.8)
    for i, m in enumerate(mine):
        if m:
            ax.text(i, gain[i] + .05, f"{m:.0f}", ha="center", color=RUST, weight="bold", fontsize=9)
    ax.set_xticks(range(len(loops)), [r["route"] for r in loops], fontsize=8.5)
    ax.set_ylim(-.75, 2.35)
    save(fig, "12-*")


def day15():
    bands = rows("15-*/Day_15_targets.csv")
    names = [f"{r['minimum']}–{r['maximum']}" if r["maximum"].isdigit() else r["minimum"] + "+" for r in bands]
    rate = [float(r["avg_win_rate_pct"]) for r in bands]
    fig, ax = frame("Win rates by stopping band · my band in orange", "Win rate (%)")
    ax.bar(names, rate, .8, color=[RUST if n == "11–20" else TEAL for n in names])
    save(fig, "15-*")


def day16():
    gems = [r for r in rows("16-*/Day_16_gems.csv") if r["Resource"].isdigit()]
    x = [int(r["Resource"]) for r in gems]
    fig, ax = frame("How many rivals dug each gem?", "Rivals")
    ax.bar([i - .2 for i in x], [float(r["Mean forecast scaled to 349 rivals"]) for r in gems], .38, color=TEAL, label="Forecast")
    ax.bar([i + .2 for i in x], [int(r["Actual 349 rivals"]) for r in gems], .38, color=SAND, label="Actual")
    ax.set_xticks(x)
    ax.set_xlabel("Gem", color=GREY)
    ax.legend(loc="upper left", frameon=False, ncol=2)
    ax.set_ylim(0, 275)
    save(fig, "16-*")


if __name__ == "__main__":
    day12()
    day15()
    day16()
