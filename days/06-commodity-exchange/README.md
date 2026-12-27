[All rounds](../../README.md) · [← Day 05](../05-order-book/README.md) · [Day 07 →](../07-wobbly-coins/README.md)

# Day 06 · Commodity Exchange

6 December 2026 · Thresholds · **190 / 469    ·    59.4 pts**

## The game

Split 100 coins across five assets. Aggregate allocations determine payouts. Snow above 20% wipes out that investment and activates insurance. Toy has its own cutoff at 25%.

## My strategy

I allocated 53 to Candy, 42 to Toy and 5 to insurance. Toy paid three times the stake up to a 25% crowd share and half the stake above it. An archived forecast centred on 22.5%.

## How the strategy works

Candy locked in 79.5 coins. If the forecast for Toy held, that stake alone would return another 126. The split looked attractive because I could beat 200 even before any insurance payout. But the forecast left only 2.5 percentage points of room below Toy’s cutoff.

The insurance label was misleading for my portfolio. It paid when Snow melted. Toy could cross its own threshold without Snow melting at all. Even when both events happened, five coins of insurance returned ten against a 105-coin drop in Toy. The allocation was far more exposed than the number of assets suggested.

## What happened

Toy reached 25.9%. My 42 returned 21 instead of 126. That single threshold accounted for a 105-coin swing. I finished with 110.5, while putting the full stake in insurance earned 200.

> 53 × 1.5 + 42 × 0.5 + 5 × 2 = 110.5

## Looking back

I gave too much weight to the distance between the mean forecast and the cutoff. I’d first check every single-asset allocation, then compare my split on both sides of each threshold. A narrow search missed a very simple alternative.

## How wrong could the forecast be?

The gap between 22.5% forecast demand and the 25% cutoff was 2.5 percentage points. The forecast missed by 3.4. With Toy paying 0.5 or 3, its expected multiple is 0.5 + 2.5p where p is the probability of staying at or below the cutoff. It beats the guaranteed 1.5 multiple in expectation only for p above 40%, treating the rest of the room as fixed.

## Code

[day06.py](day06.py) · `python days/06-commodity-exchange/day06.py`

All five single-asset choices come first, which is the check I skipped. It also shows how the case for Toy weakens as the forecast error grows. Candy here is Candy Bonds, listed as Bonds in the data file.

## Follow-up

After Day 6 I designed [Crowdsim](https://github.com/NotAnshRai/Crowdsim), a Monte Carlo simulator in C for games where the payoff depends on the crowd. It replays Day 6 exactly and can search every possible split.

## Evidence

[shares](Day_06_shares.csv) · [Result ledger](../../data/rounds.csv) · [Source notes](../../data/README.md#season-files)

Earlier capture had 470 entries.

[All rounds](../../README.md) · [← Day 05](../05-order-book/README.md) · [Day 07 →](../07-wobbly-coins/README.md)
