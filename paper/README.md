[Front page](../README.md) · [PDF edition](Ansh_Rai_ISTC_Research.pdf) · [Derivations](METHODS.md) · [Code](reproduce.py) · [Tables](results)

# What the average opponent misses

**Ansh Rai** · Mathematics and Computing, BITS Pilani · ISTC Advent of Quant 2026

**I beat every player who finished ahead of me in the auction.**

On Day 22, I bid 83 for a sack worth 100. I won 267 of 294 auctions, split three and lost 24. I paid 83 every time. Three players bid 24. Each lost to me, earned more than twice as much per auction as I did, and shared first place. I came 177th. Every one of the 176 players ahead of me had bid less than I did.

On Day 4, my throw gave me worse odds than my opponent in 315 of 521 snowball duels. I shared first place anyway. I wanted to know when a model of the average opponent could explain a result like that, and what I was losing by averaging.

I finished **5th overall with 1,986.3 points**. I picked these two games after seeing the results. The analysis below is a replay of the decisions I made.

![Replaying every bid against the same rivals and comparing it with the synthetic mean. Only 83 was submitted.](../figures/auction_replay.png)

_Replaying every bid against the same rivals and comparing it with the synthetic mean. Only 83 was submitted._

## What can I safely average?

Suppose I have several plausible fields of opponents. For each one, I calculate what fraction of rivals chose each action, then take a weighted average of those histograms. I’ll call that the average opponent.

It tells me exactly what I expect to earn per match for any fixed choice. To see why, write the payoff against a rival as M(x, y), the share playing y in room r as qᵣ(y) and the weight of the room as wᵣ. I can sum the payoffs first or average the shares first.

```math
\mathbb E[U_r(x)] = \sum_r w_r\sum_y M(x,y)q_r(y) = \sum_y M(x,y)\bar q(y).
```

Tournament points depend on how well the other players do against one another. In the archived auction simulation, **rearranging the same bids across rooms moved the value of my entry by 12 points**. I can show why that happens with just two opponents.

## Day 22 · Two opponents are enough

The higher bid receives 100. Equal bids split the prize. Both players pay their bid regardless of the outcome. Each person plays everybody else once. Players rank by mean net carrots per auction.

For the replay I used the contest’s rank curve. I call the share of rivals ahead of me u, counting a tie on net as half. This reproduces the score on my result screen.

```math
P(u) = 30 + 70\frac{1-u}{1+2u} = -5 + \frac{105}{1+2u}.
```

The slow version of my scorer plays every pair, then removes my own score before counting who beat me. That last detail matters in a room of three. Here is the calculation for two bids, 21 and 46.

| Rival bids | Net at 21 | Points at 21 | Net at 46 | Points at 46 |
|---|---:|---:|---:|---:|
| 20 and 45 | +29 | 47.5 | +54 | 100 |
| 100 and 100 | −21 | 100 | −46 | 30 |
| **First experiment, mean** | **+4** | **73.75** | **+4** | **65** |
| 20 and 100 | +29 | 100 | +4 | 100 |
| 45 and 100 | −21 | 30 | +4 | 100 |
| **Second experiment, mean** | **+4** | **65** | **+4** | **100** |

Each experiment picks one of its two rooms with equal chance. In the first, the 20 and the 45 always meet. In the second they never do. A randomly chosen rival bids 20 a quarter of the time, 45 a quarter of the time and 100 half the time in both.

**Bids 21 and 46 both expect a net of 4 either way. For points, the first experiment favours 21 and the second favours 46.** I checked all 101 bids. No bid has a higher expected net than 4 in either experiment. The best bids for points are 21 through 24 in the first and 46 through 49 in the second.

![Equal expected net can lead to different best bids for points.](../figures/auction_pairs.png)

_Equal expected net can lead to different best bids for points._

Bid 21 loses 21 a match against two 100s and still takes first place, because each of them averages −25.

The [contest rules](https://advent.istc.co/rules) give a day score of exactly zero 30 points. The best bids in this example are the same with or without that rule. Elsewhere I use the rank curve alone. Applying the rule to the simulated rooms still leaves 82 in front.

## Why 82 edged out 4

The auction archive contains 53,760 synthetic rooms in seven families. I replayed all 101 bids against the same rivals in each room and recalculated everyone’s score each time. The family weights are assumptions about behaviour.

Bid 4 had the best mean net and the lowest mean fraction ahead. Bid 82 had the best mean points. I wanted to find out exactly where that advantage came from.

| Bid | Mean net | Mean u | Points at mean u | Mean points |
|---|---:|---:|---:|---:|
| 4 | 5.630 | 31.24% | 59.627 | 65.038 |
| 82 | 5.489 | 31.83% | 59.155 | 65.759 |

A one-place improvement is worth more near the top. The slope of the curve is nine times as steep at first place as at last. Its second derivative is positive across the entire range.

```math
P''(u)=\frac{840}{(1+2u)^3},\qquad J_b=\mathbb E[P(u_b)]-P(\mathbb E[u_b]).
```

The gap J measures the cost of evaluating the curve at the average placement. It is 5.411 points for 4 and 6.605 for 82. Bid 82 gives up 0.472 points on average placement, then gains 1.194 from the difference in J. **That leaves 0.722 points in its favour**, calculated before rounding. The two bids have different means, so comparing variances alone would miss part of the explanation.

### What if the same people meet different rivals?

I grouped rooms by model family and size, pooled the bids inside each group and dealt them out in ascending order, cycling back to the first room as needed. Each group retained exactly the same total count at every bid. Each room kept its size. The weights within a group were equal.

| Change | Largest change in mean points | Best bid |
|---|---:|---:|
| Deal pooled bids cyclically | 12.03 at bid 83 | 82 |
| Shuffle the same pools once | 9.16 at bid 82 | 82 |

The mean net of every bid stayed fixed to numerical precision. With the cyclic deal my 83 went from 65.17 to 77.20 expected points. Both rearrangements kept 82 in first place. The two-opponent example shows that the winner can change. Here the price of my choice moved even though the winner stayed the same.

### What if I trust each model equally?

I moved the weights from their archived values towards an equal share for each family. At 32.0% of the way there, 5 tied 82 and then overtook it. I checked all 101 bids. Dropping either the main family or the two-centre family on its own also put 5 first.

![Three contenders shown. The switch was checked against all 101 bids.](../figures/auction_weights.png)

_Three contenders shown. The switch was checked against all 101 bids._

I have no evidence that equal weighting is more accurate. What I learned is that the choice between 5 and 82 rests on a judgement about the field that the simulation cannot settle.

## Where my 83 went wrong

I was weighing 72, 82 and 83. What tipped me towards 83 was seeing several AI models rank 82 second or third. I thought other players might settle on 82, so I went one higher. Against anyone bidding 82, I’d turn a tie worth −32 into a win worth +17.

The same move turned a loss against 83 into a tie. In either case my share of the prize rose by 50, but I paid the extra carrot against everyone. Let f(b) be the share of rivals bidding b.

```math
U(b+1)-U(b)=50\,[f(b)+f(b+1)]-1.
```

I needed at least six of my 294 rivals to bid 82 or 83 for the move to improve my average net. Two bid 82 and three bid 83. Going back to 82 would have recovered **only 0.22 tournament points**.

### The larger miss

Of 294 rivals, 94 bid from 10 to 29. The seven-family replay put 11.55% there. A separate archived model put 16.53% there. The actual share was 31.97%. I chose this band after seeing the result.

![The light band covers bids 10 through 29. The observed counts exclude my own bid.](../figures/auction_bands.png)

_The light band covers bids 10 through 29. The observed counts exclude my own bid._

**Of the 176 players ahead of me, 92 came from that band.** My actual net of 8.33 beat the model’s mean of 5.40. My tournament score fell 22.6 points short of its mean.

### What if I had submitted a different number?

For each row I removed my 83 once, kept the same 294 rivals and inserted one trial bid. I counted tied players when calculating points. This is a hindsight comparison under fixed rivals.

| Bid | Why it is here | Net | Place | Points |
|---:|---|---:|---:|---:|
| 5 | Downside candidate | +6.22 | 240 | 34.88 |
| 24 | Best after the reveal | +21.41 | 1 | 98.94 |
| 72 | Earlier alternative | +10.65 | 100 | 57.49 |
| 82 | Model points leader | +8.48 | 176 | 42.79 |
| **83** | **My entry** | **+8.33** | **177** | **42.57** |

The three actual winners at 24 earned 21.24 each. Replacing my 83 with a fourth 24 gives 21.41, because I would face another 24 instead of losing to the 83. This distinction also explains the 98.94 points for shared first.

Another rule in the archive chose 5. Among bids within one expected point of the leader, it minimised how often the score fell below 40. With the main curve, 5 gives up 0.66 expected points to 82 and cuts the simulated share below 40 from 16.29% to 9.42%. In the actual field it would have done worse than 83. One outcome cannot tell me whether that trade was worth taking.

## Day 4 · How long should I wait to throw?

Each player chooses a step from 1 to 100 and gets one snowball. Throwing later improves accuracy. An earlier hit ends the duel. An earlier miss is silent, so the other player can still throw. With p = x/100 and q = y/100 the payoff is my probability of winning less my probability of losing.

```math
M(x,y)=\begin{cases}p-(1-p)q&x\lt y,\\0&x=y,\\(1-q)p-q&x\gt y.\end{cases}
```

In my notebook I compared two simple crowds. In A, everyone throws at 50. In B, half throw at 40 and half at 60. I used λ for the weight on B.

![Handwritten comparison of steps 39, 49 and 59](notebook.png)

_Crop of my Day 4 notes, with the contrast adjusted. The same figures are transcribed below._

| My step | Against A | Against B | Payoff at weight λ |
|---:|---:|---:|---:|
| 39 | 0.085 | 0.085 | 0.085 |
| 49 | 0.235 | 0.039 | 0.235 − 0.196λ |
| 59 | −0.205 | 0.149 | −0.205 + 0.354λ |

Step 39 always throws first. Both crowds have mean hit probability 0.5, so its payoff stays at 0.085. At 80%, steps 49 and 59 each earn 0.0782. Their crossing is easy to spot on a graph and irrelevant to the decision. Step 39 is already better than both.

Searching all 100 steps gives **49 → 39 → 59**, with switches at 75/98 and 145/177. The values were checked with exact fractions at each boundary. The difference between any two lines is linear, so the boundary checks cover the entire interval.

![The full range and the interval where 39 leads. The dashed line is the best payoff across all 100 steps.](../figures/duel_sensitivity.png)

_The full range and the interval where 39 leads. The dashed line is the best payoff across all 100 steps._

Among single steps, protecting my worst payoff gives 39. Minimising the most I could leave on the table gives 49. My largest regret then falls from 0.150 to 0.110, but my guaranteed payoff falls from 0.085 to 0.039. I preferred 49 in that exercise. I would want to know how much that lost safety costs in tournament points before using the same rule in a contest.

### A check against strategic play

Swapping the players reverses the payoff. Any distribution playing a copy of itself therefore earns zero. A symmetric equilibrium requires every pure deviation to earn at most zero. That is also sufficient, because any mixed deviation is a weighted average of the pure ones.

The 100-step linear program leaves a best deviation worth less than 10⁻⁸. The continuous game gives a smooth density of 1/(4p³) from 1/3 to 1. Sampling it on the grid gives visibly different probabilities, yet the best deviation earns only 0.000875. Against uniform play, step 71 earns 0.205639.

![The discrete distribution alternates between high and low weights. The smooth curve samples the continuous density.](../figures/duel_equilibrium.png)

_The discrete distribution alternates between high and low weights. The smooth curve samples the continuous density._

### Why steps 64 to 66 mattered

I submitted 63. One reconstructed model prefers 67. Against 65, I get +0.3895 at 63 and −0.4155 at 67. Against 80, both choices go first and 67 has a small advantage. Moving one percentage point from 80 to 65 raises the 63-minus-67 margin by 0.00877.

| Field | Share on 64–66 | Payoff at 63 | Payoff at 67 | Best |
|---|---:|---:|---:|---:|
| Base reconstruction | 2.52% | +0.04940 | +0.05920 | 67 |
| Extra clusters | 6.02% | +0.07081 | +0.04700 | 63 |
| 521 fixed rivals | 6.14% | +0.03421 | +0.00644 | 63 |

![Contribution to the change in the 63 versus 67 margin, in thousandths. The three highlighted steps are 64 to 66.](../figures/duel_swing.png)

_Contribution to the change in the 63 versus 67 margin, in thousandths. The three highlighted steps are 64 to 66._

For each step I multiplied its error in predicted share by the advantage of throwing at 63 over 67 against it. Together these terms move the margin by +0.03757. Steps 64–66 contribute +0.02906, or **77.3% of the net swing**. This accounts for a change in the payoff margin. It cannot apportion the change in rank.

An archived variant added weight at eleven possible crowd favourites. It picked 63 but overstated its payoff by more than a factor of two. The records do not establish which model settled my choice.

### How close was first place?

I shared first with two others. Replacing 63 with 67 would have put me 333rd. Step 41 was much closer to the lead, trailing 63 by just 0.00119 in mean payoff.

I checked every way to move one rival by one or two steps. **All 144 feasible one-step moves kept 63 best.** Of 143 two-step moves, just one displaced it. Move a rival from 64 to 62 and 41 leads. Holding 63 would put me 25th. These are distinct possible moves. I have no basis for treating them as equally likely.

## Day 21 · A decision I can trace

I expected at least 100 players to use one of two dice. I asked whether a single die could beat both and submitted **1, 1, 1, 5, 6, 7**. Each face meets every opposing face. I beat each target by one face-off out of 36.

| Rival die | Wins | Losses | Equal faces | Entrants |
|---|---:|---:|---:|---:|
| 0, 1, 1, 6, 6, 7 | 14 | 13 | 9 | 40 |
| 0, 0, 2, 6, 6, 7 | 17 | 16 | 3 | 27 |

My matchup calculation held up. I overestimated how many players it would cover by at least 33. I placed 21st. The published counts cover only ten dice and 128 of 319 entrants, so those two matches explain only part of the result.

### What I would do differently

I knew what bidding 83 would buy me against an 82. What I couldn’t tell from those shortlists was how often someone would actually submit a model’s second or third choice.

I plan to date each decision, write down the strongest alternative and specify what evidence would make me switch. I also want to record how many expected points I would give up to limit downside. Testing those decisions on new games is future work.

### Evidence and authorship

I selected the cases after seeing the results. Each game supplies one observed field. The simulated rooms share assumptions. They cannot establish a repeatable forecasting advantage or a trading return.

I chose the entries, kept the competition records, worked through the duel in my notebook and supplied the Python functions for comparing throws and scoring an auction. ChatGPT and Claude helped with strategy, code and editing. ChatGPT implemented the batch replay and additional tests and helped me draft this report from my records.

**Sources.** ISTC Advent of Quant 2026 results and final leaderboard, aggregate step and bid counts, my notebook, Python scripts and saved model archives. The duel screen showed 51.71. The later calendar credited 99.8. The auction screen showed 42.6 after rounding.

[Methods](METHODS.md) · [Data notes](../data/README.md) · [Season notes](../season/README.md) · [Reproduce](../README.md#run-the-code)

