[All rounds](../../README.md) · [← Day 04](../04-snowball-duel/README.md) · [Day 06 →](../06-commodity-exchange/README.md)

# Day 05 · Order Book

5 December 2026 · Market making · **44 / 443    ·    96.8 pts**

## The game

Quote buy and sell prices for the sum of six eight-sided dice. Each unseen die contributes 4.5 to the conditional mean. A trader accepting the quote may know more.

## My strategy

I quoted size ten on both sides. My buy and sell prices were 17.5 away from my estimate with one die visible, two away with two dice and 1.5 away with three.

## How the strategy works

Suppose I see a six and nothing else. My estimate is 28.5, but the trader across from me may have seen two more dice. If they are unusually high, they’ll happily buy at a price I thought was fair. If they are unusually low, they’ll sell to me. The trades I get are a biased sample.

The wide first quote limited that exposure. After seeing three dice I could compete for more trades with a smaller cushion. Size ten made every bad fill costly. Quoting less size with one die was another way to protect myself, at the cost of earning less on the good fills.

## What happened

My profit was 5.63 against a median of 5.01 and a best of 5.66. With one die the average bid offset was 10. With three dice it was 2.5. I quoted wider than the field with little information and tighter with more.

> With one die showing 6, the conditional mean is 6 + 5 × 4.5 = 28.5

## Looking back

I kept size at ten even when I knew least. To tell whether the wider quote protected me, I’d compare the value of crates on trades I actually filled with the value of all crates I saw. The final profit alone cannot answer that.

## Code

[day05.py](day05.py) · `python days/05-order-book/day05.py`

This answers the question above, in a small simulated market. On the crates I actually trade, the value moves against my side by about 2.1 a unit with two dice seen and 1.2 with three. My 17.5 quote with one die almost never trades. Quoting 4 away instead loses a little on every unit.

## Evidence

[average quotes](Day_05_average_quotes.csv) · [Result ledger](../../data/rounds.csv) · [Source notes](../../data/README.md#season-files)

Reported in season summary. No independent receipt check.

[All rounds](../../README.md) · [← Day 04](../04-snowball-duel/README.md) · [Day 06 →](../06-commodity-exchange/README.md)
