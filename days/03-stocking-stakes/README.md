[All rounds](../../README.md) · [← Day 02](../02-gift-delivery/README.md) · [Day 04 →](../04-snowball-duel/README.md)

# Day 03 · Stocking Stakes

3 December 2026 · Bluffing · **96 / 540    ·    83.2 pts**

## The game

Both players ante one and receive a private tag. The opener can check or bet one or four. The responder folds or calls. The same opening bet can conceal a very low or a very high tag.

## My strategy

With a hidden tag from 0 to 100, I opened for four on 0–5 and 91–100, for one on 6–12 and 71–90, and checked the middle. Facing a bet, I folded through 42, called one through 71 and called either size above that.

## How the strategy works

A tag of 3 was almost worthless in a showdown. Betting four gave it a way to win the two antes if the other player folded. Using the same bet on a tag of 97 made it expensive for opponents to assume every large bet was a bluff.

With a middling tag I could win a showdown, but a big bet might chase away just the weaker hands and leave the stronger ones calling. That explains the check in the middle. As responder I demanded a better tag to risk four than to risk one. An opponent who bluffed too often would make that caution expensive.

## What happened

A four-unit bet could win through folds at the bottom or through calls at the top. The archive records 437 wins, 20 draws and 80 losses. That is about 81% wins among the recorded matches.

> 437 / 537 ≈ 81.4% outright wins in the archived breakdown

## Looking back

One forecast put wins at 98–99%. Even with a strong result, that forecast was much too optimistic. The subtotals cover 537 of 539 opponents. I’d keep those two outcomes unknown and test against more opponents using similar cutoffs.

## Code

[day03.py](day03.py) · `python days/03-stocking-stakes/day03.py`

This plays my plan over all 10,201 pairs of tags. The best possible reply takes only 0.005 canes a hand from it, so it was hard to exploit. Calling more often would have earned more against people who bluff too much.

## Evidence

[heatmap](Day_03_heatmap.csv) · [Result ledger](../../data/rounds.csv) · [Source notes](../../data/README.md#season-files)

Reported match subtotals do not cover every entry.

[All rounds](../../README.md) · [← Day 02](../02-gift-delivery/README.md) · [Day 04 →](../04-snowball-duel/README.md)
