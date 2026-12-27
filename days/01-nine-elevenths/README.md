[All rounds](../../README.md) · [Day 02 →](../02-gift-delivery/README.md)

# Day 01 · Nine elevenths

1 December 2026 · Beauty contest · **70 / 634    ·    97.5 pts**

## The game

Pick 0–100. The closer you land to nine elevenths of the room mean, the better. If the average were 30, the target would already be down to 24.55.

## My strategy

I entered 19.815 after considering 22 and 21.

## My reasoning

My instinct was to keep lowering my guess towards 19. If everyone picks 22, the target is 18. If everyone anticipates that and picks 18, it falls again to about 14.73. At zero, nobody can get closer by moving alone. That made zero my Nash equilibrium benchmark.

How many times would the room actually do that calculation? The higher answers I saw from AI models led me to consider 22 and then 21. I gave those suggestions some weight but still expected people to reason further down. I settled on 19.815. The decimal makes the choice look more precise than my judgement was.

## What happened

The target landed at 17.767. My error was 2.048, compared with 3.233 for 21 and 4.233 for 22 against that same target. Going lower helped.

> 19.815 × 11 / 9 → 24.218 implied mean

## Looking back

I came closer by going lower, but 19 itself would have been closer still. Working backwards from 19.815 gives an implied room average of 24.22. The actual average was 21.72. I can calculate that implied average today without claiming I forecast it to two decimal places then.

## Code

[day01.py](day01.py) · `python days/01-nine-elevenths/day01.py`

Four steps down from 50 gives 22.41, close to the real average. That doesn’t show how anyone actually reasoned. Going from 0 to 100 on one entry moves the target by only 0.13.

## Evidence

[picks](Day_01_picks.csv) · [Result ledger](../../data/rounds.csv) · [Source notes](../../data/README.md#season-files)

Season ledger. Early scoring can differ from later rank points.

[All rounds](../../README.md) · [Day 02 →](../02-gift-delivery/README.md)
