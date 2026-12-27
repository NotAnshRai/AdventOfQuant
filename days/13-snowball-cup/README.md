[All rounds](../../README.md) · [← Day 12](../12-north-pole-exchange/README.md) · [Day 14 →](../14-snow-fort-siege/README.md)

# Day 13 · Snowball Cup

13 December 2026 · Knockout risk · **310 / 389    ·    35.3 pts**

**B2 replaced Day 13   ·   35.3 → 96.3   (+61)**

## The game

Place ten tickets for and ten against teams in a 16-team knockout cup. Net backing changes team strength before the tournament is played once.

## My strategy

I backed Sleigh with six tickets, Wrapping with three and Candy with one. All ten opposing tickets went against Icicle.

## How the strategy works

Backing the strongest team looked obvious until I remembered that every extra supporter made it weaker. I needed a team strong enough to survive the crowd’s enthusiasm. With six tickets on Sleigh, each extra point it earned was worth six to me. Wrapping and Candy gave me two other ways to score.

On the other side I needed Icicle to go out cheaply. Concentrating all ten opposing tickets there meant one deep run could undo several good calls elsewhere. I also had to allow for the fact that other people betting against Icicle could strengthen the very team I wanted eliminated.

## What happened

Sleigh earned three points per ticket and Wrapping one. Candy and Icicle earned zero. That accounts for 6 × 3 + 3 × 1 = 21. My largest positive position worked, but I had no exposure to Mailroom’s 15 points.

> Sleigh’s reported strength fell from 17 to 11.2

## Looking back

A late switch moved three tickets from Cookie to Wrapping. Cookie earned three per ticket. Holding the draw fixed, that change cost six points. It tells me what happened in one bracket, without measuring the odds before the draw.

## Code

[day13.py](day13.py) · `python days/13-snowball-cup/day13.py`

This plays the cup 400,000 times with the final strengths. The late switch cost about 0.5 points on average, far less than the six it cost in this bracket. Ten tickets on Titans had the best average of the options I tried, with much bigger swings.

## Evidence

[bracket](Day_13_bracket.csv) · [Result ledger](../../data/rounds.csv) · [Source notes](../../data/README.md#season-files)

Reported in season summary. No independent receipt check.

[All rounds](../../README.md) · [← Day 12](../12-north-pole-exchange/README.md) · [Day 14 →](../14-snow-fort-siege/README.md)
