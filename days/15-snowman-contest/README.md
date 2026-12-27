[All rounds](../../README.md) · [← Day 14](../14-snow-fort-siege/README.md) · [Day 16 →](../16-ice-quarry/README.md)

# Day 15 · Snowman Contest

15 December 2026 · Stopping rule · **298 / 376    ·    35.4 pts**

**B3 replaced Day 15   ·   35.4 → 94.7   (+59.3)**

## The game

Roll a ten-sided die until the target is reached. Each roll adds height except a one, which destroys the snowman. The tallest survivor among three wins.

## My strategy

I chose 17 as the height at which to stop rolling. The obvious alternative was to stay in longer and aim closer to 30.

## How the strategy works

Every extra roll had a one-in-ten chance of wiping out the whole attempt. Surviving three more rolls had probability 0.9 cubed, about 73%. Stopping at 17 let me collect wins when both rivals pushed their luck and collapsed.

The weakness shows up when just one rival survives. If they aimed for 29 and reached it, a snowman that stopped on first reaching 17 could be at most 26. Even the largest possible final roll couldn’t close that gap. Safety only helped in rooms where a short survivor could actually win.

## What happened

The archived target sweep puts 17 at a 28.09% win rate and 29 at 30.65%. The 11–20 group averaged 27.24%, behind the 21–30 group at 30.19%. My cautious target left too little height.

> The sweep gives 29 an edge of 2.56 percentage points over 17

## Looking back

The sweep puts 46 just above 29, while one summary calls 29 best. They differ by less than 0.01 percentage point in the sweep. The defensible result is the penalty for stopping at 17. I wouldn’t claim a precise optimum from those records.

![Win rates by stopping band · my band in orange](comparison.png)

## Code

[day15.py](day15.py) · `python days/15-snowman-contest/day15.py`

This works out every height exactly, estimates the rivals from the published bands and lands within 0.2 points of the published curve on average. On the published curve, 24 targets between 26 and 60 are within 0.25 points of the best.

## Evidence

[targets](Day_15_targets.csv) · [win rate by target](Day_15_win_rate_by_target.csv) · [Result ledger](../../data/rounds.csv) · [Source notes](../../data/README.md#season-files)

Reported in season summary. No independent receipt check.

[All rounds](../../README.md) · [← Day 14](../14-snow-fort-siege/README.md) · [Day 16 →](../16-ice-quarry/README.md)
