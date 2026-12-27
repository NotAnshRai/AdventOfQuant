[All rounds](../../README.md) · [← Day 13](../13-snowball-cup/README.md) · [Day 15 →](../15-snowman-contest/README.md)

# Day 14 · Snow Fort Siege

14 December 2026 · Weighted allocation · **8 / 382    ·    96.3 pts**

## The game

Allocate 100 soldiers across forts worth one through ten. Extra soldiers cost a fee. Each player faces every other allocation. A strong defence can still cost more than the wins it adds.

## My strategy

I hired 11 extra soldiers and sent 2, 4, 4, 4, 3, 3, 26, 30, 33 and 2 to the ten forts. I left the most valuable fort almost undefended. Forts seven through nine absorbed 89 of 111 soldiers.

## How the strategy works

Fort ten was worth the most, which made it the easiest place to imagine an expensive fight. Leaving two soldiers there freed enough to contest three valuable forts together. Against an opponent who spread evenly, a win by one at fort eight paid just as much as a win by twenty.

Winning seven, eight and nine earned 24. I still needed four points for an outright majority of the 55 available. One cheap win at fort four could do that. The small garrisons had a job, and hiring eleven more soldiers only made sense if they tipped enough close battles to cover the fee.

## What happened

The winner placed 25, 31 and 32 on those same forts. The field averages were 19.2, 22.2 and 24.6. My concentration put me above each average and left 22 soldiers for the remaining forts.

> 89 / 111 = 80.2% of soldiers on 43.6% of fort value

## Looking back

Those three forts were worth only 24 of 55 points. Small wins elsewhere still mattered. I’d compare the marginal wins from the last 11 soldiers with the hiring fee. A 54-hire plan in the archive was developed after close.

![Troops by fort](comparison.png)

## Code

[day14.py](day14.py) · `python days/14-snow-fort-siege/day14.py`

The full field was never published, so this uses four kinds of simulated room, with army sizes drawn from the published hiring bands. In all of them the last 11 soldiers win back less than their 2.75 fee. The real winner hired three.

## Evidence

[forts](Day_14_forts.csv) · [soldiers hired](Day_14_soldiers_hired.csv) · [Result ledger](../../data/rounds.csv) · [Source notes](../../data/README.md#season-files)

Some source summaries reflect a different population.

[All rounds](../../README.md) · [← Day 13](../13-snowball-cup/README.md) · [Day 15 →](../15-snowman-contest/README.md)
