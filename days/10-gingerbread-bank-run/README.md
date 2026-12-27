[All rounds](../../README.md) · [← Day 09](../09-reindeer-derby/README.md) · [Day 11 →](../11-cookie-jar/README.md)

# Day 10 · Gingerbread Bank Run

10 December 2026 · Coordination · **169 / 420    ·    59.1 pts**

## The game

Withdraw later for more interest. A hidden threshold between 30% and 70% of withdrawals triggers a collapse. Predict the day of collapse for a separate bonus.

## My strategy

I withdrew on day six. Each day I waited earned more interest, provided the bank survived. An archived forecast expected 44% out by day seven and a likely collapse on day eight.

## How the strategy works

The danger came from everyone else trying to get out one day before everyone else. If a lot of players expected trouble on day eight, day seven itself could become crowded enough to trigger the run. Day six put a day between my withdrawal and that rush.

The next day offered 20 more on a 200 payout. Even in a simplified comparison where a collapse pays nothing, waiting would be worthwhile if I could collect 220 more than ten times in eleven. The actual recovery rules and prediction bonus complicate that calculation. The key uncertainty was how quickly withdrawals would accumulate.

## What happened

In the earlier 423-entry snapshot, only 22.2% had planned to leave by day seven. The bank fell on day ten. I collected 200 plus a 20-point prediction bonus. Day nine paid 260 before any bonus.

> 200 paid + 20 prediction bonus = 220

## Looking back

I protected the deposit but left three interest payments available in that field. My records disagree on whether I guessed seven or eight for the collapse. I can assess the withdrawal without pretending to know that second input.

![Planned withdrawals · my day in orange](comparison.png)

## Code

[day10.py](day10.py) · `python days/10-gingerbread-bank-run/day10.py`

This averages over all 41 possible limits. Against the real room, day 8 pays most on average (225) with a worst payout of 120. Day 7 pays 220 in every case, so day 6 was one day too careful.

## Evidence

[withdrawals](Day_10_withdrawals.csv) · [Result ledger](../../data/rounds.csv) · [Source notes](../../data/README.md#season-files)

Screen confirms withdrawal day 6 and a 20-point guess bonus in the 423-entry snapshot. Exact panic setting and guess taken from the summary.

[All rounds](../../README.md) · [← Day 09](../09-reindeer-derby/README.md) · [Day 11 →](../11-cookie-jar/README.md)
