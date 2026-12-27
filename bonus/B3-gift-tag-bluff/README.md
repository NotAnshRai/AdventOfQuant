[All rounds](../../README.md) · [← Bonus 2](../B2-snowball-truce/README.md) · [Bonus 4 →](../B4-lowest-unique-gift/README.md)

# Bonus 3 · Gift Tag Bluff

17–19 December 2026 · Sequential bidding · **9 / 304    ·    94.7 pts**

**B3 replaced Day 13   ·   35.3 → 94.7   (+59.4)**

## The game

The larger of two private tags sets the prize. Each player can raise or call and sell. What a rival was willing to pay gives information about the common prize.

## My strategy

The archived program opened at one. It treated a slow series of raises differently from a sudden jump. My own tag also changed the price at which it would stop.

## How the strategy works

My own tag gave me a floor on the prize. At tag 30, seeing the price reach 40 didn’t automatically make buying a mistake. If the rival kept raising because their tag was high, their willingness to pay was evidence about the prize. But they could also be trying to sell it to me at an inflated price.

The archived policy makes that tension concrete. After unit raises up to 49 it stops with tag 20 and offers 50 with tag 30. It also checks how the bidding got there. A sudden large jump needn’t convey the same information as dozens of small raises.

## What happened

I placed ninth. A rival still willing to raise at a high price has given me information about their tag. A threshold based only on my own tag can miss that change in the value of continuing.

> The 38 policies classified as stopping at their tag averaged −9.265

## Looking back

I’d measure the payoff of the final raise by my tag and the current price. An archived description of the winning threshold belongs to a different entry. My placement alone cannot tell me which branch of my program earned it.

## [Archived policy](archived_policy.py)

The recorded file opens at one. On a slow bidding path it uses a tag-dependent ceiling. For tag 20 that ceiling is 49, for tag 30 it is 64. Large jumps by the rival enter a different branch. This is the file identified in the season summary.

## Evidence

[Field summary](field.json) · [Result ledger](../../data/rounds.csv) · [Source notes](../../data/README.md#season-files)

Reported in season summary. No independent receipt check.

[All rounds](../../README.md) · [← Bonus 2](../B2-snowball-truce/README.md) · [Bonus 4 →](../B4-lowest-unique-gift/README.md)
