[All rounds](../../README.md) · [← Day 10](../10-gingerbread-bank-run/README.md) · [Day 12 →](../12-north-pole-exchange/README.md)

# Day 11 · Cookie Jar

11 December 2026 · Shared prizes · **269 / 408    ·    28.6 pts**

**B1 replaced Day 11   ·   28.6 → 100   (+71.4)**

## The game

The jar size is the sum of ten dice. The highest eligible guess at or below the sum wins, and everyone on it splits the prize. A lower guess can win outright on more outcomes if its neighbours leave gaps.

## My strategy

I guessed 39, one above what turned out to be the most common answer.

## How the strategy works

At a jar size of 39, my guess beats everyone at 38. At 38, I get nothing. I was giving up the smaller jar for a chance to get ahead of the people who thought 38 was a good guess. That move is valuable only if relatively few people also take the extra step.

I also needed space above me. A guess at 40 cuts off my claim as soon as the jar reaches 40. So I should have looked in both directions, counting the people who would split a win with me and the sums on which 39 could still win. One forecast put 22% on 37–39, well below the eventual share.

## What happened

There were 38 people at 37, 56 at 38 and 46 at 39. That put 140 of 408 on just three numbers. I earned 475.8 cookies against a median of 700.5.

> 140 / 408 = 34.3% on guesses 37–39

## Looking back

The site valued an extra player at 25 at 3,436.7 cookies, above the best actual result of 2,862.6. Adding someone at 25 leaves my guess at 39 in place. Moving my entry removes it. I’d replay that switch before claiming the full difference as a missed gain.

![Estimated counts around my guess of 39](comparison.png)

## Code

[day11.py](day11.py) · `python days/11-cookie-jar/day11.py`

This makes the switch described above. Moving my own guess from 39 to 25 still earns about 3,437 cookies and takes first place, so the missed gain was real.

## Evidence

[guesses](Day_11_guesses.csv) · [Result ledger](../../data/rounds.csv) · [Source notes](../../data/README.md#season-files)

Latest result screen 269 of 408 before bonus. Older record 271 of 410.

[All rounds](../../README.md) · [← Day 10](../10-gingerbread-bank-run/README.md) · [Day 12 →](../12-north-pole-exchange/README.md)
