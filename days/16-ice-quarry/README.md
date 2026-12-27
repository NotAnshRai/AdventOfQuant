[All rounds](../../README.md) · [← Day 15](../15-snowman-contest/README.md) · [Day 17 →](../17-reindeer-fly-off/README.md)

# Day 16 · Ice Quarry

16 December 2026 · Resource sharing · **330 / 350    ·    31.4 pts**

**B5 replaced Day 16   ·   31.4 → 100   (+68.6)**

## The game

Spend 50 energy. Each gem costs five to dig and is divided among its diggers. Tickets cost two and share a 20% levy on output. A gem’s number is its value before dilution.

## My strategy

I used all 50 energy to dig gems 3–9 and 17–19. I left out gems 10–16 and bought no tickets.

## How the strategy works

I could afford ten gems. The reason to take a nine instead of a twelve was that fewer people might split it. The same levy applied to both, so nine needed fewer than three quarters as many diggers as twelve. Counting myself in each alternative, the forecast gave roughly 126 against 188. That cleared the test.

With the actual rivals the comparison became 195 against 144. I had guessed the direction of the crowd movement backwards. Changing one low gem for another would have done little to protect me. Several lists that looked different depended on exactly the same belief.

## What happened

Gem 9 drew 194 rivals against a forecast of about 125. Gem 12 drew 143 against about 187. After allowing for my own share, the archived net values were 0.0369 for 9 and 0.0667 for 12.

> Gem 12 after the levy → 0.8 × 12 / 144 = 0.0667

## Looking back

The straightforward 10–19 set won according to the archive. My shortlist gave the impression of several independent options. Keeping a candidate that benefited if my dilution forecast was backwards would have exposed the shared risk.

![How many rivals dug each gem?](comparison.png)

## Code

[day16.py](day16.py) · `python days/16-ice-quarry/day16.py`

This reprices any ten gems. If the forecast had been right, my list would have been worth 0.594 against 0.569 for gems 10 to 19. Against the real room it was 0.487 against 0.604. It was a small edge that depended completely on the forecast.

## Evidence

[gems](Day_16_gems.csv) · [Result ledger](../../data/rounds.csv) · [Source notes](../../data/README.md#season-files)

Reported in season summary. No independent receipt check.

[All rounds](../../README.md) · [← Day 15](../15-snowman-contest/README.md) · [Day 17 →](../17-reindeer-fly-off/README.md)
