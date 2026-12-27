[All rounds](../../README.md) · [← Bonus 3](../B3-gift-tag-bluff/README.md) · [Bonus 5 →](../B5-wrapped-boxes/README.md)

# Bonus 4 · Lowest Unique Gift

20–22 December 2026 · Adaptive competition · **176 / 263    ·    40.0 pts**

**B4 replaced Day 15   ·   35.4 → 40   (+4.6)**

## The game

Choose from 1 to 100. The lowest number chosen by exactly one player wins. Each strategy sees the previous histogram and fresh randomness. Rooms reshuffle 500 times.

## My strategy

I explored several ways of scoring small numbers from the last round, including a policy that randomised among nine choices. Each room lasted 20 rounds with about 15 players.

## How the strategy works

The tempting move was to look for the first empty number in the last round. The problem was that everyone in the room saw exactly the same gap. If two players rushed to fill it, they cancelled each other out. A number picked twice last round might be a better bet if both players moved away.

The nine-choice candidate used the previous counts, the first gap and the lowest singleton to adjust its probabilities. Randomising reduced the chance of always following the same rival. It also spent some rounds on high numbers that could win only if every lower choice was absent or duplicated.

## What happened

I won 602 of 10,000 rounds. My 0.0602 payoff trailed the 0.0623 median by 21 wins and the leader by 250. Numbers 2 and 3 each accounted for roughly 18% of rounds with a winner.

> The best fixed policy earned 0.0852, matching the overall best

## Looking back

A fixed policy matched the best payoff of 0.0852. I’d test constant picks before fitting another table. Several versions survive. I cannot pin the result on the earlier indexing error or a particular final policy.

## [Archived policy](archived_policy.py)

This nine-choice candidate combines the last counts, the first gap, the first singleton and other histogram features. A score lead of 20 multiplies the sampling weight by about 2.72. I cannot confirm which variant ran. The best fixed strategy in the published style groups scored 0.0852.

## Evidence

[Field summary](field.json) · [Result ledger](../../data/rounds.csv) · [Source notes](../../data/README.md#season-files)

Result screen 0.0602, 176 of 263. Exact source uncertain.

[All rounds](../../README.md) · [← Bonus 3](../B3-gift-tag-bluff/README.md) · [Bonus 5 →](../B5-wrapped-boxes/README.md)

The archived B4 file expects the host to supply Python’s math module. The [local test](../../tests/test_season.py) supplies it without changing the original candidate.
