[All rounds](../../README.md) · [← Day 25](../../days/25-present-raid/README.md) · [Bonus 2 →](../B2-snowball-truce/README.md)

# Bonus 1 · The Maximum Game

13–14 December 2026 · Common value · **1 / 397    ·    100.0 pts**

**B1 replaced Day 11   ·   28.6 → 100   (+71.4)**

## The game

The largest private signal in a room of ten sets the prize. The top bidder pays their own bid. Winning cheaply and learning that the prize was small can happen together.

## My strategy

Ten bidders saw private signals. The prize was worth the largest signal. My recorded policy used stepped bids from roughly 68 to 92, letting a higher personal signal raise the bid.

## How the strategy works

With a signal of 20 I knew the prize was at least 20, but there were nine more chances for somebody to see a much higher number. Bidding only a fraction of my own signal would throw away almost every auction like that. A common bid for several low signals let me compete for that upside.

The trap was that I only got to buy when all nine others bid less or tied me. If the high signals always produced high bids, winning with a low signal was bad news about the prize. At a high personal signal I had a firmer lower bound and could raise my bid with less of that risk.

## What happened

I placed first. The reported best payoff was 0.5048 against a median of 0.2627. The signal mattered twice. It gave a floor for the prize and affected the chance that a rival could outbid me.

> Best payoff 0.5048 · median 0.2627

## Looking back

Winning also changes what I should believe about the other nine signals. The archived table bids 68 through signal 62 and jumps from 74 to 82 at signal 77. Its exact submitted cutoffs are uncertain, so a constant-bid test from the next night stays separate.

## [Archived policy](archived_policy.py)

The archived table bids 68 through signal 62. At 76 it bids 74, then jumps to 82 at 77. That jump is a useful place to check whether the extra wins covered the added cost. The file fits the reported policy range. Exact server code is unconfirmed.

## Evidence

[Field summary](field.json) · [Result ledger](../../data/rounds.csv) · [Source notes](../../data/README.md#season-files)

Reported in season summary. No independent receipt check.

[All rounds](../../README.md) · [← Day 25](../../days/25-present-raid/README.md) · [Bonus 2 →](../B2-snowball-truce/README.md)
