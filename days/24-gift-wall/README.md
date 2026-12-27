[All rounds](../../README.md) · [← Day 23](../23-snowball-fight/README.md) · [Day 25 →](../25-present-raid/README.md)

# Day 24 · Gift Wall

24 December 2026 · Multiple auctions · **36 / 297    ·    79.7 pts**

## The game

Allocate 100 coins over 20 gifts. Each gift goes to the 30 highest bids. Winners pay what they bid. Add the value of gifts won to unused coins.

## My strategy

I bid 6, 17, 20, 21 and 36 on gifts 4, 7, 8, 9 and 15. An earlier version had four gifts. The receipt confirms these five.

## How the strategy works

I could bid on an expensive gift and still earn a good return. Gift 15 was worth 75, so paying 36 left 39. Gift 4 was worth 20. A bid of six offered 14 if it cleared, and losing left the six in my pocket. That made a cheap fifth attempt attractive.

The real cost of that attempt was the chance to spend those six coins elsewhere. If a larger bid on another gift moved me from 31st to 30th, it could be worth the transfer. If I was already winning that gift, six more coins would just reduce my profit.

## What happened

I lost gift 4. The other four cost 94 and returned gifts worth 195. The six unspent coins took me to 201 against a median of 150. The best actual entrant finished at 240.

> 195 + (100 − 94) = 201 final coins

## Looking back

The site’s hindsight calculation reached 316. A lost bid left me the coins, while an unnecessarily high winning bid cost me the excess. I’d estimate the price of the 30th slot separately for each gift before dividing the budget.

## Code

[day24.py](day24.py) · `python days/24-gift-wall/day24.py`

This is the planner I would want next time. Give it a price for each gift and it returns the best set of bids. The four gifts I won paid about 1 coin of profit per coin. Gift 20 paid 2.85.

## Evidence

[gift wall](Day_24_gift_wall.json) · [Result ledger](../../data/rounds.csv) · [Source notes](../../data/README.md#season-files)

Result screen confirms five bids. Won 4, paid 94, ended at 201.

[All rounds](../../README.md) · [← Day 23](../23-snowball-fight/README.md) · [Day 25 →](../25-present-raid/README.md)
