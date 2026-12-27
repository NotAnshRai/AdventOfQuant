# ISTC Advent of Quant 2026

**Ansh Rai · 5th overall · 1,986.3 points · 25 daily games and five bonus tournaments**

I shared first place in the snowball duel at step 63. In the auction, I beat every player who finished ahead of me and still came 177th. Both results made me ask how much I could learn by modelling an average opponent.

[Research paper](paper/Ansh_Rai_ISTC_Research.pdf) · [Season book](season/Ansh_Rai_ISTC_Season.pdf) · [Forecast scorecard](forecasts/README.md) · [Results ledger](data/rounds.csv) · [Run the code](#run-the-code)

## What I found

| Question | Result | Evidence |
|---|---|---|
| Can the same opponent frequencies change my optimal bid? | With two rivals, changing who meets whom moves the best bid for points from 21–24 to 46–49. Every bid keeps the same expected net. | [Exact example](paper/results/auction_pairs.csv) |
| Does the distinction matter at competition scale? | Rearranging the same bids across 53,760 simulated rooms preserves every mean net. Bid 83 moves from 65.17 to 77.20 mean points. Bid 82 still wins both. | [Synthetic comparison](paper/results/auction_synthetic.csv) |
| Did a winning entry validate my forecast? | Step 63 shared first in the duel. One reconstructed model preferred 67, which would have finished 333rd. Another picked 63 but overstated its payoff by more than double. | [Historical replay](paper/results/duel_replay.csv) |
| Were my crowd forecasts any good? | My 80% ranges caught the real share 55 times out of 95. My mean forecasts overlapped the real room more than an even guess did in nine of ten games. | [Scorecard](forecasts/README.md) |

## Where things are

| Folder | What is in it |
|---|---|
| [days](days/README.md) | One folder per game with the write-up, a short script and the data |
| [bonus](#bonus-tournaments) | The five bonus tournaments, with archived policies for four |
| [paper](paper/README.md) | What the average opponent misses, with its code and tables |
| [forecasts](forecasts/README.md) | My simulated crowds scored against the real ones |
| [season](season/README.md) | All 30 decisions in one read, as text and as a PDF |
| [data](data/README.md) | Results ledger, research inputs and source notes |
| [tests](tests) | 52 checks on the daily scripts, the paper and the forecasts |

**Related project:** [Crowdsim](https://github.com/NotAnshRai/Crowdsim), a Monte Carlo simulator in C that I designed after Day 6.

## The 25 games

![Daily scores and five bonus replacements](figures/season.png)

Each title opens my entry, the trade-off behind it, the result and what I would change. Ranks include ties.

Days 1, 2, 21 and 22 use my account of the choice. Elsewhere I reconstruct how the strategy could work from entries, archived alternatives and results. Hypothetical examples illustrate the trade-offs. They are not additional observations.

[Read in order](season/README.md) · [Compare decisions by theme](season/THEMES.md)

| December | Round | Game | Entry or policy | Place / entries | Points | Bonus | Code |
|---|---|---|---|---:|---:|---|---|
| 1 | [Day 01 · Nine elevenths](days/01-nine-elevenths/README.md) | Beauty contest | 19.815 | 70 / 634 | 97.5 |  | [py](days/01-nine-elevenths/day01.py) |
| 2 | [Day 02 · Gift Delivery](days/02-gift-delivery/README.md) | Weighted allocation | 5 0 0 21 1 1 72 | 4 / 582 | 79.3 |  | [py](days/02-gift-delivery/day02.py) |
| 3 | [Day 03 · Stocking Stakes](days/03-stocking-stakes/README.md) | Bluffing | 4 / 1 / check / 1 / 4 | 96 / 540 | 83.2 |  | [py](days/03-stocking-stakes/day03.py) |
| 4 | [Day 04 · Snowball Duel](days/04-snowball-duel/README.md) | Optimal timing | 63 | 1 / 522 | 99.8 |  | [py](days/04-snowball-duel/day04.py) |
| 5 | [Day 05 · Order Book](days/05-order-book/README.md) | Market making | 17.5 / 2 / 1.5, size 10 | 44 / 443 | 96.8 |  | [py](days/05-order-book/day05.py) |
| 6 | [Day 06 · Commodity Exchange](days/06-commodity-exchange/README.md) | Thresholds | 53 / 0 / 42 / 0 / 5 | 190 / 469 | 59.4 |  | [py](days/06-commodity-exchange/day06.py) |
| 7 | [Day 07 · Wobbly Coins](days/07-wobbly-coins/README.md) | Information cost | 0.15–0.45, 8 flips | 42 / 502 | 91.8 |  | [py](days/07-wobbly-coins/day07.py) |
| 8 | [Day 08 · Gift Rush](days/08-gift-rush/README.md) | Congestion | A + D, Sack 95 | 213 / 460 | 53.5 |  | [py](days/08-gift-rush/day08.py) |
| 9 | [Day 09 · Reindeer Derby](days/09-reindeer-derby/README.md) | Pool pricing | 35 / 25 / 19 / 10 / 11 | 107 / 430 | 81.3 |  | [py](days/09-reindeer-derby/day09.py) |
| 10 | [Day 10 · Gingerbread Bank Run](days/10-gingerbread-bank-run/README.md) | Coordination | Withdraw on 6 | 169 / 420 | 59.1 |  | [py](days/10-gingerbread-bank-run/day10.py) |
| 11 | [Day 11 · Cookie Jar](days/11-cookie-jar/README.md) | Shared prizes | 39 | 269 / 408 | 28.6 | [B1](bonus/B1-the-maximum-game/README.md) | [py](days/11-cookie-jar/day11.py) |
| 12 | [Day 12 · North Pole Exchange](days/12-north-pole-exchange/README.md) | Exchange routes | 70 CTBC, 30 CTBSC | 44 / 389 | 88.1 |  | [py](days/12-north-pole-exchange/day12.py) |
| 13 | [Day 13 · Snowball Cup](days/13-snowball-cup/README.md) | Knockout risk | +6 / +3 / +1, −10 Icicle | 310 / 389 | 35.3 | [B2](bonus/B2-snowball-truce/README.md) | [py](days/13-snowball-cup/day13.py) |
| 14 | [Day 14 · Snow Fort Siege](days/14-snow-fort-siege/README.md) | Weighted allocation | 11 hires, focus 7–9 | 8 / 382 | 96.3 |  | [py](days/14-snow-fort-siege/day14.py) |
| 15 | [Day 15 · Snowman Contest](days/15-snowman-contest/README.md) | Stopping rule | 17 | 298 / 376 | 35.4 | [B3](bonus/B3-gift-tag-bluff/README.md) | [py](days/15-snowman-contest/day15.py) |
| 16 | [Day 16 · Ice Quarry](days/16-ice-quarry/README.md) | Resource sharing | 3–9 and 17–19 | 330 / 350 | 31.4 | [B5](bonus/B5-wrapped-boxes/README.md) | [py](days/16-ice-quarry/day16.py) |
| 17 | [Day 17 · Reindeer Fly-Off](days/17-reindeer-fly-off/README.md) | Conditional policy | 42 / 3 / 12 / 42 | 173 / 346 | 48.0 |  | [py](days/17-reindeer-fly-off/day17.py) |
| 18 | [Day 18 · Christmas Market](days/18-christmas-market/README.md) | Spatial competition | Cookies at 94 | 236 / 317 | 37.0 | [B4](bonus/B4-lowest-unique-gift/README.md) | [py](days/18-christmas-market/day18.py) |
| 19 | [Day 19 · Late Arrivals](days/19-late-arrivals/README.md) | Move order | 20 | 22 / 324 | 87.4 |  | [py](days/19-late-arrivals/day19.py) |
| 20 | [Day 20 · Frozen Chessboard](days/20-frozen-chessboard/README.md) | Live congestion | G6, held | 1 / 328 | 100.0 |  | [py](days/20-frozen-chessboard/day20.py) |
| 21 | [Day 21 · Twenty-One Pips](days/21-twenty-one-pips/README.md) | Nontransitive dice | 1 1 1 5 6 7 | 21 / 319 | 86.2 |  | [py](days/21-twenty-one-pips/day21.py) |
| 22 | [Day 22 · Reindeer Auction](days/22-reindeer-auction/README.md) | All-pay auction | 83 | 177 / 295 | 42.6 |  | [py](days/22-reindeer-auction/day22.py) |
| 23 | [Day 23 · Snowball Fight](days/23-snowball-fight/README.md) | Simultaneous plans | MDTDMDTM | 132 / 310 | 51.2 |  | [py](days/23-snowball-fight/day23.py) |
| 24 | [Day 24 · Gift Wall](days/24-gift-wall/README.md) | Multiple auctions | 6 / 17 / 20 / 21 / 36 | 36 / 297 | 79.7 |  | [py](days/24-gift-wall/day24.py) |
| 25 | [Day 25 · Present Raid](days/25-present-raid/README.md) | Route planning | I1 start | 46 / 278 | 73.8 |  | [py](days/25-present-raid/day25.py) |

## Bonus tournaments

The B1, B3, B4 and B5 pages link to archived Python policies with version notes. B2 has a field breakdown. A surviving file alone cannot authenticate a submission.

| December | Round | Game | Entry or policy | Place / entries | Points | Replaced · gain |
|---|---|---|---|---:|---:|---|
| 13–14 | [Bonus 1 · The Maximum Game](bonus/B1-the-maximum-game/README.md) | Common value | Stepped, about 68–92 | 1 / 397 | 100.0 | Day 11 · +71.4 |
| 15–16 | [Bonus 2 · Snowball Truce](bonus/B2-snowball-truce/README.md) | Repeated play | Second version | 7 / 330 | 96.3 | Day 13 · +61 |
| 17–19 | [Bonus 3 · Gift Tag Bluff](bonus/B3-gift-tag-bluff/README.md) | Sequential bidding | Archived Bonus3.py | 9 / 304 | 94.7 | Day 15 · +59.3 |
| 20–22 | [Bonus 4 · Lowest Unique Gift](bonus/B4-lowest-unique-gift/README.md) | Adaptive competition | Histogram policy trials | 176 / 263 | 40.0 | Day 18 · +3 |
| 23–25 | [Bonus 5 · Wrapped Boxes](bonus/B5-wrapped-boxes/README.md) | Budget allocation | Preview policy, v5 likely | 1 / 245 | 100.0 | Day 16 · +68.6 |

The tables use original daily scores before replacements. Points follow place only from Day 13. The [contest rules](https://advent.istc.co/rules) let Days 1 to 12 keep the points they were first scored with, so those days don’t share one curve. Day 4 first showed 51.71. The later calendar gives 99.8, which is the share of rivals I beat with ties counted as half. Some early snapshots have different entry counts. The [ledger](data/rounds.csv) notes where two snapshots differ. The five bonuses added 263.3 to the rounded daily figures. These sum to 1,986.0 after replacements. The official leaderboard shows 1,986.3. Rounding may explain the difference.

## What the average opponent misses

This project asks **when can I replace a whole field with an average opponent?** For the expected payoff of a fixed action in these two games, I can. For expected tournament points, I need to know which rivals play in the same room.

[Seven-page paper](paper/Ansh_Rai_ISTC_Research.pdf) · [Illustrated report](paper/README.md) · [Derivations](paper/METHODS.md) · [All 30 decisions](season/README.md) · [Data sources](data/README.md)

![Each bid replayed against 294 actual rivals, compared with the weighted simulation](figures/auction_replay.png)

*I submitted 83. The solid line replaces that entry once per bid and recalculates the standings. The dashed line is a model average over synthetic rooms. The best historical replacement at 24 was known only after the reveal.*

## How good were my crowd forecasts?

On ten nights I saved a model of the whole room before the round closed. On 27 December I drew 500 rooms from each model and scored them against the real rooms.

- **Too sure.** My 80% ranges caught the real share 55 times out of 95, or 58%.
- **Better than guessing.** Across ten games, my forecasts achieved 80.6% average distributional overlap with observed crowds, compared with 65.8% for a uniform baseline.
- **Partly fixable.** A range learned only from earlier games lifts the last seven games from 61% to 73%, with the same average width.

![Real shares landed inside my ranges less often than they should have. A range learned from earlier games did better.](figures/forecast_scorecard.png)

[Method, results and limits](forecasts/README.md) · `python forecasts/scorecard.py`

## Three decisions I would revisit

- [Day 6](days/06-commodity-exchange/README.md) · The field crossed the Toy cutoff by 0.9 percentage points. My payout on that position fell by 105 coins.
- [Day 21](days/21-twenty-one-pips/README.md) · I found a die that beat both favourites by one comparison each. I expected at least 100 players on them. There were 67.
- [Bonus 4](bonus/B4-lowest-unique-gift/README.md) · I spent time on a policy that reacted to the last round. A fixed policy matched the winning payoff.

## Run the code

I used CPython 3.12.16. From this folder on macOS or Linux, run the following commands.

```bash
python3.12 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
```

Any single day runs on its own in seconds. The [days page](days/README.md) lists the question each script answers.

```bash
python days/18-christmas-market/day18.py
```

The auction example from the paper needs no third-party packages. Bids 21 and 46 both expect a net of 4 in both experiments. For points, 21 is best in the first and 46 is best in the second.

```bash
python paper/day22.py 21
python paper/day22.py 46
```

This scores the forecasts, rebuilds the paper’s tables and runs every test.

```bash
python forecasts/scorecard.py
python paper/reproduce.py
python -m unittest
```

After installation everything runs offline. The paper’s replay checks input digests, recomputes 11 CSV tables and redraws seven plots. The PDF is a separately typeset reading edition. The handwritten image comes from my notebook. Neither is generated by the numerical replay.

- [day22.py](paper/day22.py) scores every pair directly. [auction.py](paper/auction.py) uses integer totals and rival counts. Tests compare them on every possible bid in 1,000 small rival rooms.
- [duel.py](paper/duel.py) contains the payoff, robust decisions and equilibrium solver. The [tests](tests/test_replay.py) verify all 10,000 pure matchups and the exact switching points.
- [reproduce.py](paper/reproduce.py) rebuilds the historical fields, tests alternate groupings and changes family weights. [figures.py](paper/figures.py) renders the plots.

## Scope and credit

I reconstructed these decisions after the competition from entries, saved AI chats and result screens. A comparison made here is hindsight unless I identify it as an earlier option. The [data notes](data/README.md) list the sources.

I chose the two games in the paper after the competition. Only one actual field was observed in each game. The generated rooms encode judgements about rivals and the replays hold rival actions fixed. This is a retrospective study of two decisions.

I selected the entries and kept the records. My Day 4 notebook, payoff comparisons and Day 22 reference scorer are the starting point. I used ChatGPT and Claude during the contest and for the later analysis. The [contribution note](CONTRIBUTIONS.md) distinguishes my work, the archived models and the additional implementation.
