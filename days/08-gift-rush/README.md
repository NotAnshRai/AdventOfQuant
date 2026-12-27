[All rounds](../../README.md) · [← Day 07](../07-wobbly-coins/README.md) · [Day 09 →](../09-reindeer-derby/README.md)

# Day 08 · Gift Rush

8 December 2026 · Congestion · **213 / 460    ·    53.5 pts**

## The game

Choose two shares among nine pools. Each pool splits among its claimants. Two have crowd thresholds. Quiet piles and the Sack count prediction can add bonuses.

## My strategy

I chose A and D and predicted 95 for the Sack count. The alternative I considered kept A and took the Sack instead of D.

## How the strategy works

The Sack made me solve two problems at once. I had to estimate how many people would share it and judge whether one more group of entrants would push it past its threshold. D looked easier to price because its payout declined gradually. Keeping A meant I only had to decide where to put the second share.

The catch was that anyone else nervous about the Sack could make the same move. In one archived forecast D took about 10% of picks. It ended up taking about 15%. The crowd I was trying to avoid had another place to go.

## What happened

A paid 49 per share. D attracted 138 shares and paid 18.1. The Sack paid 57.7. My two picks and bonuses gave 82.1. The archived replay puts A plus the Sack at 121.7.

> Sack versus D at the displayed payouts → 57.7 − 18.1 = 39.6

## Looking back

I was careful about the visible cutoff on the Sack and less careful about the possibility that everyone avoiding that cutoff would choose D. The 39.6 gap is a retrospective comparison. I’d vary the two crowd sizes together.

![Shares claimed per pile · my picks in orange](comparison.png)

## Code

[day08.py](day08.py) · `python days/08-gift-rush/day08.py`

This reprices all 45 pairs with my own shares moved. A + D ranks 22nd. A + Sack comes to 121.0 once my extra share is counted, slightly under the archived 121.7. If 40 more shares had gone to the Sack, it would have crossed its limit and A + D would have been better.

## Evidence

[piles](Day_08_piles.csv) · [Result ledger](../../data/rounds.csv) · [Source notes](../../data/README.md#season-files)

Earlier capture had 461 entries.

[All rounds](../../README.md) · [← Day 07](../07-wobbly-coins/README.md) · [Day 09 →](../09-reindeer-derby/README.md)
