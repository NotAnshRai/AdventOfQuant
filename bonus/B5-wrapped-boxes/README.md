[All rounds](../../README.md) · [← Bonus 4](../B4-lowest-unique-gift/README.md)

# Bonus 5 · Wrapped Boxes

23–25 December 2026 · Budget allocation · **1 / 245    ·    100.0 pts**

**B5 replaced Day 16   ·   31.4 → 100   (+68.6)**

## The game

Bid over a sequence of 100 boxes with a fixed budget. The winner sees the next box first. Buying information competes with saving enough to act on it.

## My strategy

Two players bid from budgets of 2,525 over 100 boxes. Winning one box also gave first sight of the next. My Claude-assisted policy matched checks on version five. It opened at 44 and separated rival bids by who had the preview.

## How the strategy works

An even budget gave me 25.25 per box. Opening at 44 spent almost two ordinary bids if I won, but it bought a look at the next box. That preview could tell me when to save money on a poor box or fight for a valuable one. Winning again could extend the advantage.

I needed to read the opponent’s bids differently depending on who had seen the box. A high bid from an informed rival could mean the box was valuable. A high bid from a blind rival might mean they wanted the next preview. On the final box that reason to pay extra disappeared.

## What happened

I placed first. The archived payoff was 3,121.38, ahead of 3,112.23 by 9.15. A win had an information benefit for the following auction, but spending too much reduced my ability to use it.

> Opening bid 44 · room mean 38.68 · 243 valid entries

## Looking back

I’d run the same policy with the preview switched off to isolate its value. Matching the diagnostic answers does not prove every line of the submitted code. The 100 points here replaced Day 16’s 31.4 and added 68.6 to my total.

## [Archived policy](archived_policy.py)

The archived fifth version opens at 44. It keeps separate rival bid histories for different information states, adjusts bids for the remaining budget and prices a chance of seeing the next box. It matches the recorded checks. This is a candidate copy, not a server export.

The file expects the host to supply Python’s math module. It can also ask for more coins than it has left on the last box, so anything else that runs it should cap each bid at the remaining budget. I left the original unchanged.

## Evidence

[Field summary](field.json) · [Result ledger](../../data/rounds.csv) · [Source notes](../../data/README.md#season-files)

243 ranked and 245 entries. No authenticated server copy of the code.

[All rounds](../../README.md) · [← Bonus 4](../B4-lowest-unique-gift/README.md)
