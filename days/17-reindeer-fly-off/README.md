[All rounds](../../README.md) · [← Day 16](../16-ice-quarry/README.md) · [Day 18 →](../18-christmas-market/README.md)

# Day 17 · Reindeer Fly-Off

17 December 2026 · Conditional policy · **173 / 346    ·    48.0 pts**

## The game

Fly twice under a hidden fog ceiling. Extra height helps until a flight gets lost. Before the second flight each of three players learns only their relative position in the first.

## My strategy

My late choice was 42 / 3 / 12 / 42. I opened at 42, then flew at 3, 12 or 42 depending on whether I came lowest, middle or highest. Earlier candidates included 53 / 9 / 1 / 46 and 57 / 9 / 1 / 46.

## How the strategy works

Opening at 42 gave up some altitude relative to 57 and reduced the chance of flying into the fog. The second choice depended on rank. If I came last, both rivals had chosen at least 42, allowing for ties. A flight at three was a bet that their aggression might leave me as the survivor.

If I came first, repeating 42 could preserve the advantage if both rivals stayed low. That was the fragile branch. The rivals could change course too, and I had learned their relative heights without seeing the ceiling. The alternative opening at 57 would also change how often each branch ran.

## What happened

I scored 1.51. The winner used 56 / 11 / 12 / 14 and scored 1.89. The two plans matched after a middle finish. After a high finish I stayed at 42 while the winner dropped to 14.

> After finishing highest, my second height exceeded the winner’s by 28

## Looking back

Finishing highest tells me about my rivals’ heights. It gives much less direct information about the hidden fog. I regret the late change, but measuring its cost requires replaying both complete policies against identical fog and rival draws.

## Code

[day17.py](day17.py) · `python days/17-reindeer-fly-off/day17.py`

This runs four plans, including mine and the winner’s, under the same fog against the same rivals. Opening at 42 costs about 0.2 points on the first flight, before the second height matters. The rivals’ second heights are guesses, so only the first-flight gap is solid.

## Evidence

[first heights](Day_17_first_heights.csv) · [strategies](Day_17_strategies.csv) · [Result ledger](../../data/rounds.csv) · [Source notes](../../data/README.md#season-files)

Reported in season summary. No independent receipt check.

[All rounds](../../README.md) · [← Day 16](../16-ice-quarry/README.md) · [Day 18 →](../18-christmas-market/README.md)
