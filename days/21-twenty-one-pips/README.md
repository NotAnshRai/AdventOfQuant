[All rounds](../../README.md) · [← Day 20](../20-frozen-chessboard/README.md) · [Day 22 →](../22-reindeer-auction/README.md)

# Day 21 · Twenty-One Pips

21 December 2026 · Nontransitive dice · **21 / 319    ·    86.2 pts**

## The game

Distribute 21 pips over six faces. Compare every face to every opposing face. More winning comparisons wins the match. Equal face values score neither side a win. A tied match counts half.

## My strategy

I submitted 1, 1, 1, 5, 6, 7. I expected at least 100 people to choose one of two popular suggestions and wanted a die that beat both.

## My reasoning

I kept seeing 0, 0, 2, 6, 6, 7 and 0, 1, 1, 6, 6, 7 as plausible answers. Copying one meant drawing against every copy. I went looking for a die that could beat both. I could afford ugly losses to individual faces because the tournament counted the result of each match.

Three ones gave me six wins against the first die’s two zeros. Against the second die they collected three wins and six ties. That left 18 pips for 5, 6 and 7. I needed those high faces to do just enough to win each match. Winning by one comparison counted as much as winning by ten.

## What happened

Against 0, 1, 1, 6, 6, 7 I won 14–13. Against 0, 0, 2, 6, 6, 7 I won 17–16. Equal faces went to neither die. Both predictions about the individual matches held up.

> 40 + 27 = 67 targets among 318 rivals

## Looking back

Only 40 and 27 people chose the two targets. I overestimated their combined count by at least 33. The published table covers 128 of 319 players. Those two narrow wins explain part of the result, and the rest depends on the other dice.

## Code

[day21.py](day21.py) · `python days/21-twenty-one-pips/day21.py`

This lists all 331 dice. 94 of them beat both favourites. Against the published entries mine ties for 7th, and 0 1 3 3 7 7 is the best.

## Evidence

[dice](Day_21_dice.csv) · [Matchup table](../../paper/results/dice_matchups.csv) · [Result ledger](../../data/rounds.csv) · [Source notes](../../data/README.md#season-files)

Submitted order 765111 is equivalent. Published counts are partial.

[All rounds](../../README.md) · [← Day 20](../20-frozen-chessboard/README.md) · [Day 22 →](../22-reindeer-auction/README.md)
