[All rounds](../README.md) · [Script](scorecard.py) · [Models and save times](models.csv) · [Scores](scorecard.csv)

# How good were my crowd forecasts?

On ten nights I saved a model of the whole room before the round closed. On 27 December I drew 500 rooms from each saved model. Here I score those rooms against the real ones. They were better than guessing and much too sure of themselves.

![Real shares landed inside my ranges less often than they should have. A range learned from earlier games did better.](../figures/forecast_scorecard.png)

## What I found

**My ranges were too narrow.** For each option I took the range that held 80% of my simulated rooms. The real share landed inside it 55 times out of 95, or 58%. If my rooms had been right I would expect about 80.5. I tested that by letting one of my own rooms stand in for the real one. In 20,000 tries, 55 or fewer never came up.

**They still beat a blind guess.** Across ten games, my forecasts achieved 80.6% average distributional overlap with observed crowds, compared with 65.8% for a uniform baseline. Overlap is 100% minus the total variation distance, the share of the room that would have to move to turn one crowd into the other. The table lists that distance as the share in the wrong place. Some games count coins or picks rather than people. The mean forecast won in nine of the ten games. The exception is Gift Rush.

**I underrated the unlikely choices.** Of the 40 misses, 28 were options more popular than my range allowed. Options I gave less than a quarter of an even share got 1.5% of the room instead of 0.7%. My favourites got 22.1% instead of 27.2%.

**Two nights caught everything.** Days 19 and 22 are the only ones where every option landed inside, and the only two whose rooms mixed in real crowd shapes from earlier games. Day 22 also had by far the widest ranges, 20.8 points on average. Two games can’t show that real shapes helped. I would still try it again.

| Day | Game | Inside my 80% range | Share in the wrong place | What my rooms expected | Even guess |
|---:|---|---:|---:|---:|---:|
| 4 | Snowball Duel | 5 of 10 | 21.0% | 9.6% | 37.2% |
| 6 | Commodity Exchange | 1 of 5 | 7.0% | 3.6% | 13.9% |
| 8 | Gift Rush | 6 of 9 | 16.8% | 12.9% | 12.0% |
| 10 | Bank Run | 6 of 12 | 27.2% | 13.9% | 44.4% |
| 11 | Cookie Jar | 6 of 10 | 18.1% | 12.9% | 55.1% |
| 12 | Exchange routes | 5 of 15 | 26.8% | 11.5% | 44.7% |
| 17 | Fly-Off | 5 of 10 | 28.4% | 14.8% | 40.8% |
| 19 | Late Arrivals | 10 of 10 | 18.1% | 18.7% | 55.4% |
| 22 | Auction | 10 of 10 | 19.3% | 31.3% | 22.9% |
| 25 | Present Raid | 1 of 4 | 11.6% | 7.7% | 15.3% |

## Could I have fixed it at the time?

Partly. The rule uses only games that were already over. After each one I measure how far the real shares were from my forecast. Before the next one I look up the size of miss that would have covered 80% of the options so far, and I use that as my range.

It needs three games to start, so it can be tested on seven.

| | Range from the redrawn rooms | Range learned from earlier games |
|---|---:|---:|
| Options inside | 43 of 71 (61%) | 52 of 71 (73%) |
| Average width | 10.7 points | 10.7 points |
| Range score, lower is better | 19.7 | 18.4 |

The ranges caught more without getting wider on average. They grew on four nights, stayed the same on Day 17 and shrank on Days 19 and 22. The range score adds a penalty for each point missed, so a very wide range can’t win by default. It improved in five games, stayed level on Day 19 and got worse on Day 17. Day 12 supplies most of the gain. Without it the average improvement is 0.2 instead of 1.3. At 73% the ranges are still a little too narrow.

## How sure am I?

- **The grouping matters a little.** I group numbered choices in tens, or a similar split for the shorter games. With groups of 5, 20 or 25 my own ranges catch 49% to 67%, and the rule lifts the later games to between 71% and 82%. The range score improves with groups of 5 and 25 and gets slightly worse with groups of 20. Overlap runs from 78.0% to 84.2%, against 65.1% to 69.5% for the baseline.
- **Ten games is a small sample.** Options in the same game also move together, so 95 options are worth far fewer than 95 separate tests.
- **I chose this test after the contest.** The rule never sees a later game, but I knew all the results when I wrote it.
- **The save times are my own.** Each model was last saved before that night’s midnight close, and [models.csv](models.csv) lists when. A reader can’t check my file times. Next time I would commit the forecast before the close.
- **The rooms were drawn again.** I didn’t keep the rooms I saw each night, so these come from the saved models. On Days 4, 17 and 19 the model gives only shares, so I drew the real number of players from them. That uses a number I couldn’t have known, and it makes those ranges slightly wider.
- **The Day 22 rooms here are not the paper’s.** These come from the model I saved that evening. The [paper](../paper/README.md) replays a separate archive of 53,760 rooms in seven families.
- **Some days are missing.** Day 14’s model was saved after the close, so I left it out. On the others the site didn’t publish the whole room, or I have no saved model that covers it.

The crowd models were built with AI during the contest. See [contributions](../CONTRIBUTIONS.md).

## Run it

```bash
python forecasts/scorecard.py
python forecasts/scorecard.py 20
```

The second line repeats the test with numbers grouped in twenties. Add `--plot` to redraw the chart.

[All rounds](../README.md)
