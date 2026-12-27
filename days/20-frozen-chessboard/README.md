[All rounds](../../README.md) · [← Day 19](../19-late-arrivals/README.md) · [Day 21 →](../21-twenty-one-pips/README.md)

# Day 20 · Frozen Chessboard

20 December 2026 · Live congestion · **1 / 328    ·    100.0 pts**

## The game

Choose a square on a public board. A blocked square stops a queen’s line of sight. The score is 100 divided by weighted crowd, times a bonus that falls from 1.5 to 1 with the time of the last change.

## My strategy

I chose G6 in the first minute and held it. Another player on my square added three to my crowd. Anyone else my queen could see added one.

## How the strategy works

G6 looked busy if I counted only the people on it. The blocked squares cut off several lines, though, so a quieter square elsewhere could still see a much larger crowd. I priced each candidate after removing myself from G6. Three extra players in sight hurt just as much as one more sharing my square.

I also had something a newcomer couldn’t buy back. My early multiplier stayed attached to my last submission. At midnight, changing from 1.5 to 1 would require cutting my crowd by more than a third. The falling live multiplier showed what a fresh entry could get. Holding preserved the earlier one.

## What happened

The final count was 3 × 18 + 14 = 68. My roughly 1.5 multiplier gave a displayed 2.2. A newcomer joining G6 would have faced 71. With a multiplier of one, a last-minute alternative needed a crowd below about 45.3 to beat my final score.

> 3 × 18 + 14 = 68 for me, 71 for an additional arrival

## Looking back

G6 fell from 21 players to 19 near the close. The board shows net changes only, so it can’t say how many left and how many joined. Each player fewer on my square took three off my crowd. At 21, with the same 14 in sight, I would have scored about 2.0 instead of 2.2. I can’t say whether that would still have been first.

## A switch I could justify

If my multiplier is m and my crowd is C, switching to multiplier n and crowd D improves the score exactly when D < C × n / m. I have to remove my old entry before counting the new crowd. The counts in the CSV describe two moments, so applying this rule to midnight is a hindsight check.

## Code

[day20.py](day20.py) · `python days/20-frozen-chessboard/day20.py`

This rebuilds the lines of sight and scores every square. At midnight the best move scored 1.35 against my 2.21, so holding was right by a wide margin.

## Evidence

[board](Day_20_board.csv) · [Result ledger](../../data/rounds.csv) · [Source notes](../../data/README.md#season-files)

Crowd 68 with 18 others and 14 visible. Bonus about 1.5x.

[All rounds](../../README.md) · [← Day 19](../19-late-arrivals/README.md) · [Day 21 →](../21-twenty-one-pips/README.md)
