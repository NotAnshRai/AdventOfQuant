[All rounds](../../README.md) · [← Day 11](../11-cookie-jar/README.md) · [Day 13 →](../13-snowball-cup/README.md)

# Day 12 · North Pole Exchange

12 December 2026 · Exchange routes · **44 / 389    ·    88.1 pts**

## The game

Send 100 Candy around closed currency routes. Each trade gets worse with traffic. Two routes can carry different names and still suffer the same congestion.

## My strategy

I sent 70 Candy through CTBC and 30 through CTBSC. The letters stand for Candy, Tinsel, Bells and Sugar.

## How the strategy works

My first route took Candy to Tinsel, then Bells, then straight home. The second gave me a way out through Sugar if the direct Bells-to-Candy exchange got crowded. Keeping 70 on the shorter route let me use the direct rate while putting 30 on that alternative exit.

Both routes still used Candy to Tinsel and Tinsel to Bells. Another candidate sent 20 through Sugar at the start instead. That would have protected the first trade while leaving the direct exit exposed. The useful question was which exchange I expected everyone else to use.

## What happened

My routes returned 101.891 Candy. The shorter loop attracted 35.3% of the field’s starting capital. An archived model put about 53% on it. I had more to gain from keeping the direct exit than that forecast suggested.

> 70 × 1.0202 + 30 × 1.0159 = 101.891

## Looking back

At frozen rates, committing all 100 to CTBC would yield 102.02, only 0.129 more. Changing the allocation can itself change rates. That small gap is why I’d recompute congestion before claiming the simpler route would have beaten mine.

![Net gain per 100 Candy at the final rates, with my 70 / 30 split in orange](comparison.png)

## Code

[day12.py](day12.py) · `python days/12-north-pole-exchange/day12.py`

This recomputes the crowding. Sending all 100 through CTBC returns 102.016, against 101.889 for my split. My extra 30 barely moves the rate, so the simpler route was better.

## Evidence

[loops](Day_12_loops.csv) · [Result ledger](../../data/rounds.csv) · [Source notes](../../data/README.md#season-files)

Earlier snapshot 392 entries.

[All rounds](../../README.md) · [← Day 11](../11-cookie-jar/README.md) · [Day 13 →](../13-snowball-cup/README.md)
