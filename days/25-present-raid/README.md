[All rounds](../../README.md) · [← Day 24](../24-gift-wall/README.md) · [Bonus 1 →](../../bonus/B1-the-maximum-game/README.md)

# Day 25 · Present Raid

25 December 2026 · Route planning · **46 / 278    ·    73.8 pts**

## The game

Race two opponents through 78 houses. Finish at the shed within 32 moves. The first arrival takes each house’s presents. Two routes can collide far from their starting squares.

## My strategy

I started at I1. The main alternative started at B12. Both routes had to leave enough moves to get back to the shed.

## How the strategy works

The earlier route comparison favoured B12 unless enough people copied it. I1 offered a different opening. A route could look excellent on an empty map and be nearly worthless if a rival followed the same path one move ahead of me. That made the first few houses especially important.

Imagine two routes that both visit one valuable house. The route reaching it on move three can collect everything before the other arrives on move four. I’d accept a smaller prize nearby if it let me reach the next contested house first and still make it back to the shed.

## What happened

I averaged 62.46 presents per race, above the 57.91 median and 2.69 behind the leader. The published start counts show 16 at I1, including me, and 15 at B12. Switching starts alone offered no obvious escape from congestion.

> 65.15 − 62.46 = 2.69 presents per race behind the best

## Looking back

An archived candidate route continues from I1, but the receipt does not verify every move. I’d compare arrival times at each contested house. The number sharing my starting square cannot tell me how long their routes overlapped mine.

## What the route data can tell me

Of 277 valid routes, 233 used all 32 steps. They averaged 57.63. The 35 using 28–31 averaged 56.65. Longer routes may also have been designed by more careful players, so this comparison cannot isolate the value of the extra step.

## Code

[day25.py](day25.py) · `python days/25-present-raid/day25.py`

This races whole routes, using the archived candidate path for mine. The winning route starts at L2, in my corner. It takes L2 and K2 before I arrive and ties me at J2, which costs me 10 of my 84 presents. A rival one square ahead on my own route would leave me 5.

## Evidence

[present raid](Day_25_present_raid.json) · [Result ledger](../../data/rounds.csv) · [Source notes](../../data/README.md#season-files)

Result confirms 62.46. Candidate path beyond I1 remains tentative.

[All rounds](../../README.md) · [← Day 24](../24-gift-wall/README.md) · [Bonus 1 →](../../bonus/B1-the-maximum-game/README.md)
