[All rounds](../../README.md) · [← Day 08](../08-gift-rush/README.md) · [Day 10 →](../10-gingerbread-bank-run/README.md)

# Day 09 · Reindeer Derby

9 December 2026 · Pool pricing · **107 / 430    ·    81.3 pts**

## The game

Split 100 chips across five runners with known win probabilities. Winning chips share the pool. Entering early gives up to 5% extra weight.

## My strategy

At 21:03 I put 35, 25, 19, 10 and 11 chips on the five runners. My early multiplier was 1.049.

## How the strategy works

I looked at each runner’s chance of winning relative to its share of the weighted pool. A runner with a 25% chance and 25% of the chips offered roughly the same expected return per chip as one with 10% of each. Simply picking the fastest runner gave me no obvious edge.

The early board looked close to those proportions. Matching them approximately gave me a claim on the pool whichever runner won. Waiting might reveal a bargain, but late chips carried less weight. A small apparent bargain could disappear before I could use it.

## What happened

The archive records 72 players on the same split. Timing could separate otherwise identical entries. My reported profit was 4.92. The final calendar credits 81.3 points, superseding an earlier 75.4 display.

> 100 chips × 1.049 = 104.9 weighted chips

## Looking back

The final return per weighted chip ranged only from roughly 0.97 to 1.01. A concentrated bet on the underpriced runner did better. I would need evidence that I could identify that runner early enough to retain the multiplier.

## Code

[day09.py](day09.py) · `python days/09-reindeer-derby/day09.py`

This gives the expected profit of any split on the final board. Moving my 10 chips from Cupid to Comet would have made about 5.3 instead of 4.9.

## Evidence

[board](Day_09_board.csv) · [timing](Day_09_timing.csv) · [Result ledger](../../data/rounds.csv) · [Source notes](../../data/README.md#season-files)

Earlier report 432 entrants and 75.4. Later calendar 81.3.

[All rounds](../../README.md) · [← Day 08](../08-gift-rush/README.md) · [Day 10 →](../10-gingerbread-bank-run/README.md)
