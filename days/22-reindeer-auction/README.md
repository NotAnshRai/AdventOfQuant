[All rounds](../../README.md) · [← Day 21](../21-twenty-one-pips/README.md) · [Day 23 →](../23-snowball-fight/README.md)

# Day 22 · Reindeer Auction

22 December 2026 · All-pay auction · **177 / 295    ·    42.6 pts**

## The game

Use the same integer bid from 0 to 100 against every rival. The winner receives 100, a tie pays 50 each, and both always pay their bid. Rank depends on mean net.

## My strategy

I chose 83 after several AI models ranked 82 second or third. I thought enough people would pick 82 to make it worth going one higher.

## My reasoning

Against an 82, raising my bid from 82 to 83 turned a tie worth −32 into a win worth +17. Against an 83 it turned a loss of 82 into a loss of 33. Both changes were worth 49. Against everyone else I paid one more for the same result. Another raise to 84 would buy no extra wins against the 82s.

I spent too much time on that last carrot. Against a bid of 10, both 24 and 83 win the sack, but 24 keeps 76 carrots and 83 keeps 17. To justify the 59 extra carrots I needed more than 59% of opponents between those bids, counting each endpoint at half weight. Against my 294 rivals, that share was only 45.9%.

## What happened

With 294 opponents I needed six bids at 82 or 83 combined. There were five. Reverting to 82 recovered only 0.22 Advent points in the replay. I beat all 176 players ahead of me in the individual auctions.

> Effective share between bids 24 and 83     135 / 294 = 45.9%     ·     Needed over 59%

## Looking back

The bigger error was elsewhere. Of 294 rivals, 94 bid 10–29. That was 31.97% against 11.55% in one model. I identified that band after the reveal. The three winners bid 24. I had mispriced how cheaply they could earn enough wins.

![Historical comparison](../../figures/auction_replay.png)

[Research paper](../../paper/Ansh_Rai_ISTC_Research.pdf) · [Derivations](../../paper/METHODS.md) · [Python replay](../../paper/reproduce.py)

## Code

[day22.py](day22.py) · `python days/22-reindeer-auction/day22.py`

A short version of the full study. It replays any bid and measures the small mistake (82 to 83) and the big one (24 to 83).

## Evidence

[bids](Day_22_bids.csv) · [Full replay](../../paper/results/auction_replay.csv) · [Result ledger](../../data/rounds.csv) · [Source notes](../../data/README.md#season-files)

Result screen confirms the entry and 267 wins, 3 ties, 24 losses.

[All rounds](../../README.md) · [← Day 21](../21-twenty-one-pips/README.md) · [Day 23 →](../23-snowball-fight/README.md)
