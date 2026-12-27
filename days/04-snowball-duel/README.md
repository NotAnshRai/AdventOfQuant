[All rounds](../../README.md) · [← Day 03](../03-stocking-stakes/README.md) · [Day 05 →](../05-order-book/README.md)

# Day 04 · Snowball Duel

4 December 2026 · Optimal timing · **1 / 522    ·    99.8 pts**

## The game

One throw each. Step x hits with probability x/100. The earlier throw goes first and a hit ends the duel. On a miss the rival still gets a shot. Equal steps have zero expected edge.

## My strategy

I chose 63. One reconstructed forecast preferred 67, so I went back to see which opponents could make those four steps matter.

## How the strategy works

The four extra steps from 63 to 67 bought four percentage points of accuracy. What did they cost? Against a player at 80, both choices shoot first and waiting adds 0.072 to expected payoff. Against someone at 65, waiting hands them the first shot. A hit ends the duel before I can use that extra accuracy.

That trade gave me a way to assess the choice afterwards. One rival at 65 offsets the gain from waiting against about eleven rivals at 80. I needed to know how many people I would pass in those four steps. A good estimate of the average step could miss that group entirely.

## What happened

Against step 65 my expected payoff was +0.3895 at 63 and −0.4155 at 67. Differences at 64–66 accounted for 77.3% of the change in the margin between those choices. I shared first. In the replay, 67 placed 333rd. The result page showed 51.71. The later calendar shows 99.8, the share of rivals beaten with ties at half.

> Against 65, the swing from 67 to 63 is 0.3895 + 0.4155 = 0.805

## Looking back

Step 41 finished just 0.00119 behind 63 in mean payoff. Moving a single rival from 64 to 62 made 41 best. I can explain why 63 worked, but I cannot recover which forecast settled the original choice.

![Historical comparison](../../figures/duel_swing.png)

[Research paper](../../paper/Ansh_Rai_ISTC_Research.pdf) · [Derivations](../../paper/METHODS.md) · [Python replay](../../paper/reproduce.py)

## Code

[day04.py](day04.py) · `python days/04-snowball-duel/day04.py`

A short version of the full study. It puts any step into the real room in place of 63 and gives the place.

## Evidence

[steps](Day_04_steps.csv) · [Full replay](../../paper/results/duel_replay.csv) · [Result ledger](../../data/rounds.csv) · [Source notes](../../data/README.md#season-files)

Original result page 51.71. Final calendar 99.8.

[All rounds](../../README.md) · [← Day 03](../03-stocking-stakes/README.md) · [Day 05 →](../05-order-book/README.md)
