[All rounds](../../README.md) · [← Day 17](../17-reindeer-fly-off/README.md) · [Day 19 →](../19-late-arrivals/README.md)

# Day 18 · Christmas Market

18 December 2026 · Spatial competition · **236 / 317    ·    37.0 pts**

**B5 replaced Day 18   ·   37 → 100   (+63)**

## The game

Pick cocoa, cookies or delivery. For a stall, choose a location from 1 to 100. Nearest stalls capture demand, and a parade can triple footfall in one segment.

## My strategy

I opened a cookie stall at 94. The possible parade would triple demand at positions 61–80, well to my left.

## How the strategy works

A stall near the edge has a useful feature. If nobody opens farther out, I only need to beat the closest seller on my left to serve the whole stretch to the right. That made 94 a bet on having the corner to myself. The parade gave other sellers a reason to concentrate farther left.

The distance to the nearest seller mattered more than the total number of cookie stalls. With a rival at 82 the boundary is 88. Move that rival to 90 and the boundary jumps to 92. Those four positions disappear from my side even though the stall count stays exactly the same. Company on 94 itself is worse, because everyone there splits the same customers.

## What happened

My stall earned 13.2 coins. The median was 25 and the best took 142.5. The corner was full. Four other sellers stood on 94, with stalls at 93 and 96 on either side. That left two positions of demand. The 36 coins at 94 were split five ways, and the 36 at 95 six ways with the stall at 96.

> 36 / 5 + 36 / 6 = 13.2 coins

## Looking back

I replayed the lane with my own stall moved. Alone on 94 I would have made 54, more than twice the median. One neighbour on the square cuts that to 30, and four cut it to 13.2. Cocoa at 49 or 51 would have made 120. The parade changes none of these numbers. The spot was fine and the crowd on it was the problem, so I’d estimate how many others want a corner before I price it.

## Code

[day18.py](day18.py) · `python days/18-christmas-market/day18.py`

This replays the whole lane from the result chart and gives back 13.2 coins and 236th place. It then thins out the crowd on 94 one seller at a time and prices my stall at every other position.

## Evidence

[stalls](Day_18_stalls.csv) · [Field summary](../../data/season_totals.csv) · [Result ledger](../../data/rounds.csv) · [Source notes](../../data/README.md#season-files)

Reported in season summary. No independent receipt check.

[All rounds](../../README.md) · [← Day 17](../17-reindeer-fly-off/README.md) · [Day 19 →](../19-late-arrivals/README.md)
