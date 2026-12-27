[All rounds](../../README.md) · [← Day 06](../06-commodity-exchange/README.md) · [Day 08 →](../08-gift-rush/README.md)

# Day 07 · Wobbly Coins

7 December 2026 · Information cost · **42 / 502    ·    91.8 pts**

## The game

Pay for observations of a biased coin, then quote an interval. A narrow hit pays more. Missing the hidden probability carries a large penalty.

## My strategy

I saw two heads in eight flips and stopped. I submitted 0.15–0.45 for the probability of heads.

## How the strategy works

Two heads in eight made me favour a coin biased towards tails. For scale, the observed sequence is about 30 times as likely if the chance of heads is 0.3 as it is at 0.7. It tells me much less about 0.25 versus 0.35. I could take a side without pretending to know the exact bias.

One more head would move the sample frequency to 3/9 and a tail to 2/9. Both numbers still fit my interval. A ninth flip might help me narrow it, but I would pay for that flip whichever way it landed. That was the argument for stopping.

## What happened

The true probability was 0.2935. My interval covered it and earned 55.58. The other interval in the notes, 0.16–0.46, would also have covered it at exactly the same width.

> 2 / 8 = 0.25 observed frequency, 0.2935 true probability

## Looking back

This result cannot decide which interval was better. The useful comparison is whether buying a ninth flip would have changed my interval enough, averaged over heads and tails, to justify its price.

## Code

[day07.py](day07.py) · `python days/07-wobbly-coins/day07.py`

This answers the question above. The ninth flip was posted at $3.24. Under three different beliefs about the coins it adds between 0.8 and 2.1 points on average, so stopping was right.

## Evidence

[coins](Day_07_coins.csv) · [summary](Day_07_summary.csv) · [Result ledger](../../data/rounds.csv) · [Source notes](../../data/README.md#season-files)

Earlier capture had 503 entries.

[All rounds](../../README.md) · [← Day 06](../06-commodity-exchange/README.md) · [Day 08 →](../08-gift-rush/README.md)
