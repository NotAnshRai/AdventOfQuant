[All rounds](../../README.md) · [← Day 01](../01-nine-elevenths/README.md) · [Day 03 →](../03-stocking-stakes/README.md)

# Day 02 · Gift Delivery

2 December 2026 · Weighted allocation · **4 / 582    ·    79.3 pts**

## The game

Split 100 reindeer across seven continents. Whoever sends more to a continent earns its points. Equal forces score zero for both. The higher total wins the match.

## My strategy

I sent 72 to Asia, 21 to South America and five to Antarctica. Africa and North America got one each. I left Europe and Australia empty.

## My reasoning

I expected people to defend the big continents and neglect Antarctica. I could win Asia and still be level if I lost Africa and North America (21 = 13 + 8). Winning South America covered losses in Europe and Australia (5 = 3 + 2). That left the match at 26–26. Suddenly the least valuable continent could decide the match.

Take a hypothetical rival with four in Antarctica and 20 in South America. My five and 21 beat both by a single reindeer. With the other continents split as above, the fifth reindeer in Antarctica turns a draw into a 27–26 win. The two single reindeer were cheap insurance against anyone who left Africa or North America empty.

### A hypothetical 27–26 match

| Continent | Value | My reindeer | Rival | Points to me | Points to rival |
|---|---:|---:|---:|---:|---:|
| Antarctica | 1 | 5 | 4 | 1 | 0 |
| Australia | 2 | 0 | 4 | 0 | 2 |
| Europe | 3 | 0 | 5 | 0 | 3 |
| South America | 5 | 21 | 20 | 5 | 0 |
| North America | 8 | 1 | 9 | 0 | 8 |
| Africa | 13 | 1 | 13 | 0 | 13 |
| Asia | 21 | 72 | 45 | 21 | 0 |
| **Total** | **53** | **100** | **100** | **27** | **26** |

Moving one reindeer from Antarctica to Asia leaves Antarctica tied at four. Neither player earns its point, and I gain nothing from sending 73 to Asia. The match becomes a draw.

## What happened

I won 453 matches, drew 16 and lost 112. The median allocation to Antarctica was one reindeer. Five cleared that comfortably, although the median alone can’t tell me how often Antarctica decided a match.

> My split from Antarctica to Asia     5  /  0  /  0  /  21  /  1  /  1  /  72

## Looking back

The highest-scoring split moved one reindeer from South America to Asia. Against someone sending 20 to South America, that move would give up five points. Against 72 in Asia, it would gain 21. I’d count which of those changes actually flipped a match.

![Allocations by region value](comparison.png)

## Code

[day02.py](day02.py) · `python days/02-gift-delivery/day02.py`

I simulated a room from the published histogram. It gives my split an 81% win rate, close to the real 78%. The winner’s one-reindeer change helps in 1.06% of those matches and hurts in 0.92%, so it was close to a coin flip. Head to head, the winning split beats mine.

## Evidence

[average per region](Day_02_average_per_region.csv) · [bar heights](Day_02_bar_heights.csv) · [Result ledger](../../data/rounds.csv) · [Source notes](../../data/README.md#season-files)

Reported in season summary. No independent receipt check.

[All rounds](../../README.md) · [← Day 01](../01-nine-elevenths/README.md) · [Day 03 →](../03-stocking-stakes/README.md)
