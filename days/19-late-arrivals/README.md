[All rounds](../../README.md) · [← Day 18](../18-christmas-market/README.md) · [Day 20 →](../20-frozen-chessboard/README.md)

# Day 19 · Late Arrivals

19 December 2026 · Move order · **22 / 324    ·    87.4 pts**

## The game

Pick an arrival time from 1 to 100. Earlier gifts start better. Later players can take a gift from someone else. The winner finishes with the best of three.

## My strategy

I picked 20. The search in the notes passed through 11, 17 and 18 before reaching that choice.

## How the strategy works

Going first gave me the strongest sack and left two players with a chance to steal. Going last let me inspect their gifts, but my weaker sack put some of the best gifts beyond my reach. Twenty was an attempt to keep a decent range of gifts while arriving after the earliest group.

The distribution near the front made that compromise work. One model put 54% of the field at 20 or earlier. The eventual share was about 71%. That made 20 a relatively late arrival in many three-player groups, even though it was only a fifth of the way along the scale.

## What happened

I won 41.7% against a best of 42.3%. Six people chose 19 and three chose 20. The archived replay favoured 19, with 18 also scoring better than my entry.

> 41.7% versus 42.3% → 0.6 percentage points behind the best

## Looking back

A gap of 0.6 percentage points in win rate still left 21 entrants ahead. I’d keep the full table of arrival times alongside the shortlist. It shows whether a small change in the crowd could reorder a group of close choices.

![Players at the first 25 arrival times · my pick in orange](comparison.png)

## Code

[day19.py](day19.py) · `python days/19-late-arrivals/day19.py`

This simulates every arrival time against the real room and puts 17, 18 and 19 within 0.2 points of each other, all ahead of 20. Over ten runs 19 led seven times and 18 three, so I wouldn’t pick between them. In a version where a quarter of the earliest crowd comes ten later, 20 has the highest estimated win rate.

## Evidence

[arrivals](Day_19_arrivals.csv) · [Result ledger](../../data/rounds.csv) · [Source notes](../../data/README.md#season-files)

Reported in season summary. No independent receipt check.

[All rounds](../../README.md) · [← Day 18](../18-christmas-market/README.md) · [Day 20 →](../20-frozen-chessboard/README.md)
